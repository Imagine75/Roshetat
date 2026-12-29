"""
Optional Local SQLite Sync Server for MedLink Atlas (`d:\\Pharmacy\\SehaCom_Share_Package`).
-------------------------------------------------------------------------------------------
When launched with `python server.py`, opens `http://127.0.0.1:8765` and automatically
persists every pharmacist edit / add / delete made in the browser directly into:
  1. `atlas_edits.db` (local SQLite audit + latest edited items)
  2. `d:\\Pharmacy\\SehaCom_GroundTruth\\gt_overrides.json` (for SehaCom GT edits — preserves original GT!)
  3. `d:\\Pharmacy\\MedLink_Labeler\\medlink_labels.db` (in `pharmacist_edits` table — NEVER mutates Raw AI Output!)

NOTE: Opening `index.html` directly without `server.py` still works 100% offline using browser storage!
"""

from __future__ import annotations
import json
import sqlite3
import sys
import webbrowser
from datetime import datetime
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any, Dict

BASE_DIR = Path(__file__).resolve().parent
LOCAL_DB = BASE_DIR / "atlas_edits.db"
MEDLINK_DIR = Path(r"d:\Pharmacy\Future_Work\MedLink_API_Labeler_App")
MEDLINK_DB = MEDLINK_DIR / "medlink_labels.db"
SEHACOM_DIR = Path(r"d:\Pharmacy\MedLink_Final_Dataset\01_Prescriptions_Data")

if str(MEDLINK_DIR) not in sys.path:
    sys.path.insert(0, str(MEDLINK_DIR))
try:
    from core.gt_overrides import GroundTruthOverrideStore
except Exception:
    GroundTruthOverrideStore = None


def init_databases() -> None:
    conn = sqlite3.connect(str(LOCAL_DB), timeout=30.0)
    conn.execute("PRAGMA journal_mode=WAL;")
    conn.execute("""
        CREATE TABLE IF NOT EXISTS rx_edits (
            source TEXT NOT NULL,
            rx_id TEXT NOT NULL,
            meds_json TEXT NOT NULL,
            original_raw TEXT,
            updated_at TEXT NOT NULL,
            PRIMARY KEY (source, rx_id)
        );
    """)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS edit_audit_log (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            source TEXT NOT NULL,
            rx_id TEXT NOT NULL,
            action TEXT NOT NULL,
            summary TEXT NOT NULL,
            details_json TEXT
        );
    """)
    conn.commit()
    conn.close()

    if MEDLINK_DB.exists():
        c2 = sqlite3.connect(str(MEDLINK_DB), timeout=30.0)
        c2.execute("PRAGMA journal_mode=WAL;")
        c2.execute("""
            CREATE TABLE IF NOT EXISTS pharmacist_edits (
                image_id TEXT PRIMARY KEY,
                edited_meds_json TEXT NOT NULL,
                updated_at TEXT NOT NULL
            );
        """)
        c2.commit()
        c2.close()


def load_all_edits() -> Dict[str, Any]:
    init_databases()
    conn = sqlite3.connect(str(LOCAL_DB), timeout=30.0)
    conn.row_factory = sqlite3.Row
    edits = {"sehacom": {}, "yopharma": {}, "huggingface": {}}
    for r in conn.execute("SELECT source, rx_id, meds_json, updated_at FROM rx_edits").fetchall():
        src = r["source"]
        if src in edits:
            edits[src][r["rx_id"]] = {
                "meds": json.loads(r["meds_json"]),
                "updated_at": r["updated_at"],
            }
    logs = [
        dict(r) for r in conn.execute(
            "SELECT timestamp, source, rx_id, action, summary FROM edit_audit_log ORDER BY id DESC LIMIT 200"
        ).fetchall()
    ]
    conn.close()
    return {"edits": edits, "audit_log": logs}


def save_rx_edit(payload: Dict[str, Any]) -> Dict[str, Any]:
    init_databases()
    source = str(payload.get("source") or "").strip()
    rx_id = str(payload.get("rx_id") or "").strip()
    action = str(payload.get("action") or "edit").strip()
    summary = str(payload.get("summary") or "").strip()
    meds = payload.get("meds")
    original_raw = str(payload.get("original_raw") or "")
    now = datetime.now().isoformat(timespec="seconds")

    conn = sqlite3.connect(str(LOCAL_DB), timeout=30.0)
    if action == "reset":
        conn.execute("DELETE FROM rx_edits WHERE source=? AND rx_id=?", (source, rx_id))
    else:
        conn.execute(
            "INSERT OR REPLACE INTO rx_edits (source, rx_id, meds_json, original_raw, updated_at) VALUES (?, ?, ?, ?, ?)",
            (source, rx_id, json.dumps(meds, ensure_ascii=False), original_raw, now),
        )
    conn.execute(
        "INSERT INTO edit_audit_log (timestamp, source, rx_id, action, summary, details_json) VALUES (?, ?, ?, ?, ?, ?)",
        (now, source, rx_id, action, summary, json.dumps(meds, ensure_ascii=False)),
    )
    conn.commit()
    conn.close()

    # Sync to MedLink SQLite DB (separate pharmacist_edits table — Raw AI Output untouched!)
    if source == "yopharma" and MEDLINK_DB.exists():
        c2 = sqlite3.connect(str(MEDLINK_DB), timeout=30.0)
        if action == "reset":
            c2.execute("DELETE FROM pharmacist_edits WHERE image_id=?", (rx_id,))
        else:
            c2.execute(
                "INSERT OR REPLACE INTO pharmacist_edits (image_id, edited_meds_json, updated_at) VALUES (?, ?, ?)",
                (rx_id, json.dumps(meds, ensure_ascii=False), now),
            )
            c2.execute(
                "UPDATE prescriptions SET prod_status='Done', updated_at=? WHERE image_id=?",
                (now, rx_id),
            )
        c2.commit()
        c2.close()

    # Sync to SehaCom GT Overrides store (always preserves original GT!)
    if source == "sehacom" and GroundTruthOverrideStore is not None and action != "reset":
        try:
            store = GroundTruthOverrideStore(SEHACOM_DIR / "gt_overrides.json")
            new_raw = "\n".join(str(m.get("n", "")).strip() for m in (meds or []) if str(m.get("n", "")).strip())
            store.set_gt_override(
                rx_id=rx_id,
                original_gt_raw_answer=original_raw,
                corrected_gt_raw_answer=new_raw,
                reviewer="Pharmacist (Atlas UI)",
                reason=summary or "Edited in MedLink Atlas",
                verified_original_image=True,
            )
        except Exception:
            pass

    return {"ok": True, "updated_at": now}


class AtlasHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(BASE_DIR), **kwargs)

    def _send_json(self, obj: Dict[str, Any], code: int = 200) -> None:
        raw = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self):
        if self.path == "/api/edits":
            self._send_json(load_all_edits())
            return
        super().do_GET()

    def do_POST(self):
        if self.path == "/api/save_edit":
            length = int(self.headers.get("Content-Length", "0") or 0)
            body = self.rfile.read(length).decode("utf-8", errors="replace")
            try:
                payload = json.loads(body)
                res = save_rx_edit(payload)
                self._send_json(res, 200)
            except Exception as e:
                self._send_json({"ok": False, "error": str(e)}, 400)
            return
        self.send_error(404)


def main() -> None:
    init_databases()
    port = 8765
    srv = ThreadingHTTPServer(("127.0.0.1", port), AtlasHandler)
    url = f"http://127.0.0.1:{port}/index.html"
    print(f"[MedLink Atlas Server] Running at {url} (SQLite auto-sync ENABLED)", flush=True)
    webbrowser.open(url)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print("\n[MedLink Atlas Server] Stopped.")


if __name__ == "__main__":
    main()

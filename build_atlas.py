"""
MedLink Unified Offline Egyptian Pharmacy Atlas Builder
-------------------------------------------------------
Builds a 100% self-contained, offline, portable shareable folder at:
    d:\\Pharmacy\\SehaCom_Share_Package\\

Includes 4 integrated tabs inside ONE luxury Arabic `index.html`:
  1. SehaCom Pharmacist-Solved Prescriptions (541 Rx + images/)
  2. Telegram / YoPharma Prescriptions (215+ Rx + images_api/)
  3. Complete Official Egyptian Drug Authority (EDA) Master Database (82,795 products)
  4. Password-Protected Download Center (exports updated datasets with pharmacist edits)

Re-run anytime after new API labeling batches to refresh automatically.
"""

from __future__ import annotations
import json
import shutil
import sqlite3
import sys
from pathlib import Path
from typing import Any, Dict, List

import pandas as pd

OUT_DIR = Path(__file__).resolve().parent
DATA_DIR = OUT_DIR / "data"
IMG_SC_DIR = OUT_DIR / "images"
IMG_YP_DIR = OUT_DIR / "images_api"

FINAL_DIR = Path(r"d:\Pharmacy\MedLink_Final_Dataset")
MEDLINK_DIR = Path(r"d:\Pharmacy\Future_Work\MedLink_API_Labeler_App")
EDA_PARQUET = Path(r"d:\Pharmacy\MedLink_Final_Dataset\02_EDA_Egyptian_Drug_Database\EDA_COMPLETE_UNIFIED_MASTER_ALL_82K.parquet")

if str(MEDLINK_DIR) not in sys.path:
    sys.path.insert(0, str(MEDLINK_DIR))
from config import config as ml_config
from core.drug_matcher import EDADrugMatcher
from render_html import render_luxury_atlas_html


def copy_if_needed(src: Path, dst: Path) -> bool:
    if not src.exists():
        return False
    dst.parent.mkdir(parents=True, exist_ok=True)
    if not dst.exists() or dst.stat().st_size != src.stat().st_size:
        shutil.copy2(src, dst)
    return True


def build_sehacom_bundle() -> List[Dict[str, Any]]:
    src_jsonl = FINAL_DIR / "01_Prescriptions_Data" / "SehaCom_All_541.jsonl"
    records = [json.loads(l) for l in src_jsonl.read_text(encoding="utf-8").splitlines() if l.strip()]
    items = []
    for idx, r in enumerate(records, start=1):
        copy_if_needed(FINAL_DIR / "images" / "SehaCom" / r["image_file"], IMG_SC_DIR / r["image_file"])
        meds = []
        for m in r.get("medications", []):
            em = m.get("eda_v2", {}) or {}
            meds.append({
                "n": m.get("name", ""),
                "s": m.get("strength", ""),
                "f": m.get("form", ""),
                "st": em.get("eda_status", "unmatched"),
                "tn": em.get("eda_trade_name", ""),
                "ac": (em.get("eda_active", "") or "")[:100],
                "pr": em.get("eda_price_egp"),
            })
        items.append({
            "i": idx,
            "id": r["rx_id"],
            "img": f"images/{r['image_file']}",
            "raw": r.get("raw_pharmacist_answer", ""),
            "m": meds,
        })
    (DATA_DIR / "sehacom_data.js").write_text(
        "window.SEHACOM_ITEMS = " + json.dumps(items, ensure_ascii=False, separators=(",", ":")) + ";\n",
        encoding="utf-8",
    )
    return items


def build_yopharma_bundle(eda: EDADrugMatcher) -> List[Dict[str, Any]]:
    conn = sqlite3.connect(str(ml_config.labeler_db_path))
    conn.row_factory = sqlite3.Row
    rows = conn.execute("""
        SELECT p.image_id, p.file_name, p.folder_name, p.file_path, p.prod_status,
               r.model_id, r.parsed_json, r.is_prescription, r.image_quality,
               r.specialty, r.overall_confidence, r.needs_review
        FROM prescriptions p
        JOIN model_responses r ON p.image_id = r.image_id
        WHERE r.run_mode = 'production' AND r.status = 'Success'
        ORDER BY p.rowid ASC
    """).fetchall()
    conn.close()

    items = []
    for idx, r in enumerate(rows, start=1):
        src_img = Path(r["file_path"])
        fname = r["file_name"]
        copy_if_needed(src_img, IMG_YP_DIR / fname)
        parsed = json.loads(r["parsed_json"]) if r["parsed_json"] else {}
        raw_meds = parsed.get("medications", [])
        meds = []
        raw_lines = []
        for m in raw_meds:
            nm = m.get("name", "")
            st_v = m.get("strength", "")
            fr_v = m.get("form", "")
            fq_ar = m.get("frequency_ar", "")
            fq_en = m.get("frequency_en", "")
            dur = m.get("duration", "")
            act_ai = m.get("active_ingredient", "")
            em = eda.match(nm, act_ai, fr_v, st_v)
            meds.append({
                "n": nm,
                "s": st_v,
                "f": fr_v,
                "fa": fq_ar,
                "fe": fq_en,
                "du": dur,
                "ai_ac": act_ai[:90],
                "cf": round(float(m.get("confidence", 0.0) or 0.0), 2),
                "st": em["eda_status"],
                "tn": em["eda_trade_name"],
                "ac": (em["eda_active"] or act_ai or "")[:100],
                "pr": em["eda_price_egp"],
                "sm": bool(em["eda_strength_mismatch"]),
                "fm": bool(em["eda_form_mismatch"]),
            })
            raw_lines.append(f"{nm} {st_v} ({fr_v}) — {fq_ar}".strip())

        items.append({
            "i": idx,
            "id": r["image_id"],
            "img": f"images_api/{fname}",
            "mo": r["folder_name"],
            "st": "Review" if (r["needs_review"] or r["prod_status"] == "Review") else "Done",
            "rx": bool(r["is_prescription"]),
            "q": r["image_quality"] or "moderate",
            "sp": r["specialty"] or "Unknown",
            "cf": round(float(r["overall_confidence"] or 0.0) * 100),
            "raw": "\n".join(raw_lines),
            "m": meds,
        })

    (DATA_DIR / "yopharma_api_data.js").write_text(
        "window.YOPHARMA_ITEMS = " + json.dumps(items, ensure_ascii=False, separators=(",", ":")) + ";\n",
        encoding="utf-8",
    )
    return items


def build_eda_bundle() -> Dict[str, Any]:
    cols = [
        "category_name", "trade_name", "arabic_name", "active_ingredients",
        "dosage_form", "strength", "marketing_status", "final_price_egp",
        "registration_no", "applicant_name",
    ]
    df = pd.read_parquet(str(EDA_PARQUET), columns=cols)
    cat_order = {
        "Human Pharmaceutical": 0,
        "Biological": 1,
        "Strategic / Shortage Medicine (أدوية الطوارئ والنواقص)": 2,
        "Herbal Medicine": 3,
        "Complementary": 4,
        "Cosmetics": 5,
        "Veterinary": 6,
        "Biocides": 7,
    }
    cat_labels_ar = [
        "أدوية بشرية",
        "مستحضرات بيولوجية",
        "أدوية طوارئ ونواقص",
        "أدوية عشبية",
        "مكملات ومستحضرات تكميلية",
        "مستحضرات تجميل وعناية",
        "أدوية بيطرية",
        "مبيدات ومطهرات",
    ]
    df["cidx"] = df["category_name"].map(lambda c: cat_order.get(str(c), 7))
    df["mkt_flag"] = (df["marketing_status"].fillna("") == "Marketed").astype(int)
    df = df.sort_values(by=["cidx", "mkt_flag", "trade_name"], ascending=[True, False, True])

    rows_compact = []
    cat_counts = [0] * len(cat_labels_ar)
    for r in df.itertuples(index=False):
        ci = int(r.cidx)
        cat_counts[ci] += 1
        pr = None
        try:
            if pd.notna(r.final_price_egp):
                pr = round(float(r.final_price_egp), 2)
        except Exception:
            pr = None
        rows_compact.append([
            str(r.trade_name or "").strip(),
            str(r.arabic_name or "").strip(),
            str(r.active_ingredients or "").strip()[:140],
            str(r.dosage_form or "").strip()[:48],
            str(r.strength or "").strip()[:40],
            pr,
            ci,
            1 if r.mkt_flag else 0,
            str(r.applicant_name or "").strip()[:45],
        ])

    meta = {
        "total": len(rows_compact),
        "categories": [{"id": i, "ar": cat_labels_ar[i], "count": cat_counts[i]} for i in range(len(cat_labels_ar))],
    }
    (DATA_DIR / "eda_master_data.js").write_text(
        "window.EDA_META = " + json.dumps(meta, ensure_ascii=False, separators=(",", ":")) + ";\n"
        + "window.EDA_ROWS = " + json.dumps(rows_compact, ensure_ascii=False, separators=(",", ":")) + ";\n",
        encoding="utf-8",
    )
    return meta


def write_unified_html(sc_cnt: int, sc_drugs: int, yp_cnt: int, yp_drugs: int, eda_total: int, hf_cnt: int = 1988) -> None:
    html_doc = render_luxury_atlas_html(sc_cnt, yp_cnt, eda_total, hf_cnt)
    (OUT_DIR / "index.html").write_text(html_doc, encoding="utf-8")


def main() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    IMG_SC_DIR.mkdir(parents=True, exist_ok=True)
    IMG_YP_DIR.mkdir(parents=True, exist_ok=True)

    print("[Atlas] Loading strict EDA Matcher V2...", flush=True)
    eda = EDADrugMatcher(EDA_PARQUET)

    print("[Atlas] Bundling 541 SehaCom prescriptions...", flush=True)
    sc = build_sehacom_bundle()

    print("[Atlas] Bundling all YoPharma API-labeled prescriptions...", flush=True)
    yp = build_yopharma_bundle(eda)

    print("[Atlas] Packing ALL 82,795 Egyptian Drug Authority (EDA) records...", flush=True)
    eda_meta = build_eda_bundle()

    sc_drugs = sum(len(x["m"]) for x in sc)
    yp_drugs = sum(len(x["m"]) for x in yp)
    write_unified_html(len(sc), sc_drugs, len(yp), yp_drugs, eda_meta["total"])

    miss_sc = sum(1 for x in sc if not (OUT_DIR / x["img"]).exists())
    miss_yp = sum(1 for x in yp if not (OUT_DIR / x["img"]).exists())
    total_mb = sum(f.stat().st_size for f in OUT_DIR.rglob("*") if f.is_file()) / (1024 * 1024)
    eda_mb = (DATA_DIR / "eda_master_data.js").stat().st_size / (1024 * 1024)
    print(f"\nATLAS_BUILD_OK!")
    print(f"  SehaCom Rx     : {len(sc)} (missing imgs: {miss_sc})")
    print(f"  YoPharma API Rx: {len(yp)} (missing imgs: {miss_yp})")
    print(f"  EDA Products   : {eda_meta['total']:,} (data/eda_master_data.js = {eda_mb:.2f} MB)")
    print(f"  Total Package  : {total_mb:.2f} MB at {OUT_DIR}")


if __name__ == "__main__":
    main()

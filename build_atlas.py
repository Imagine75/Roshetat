"""
MedLink Unified Offline Egyptian Pharmacy Atlas Builder (v2 — Active EDA + Market Catalog)
------------------------------------------------------------------------------------------
Builds & refreshes the self-contained shareable package at:
    d:\\Pharmacy\\SehaCom_Share_Package\\

Reads from:
  - Active EDA Master:       EDA_ACTIVE_MARKET_MASTER.parquet (18,655 active records)
  - Full EDA Archive:        EDA_COMPLETE_UNIFIED_MASTER_ALL_82K.parquet (82,795 records, untouched)
  - Unified Market Catalog:  medlink_unified_catalog.parquet (41,631 products)
  - Unified Drug Box Images: images\\DrugBoxes\\

Preserves 100% compatibility with `render_html.py`, `index.html`, and all `data/*.js` bundles.
"""

from __future__ import annotations
import json
import re
import shutil
import sqlite3
import sys
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional

import pandas as pd

OUT_DIR = Path(__file__).resolve().parent
DATA_DIR = OUT_DIR / "data"
IMG_SC_DIR = OUT_DIR / "images"
IMG_YP_DIR = OUT_DIR / "images_api"
IMG_DRUGS_DIR = OUT_DIR / "images_drugs"

FINAL_DIR = Path(r"d:\Pharmacy\MedLink_Final_Dataset")
MEDLINK_DIR = Path(r"d:\Pharmacy\Future_Work\MedLink_API_Labeler_App")
EDA_ACTIVE_PARQUET = FINAL_DIR / "02_EDA_Egyptian_Drug_Database" / "EDA_ACTIVE_MARKET_MASTER.parquet"
EDA_ALL_PARQUET = FINAL_DIR / "02_EDA_Egyptian_Drug_Database" / "EDA_COMPLETE_UNIFIED_MASTER_ALL_82K.parquet"
CATALOG_PARQUET = FINAL_DIR / "03_Drug_Catalog_Store" / "medlink_unified_catalog.parquet"
DRUG_BOXES_DIR = FINAL_DIR / "images" / "DrugBoxes"


CAT_ORDER = {
    "Human Pharmaceutical": 0,
    "Biological": 1,
    "Strategic / Shortage Medicine (أدوية الطوارئ والنواقص)": 2,
    "Herbal Medicine": 3,
    "Complementary": 4,
    "Cosmetics": 5,
    "Veterinary": 6,
    "Biocides": 7,
}
CAT_LABELS_AR = [
    "أدوية بشرية",
    "مستحضرات بيولوجية",
    "أدوية طوارئ ونواقص",
    "أدوية عشبية",
    "مكملات ومستحضرات تكميلية",
    "مستحضرات تجميل وعناية",
    "أدوية بيطرية",
    "مبيدات ومطهرات",
]


def copy_if_needed(src: Path, dst: Path) -> bool:
    if not src.exists():
        return False
    dst.parent.mkdir(parents=True, exist_ok=True)
    if not dst.exists() or dst.stat().st_size != src.stat().st_size:
        shutil.copy2(src, dst)
    return True


def _normalize_drug_img(raw_val: Any) -> str:
    s = str(raw_val or "").strip().replace("\\", "/")
    if not s or s.lower() == "nan":
        return ""
    if s.startswith("images_drugs/"):
        return s
    fname = Path(s).name
    if fname:
        return f"images_drugs/{fname}"
    return ""


def _safe_price(v: Any) -> Optional[float]:
    try:
        if v is not None and pd.notna(v):
            f = float(v)
            if f > 0:
                return round(f, 2)
    except Exception:
        pass
    return None


def build_eda_bundle(
    active_parquet: Path = EDA_ACTIVE_PARQUET,
    all_parquet: Path = EDA_ALL_PARQUET,
    out_data_dir: Path = DATA_DIR,
) -> Dict[str, Any]:
    """
    Rebuilds `data/eda_master_data.js` in the exact 11-column format consumed by `index.html`:
      [trade_name, arabic_name, active[:140], form[:48], strength[:40], price, cidx, mkt_flag, applicant[:45], img_rel, catalog_cat]
    where mkt_flag:
      1 = Marketed (متداول)
      2 = Active in market (متوفر بالسوق — in EDA_ACTIVE_MARKET_MASTER.parquet)
      0 = Archived / non-active (in 82K full archive only)
    """
    df_active = pd.read_parquet(str(active_parquet))
    active_ids = set(df_active["id"].astype(int).tolist()) if "id" in df_active.columns else set()

    if all_parquet.exists():
        df_all = pd.read_parquet(str(all_parquet))
        # Ensure active rows carry latest prices & catalog_image_file from active_parquet
        if "id" in df_all.columns and "id" in df_active.columns:
            active_idx = df_active.set_index("id")
            df_all = df_all.set_index("id")
            for col in ("catalog_image_file", "catalog_image_url", "catalog_price_egp", "final_price_egp", "catalog_category"):
                if col in active_idx.columns and col in df_all.columns:
                    df_all.loc[active_idx.index, col] = active_idx[col]
            df_all = df_all.reset_index()
        df = df_all
    else:
        df = df_active.copy()

    df["cidx"] = df["category_name"].map(lambda c: CAT_ORDER.get(str(c), 7))

    def _calc_mkt_flag(row_id: Any, status: Any) -> int:
        st = str(status or "").strip()
        if st == "Marketed":
            return 1
        try:
            if int(row_id) in active_ids:
                return 2
        except Exception:
            pass
        return 0

    df["mkt_flag"] = [_calc_mkt_flag(i, s) for i, s in zip(df["id"], df["marketing_status"])]
    df = df.sort_values(by=["cidx", "mkt_flag", "trade_name"], ascending=[True, False, True])

    rows_compact = []
    cat_counts = [0] * len(CAT_LABELS_AR)
    with_images = 0
    active_total = 0

    for r in df.itertuples(index=False):
        ci = int(r.cidx)
        cat_counts[ci] += 1
        mf = int(r.mkt_flag)
        if mf != 0:
            active_total += 1
        pr = _safe_price(getattr(r, "catalog_price_egp", None)) or _safe_price(getattr(r, "final_price_egp", None))
        im = _normalize_drug_img(getattr(r, "catalog_image_file", ""))
        if im and mf != 0:
            with_images += 1
        ccat = str(getattr(r, "catalog_category", "") or "").strip()
        if ccat.lower() == "nan":
            ccat = ""

        rows_compact.append([
            str(getattr(r, "trade_name", "") or "").strip(),
            str(getattr(r, "arabic_name", "") or "").strip(),
            str(getattr(r, "active_ingredients", "") or "").strip()[:140],
            str(getattr(r, "dosage_form", "") or "").strip()[:48],
            str(getattr(r, "strength", "") or "").strip()[:40],
            pr,
            ci,
            mf,
            str(getattr(r, "applicant_name", "") or "").strip()[:45],
            im,
            ccat,
        ])

    meta = {
        "total": len(rows_compact),
        "active_total": active_total,
        "archived_total": max(0, len(rows_compact) - active_total),
        "with_images": with_images,
        "categories": [{"id": i, "ar": CAT_LABELS_AR[i], "count": cat_counts[i]} for i in range(len(CAT_LABELS_AR))],
    }
    out_data_dir.mkdir(parents=True, exist_ok=True)
    (out_data_dir / "eda_master_data.js").write_text(
        "window.EDA_META = " + json.dumps(meta, ensure_ascii=False, separators=(",", ":")) + ";\n"
        + "window.EDA_ROWS = " + json.dumps(rows_compact, ensure_ascii=False, separators=(",", ":")) + ";\n",
        encoding="utf-8",
    )
    return meta


def build_otc_bundle(
    catalog_parquet: Path = CATALOG_PARQUET,
    out_data_dir: Path = DATA_DIR,
) -> Dict[str, Any]:
    """
    Rebuilds `data/otc_store_data.js` in the exact 16-column format consumed by `index.html`:
      [pid, ar, en, act, pr, op, cidx, sub, brand, bc, img, uses, pharma, umaj, umin, src]
    """
    df = pd.read_parquet(str(catalog_parquet))
    cat_col = "store_category" if "store_category" in df.columns else "category"
    cat_series = df[cat_col].fillna("أخرى").astype(str).str.strip().replace({"": "أخرى", "nan": "أخرى"})
    cat_vc = cat_series.value_counts()
    cat_list = list(cat_vc.index)
    cat_map = {name: idx for idx, name in enumerate(cat_list)}

    rows_compact = []
    with_images = 0

    def _clean_str(val: Any, limit: int = 0) -> str:
        s = str(val or "").strip()
        if s.lower() == "nan":
            return ""
        return s[:limit] if limit > 0 else s

    for r in df.itertuples(index=False):
        cat_name = _clean_str(getattr(r, cat_col, "")) or "أخرى"
        cidx = cat_map.get(cat_name, len(cat_list) - 1)
        im_file = _normalize_drug_img(getattr(r, "image_file", ""))
        im_url = _clean_str(getattr(r, "image_url", ""))
        img_out = im_file or im_url
        if img_out:
            with_images += 1
        src_val = str(getattr(r, "source", "") or "").lower()
        src_int = 1 if "chefaa" in src_val else 0

        rows_compact.append([
            _clean_str(getattr(r, "product_id", "")),
            _clean_str(getattr(r, "name_ar", "")),
            _clean_str(getattr(r, "name_en", "")),
            _clean_str(getattr(r, "active_ingredient", ""), 140),
            _safe_price(getattr(r, "price_egp", None)),
            _safe_price(getattr(r, "old_price_egp", None)),
            cidx,
            _clean_str(getattr(r, "subcategory", ""), 60),
            _clean_str(getattr(r, "brand_or_company", ""), 60),
            _clean_str(getattr(r, "barcode", ""), 40),
            img_out,
            _clean_str(getattr(r, "uses", ""), 260),
            _clean_str(getattr(r, "pharmacology", ""), 200),
            _clean_str(getattr(r, "unit_major", ""), 40),
            _clean_str(getattr(r, "unit_minor", ""), 40),
            src_int,
        ])

    meta = {
        "total": len(rows_compact),
        "with_images": with_images,
        "categories": [{"id": i, "ar": name, "count": int(cat_vc[name])} for i, name in enumerate(cat_list)],
    }
    out_data_dir.mkdir(parents=True, exist_ok=True)
    (out_data_dir / "otc_store_data.js").write_text(
        "window.OTC_META = " + json.dumps(meta, ensure_ascii=False, separators=(",", ":")) + ";\n"
        + "window.OTC_ROWS = " + json.dumps(rows_compact, ensure_ascii=False, separators=(",", ":")) + ";\n",
        encoding="utf-8",
    )
    return meta


def bump_cache_version(share_dir: Path = OUT_DIR) -> str:
    """Increments `?v=YYYYMMDD_N` across `render_html.py` and `index.html` cleanly."""
    today = datetime.now().strftime("%Y%m%d")
    idx_path = share_dir / "index.html"
    rh_path = share_dir / "render_html.py"
    sample = ""
    if rh_path.exists():
        sample = rh_path.read_text(encoding="utf-8", errors="ignore")
    elif idx_path.exists():
        sample = idx_path.read_text(encoding="utf-8", errors="ignore")

    m = re.search(r"\?v=(\d{8})_(\d+)", sample)
    if m and m.group(1) == today:
        new_ver = f"{today}_{int(m.group(2)) + 1}"
    else:
        new_ver = f"{today}_1"

    for p in (rh_path, idx_path):
        if p.exists():
            txt = p.read_text(encoding="utf-8")
            updated = re.sub(r"\?v=\d{8}_\d+", f"?v={new_ver}", txt)
            if updated != txt:
                p.write_text(updated, encoding="utf-8")
    return new_ver


def write_unified_html(
    sc_cnt: int,
    yp_cnt: int,
    eda_total: int,
    hf_cnt: int = 1988,
    otc_total: int = 41631,
    share_dir: Path = OUT_DIR,
) -> None:
    if str(share_dir) not in sys.path:
        sys.path.insert(0, str(share_dir))
    from render_html import render_luxury_atlas_html
    html_doc = render_luxury_atlas_html(sc_cnt, yp_cnt, eda_total, hf_cnt, otc_total)
    (share_dir / "index.html").write_text(html_doc, encoding="utf-8")


def main() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    IMG_SC_DIR.mkdir(parents=True, exist_ok=True)
    IMG_YP_DIR.mkdir(parents=True, exist_ok=True)
    IMG_DRUGS_DIR.mkdir(parents=True, exist_ok=True)

    print("[Atlas] Rebuilding EDA bundle (Active 18,655 + Full Archive 82,795)...", flush=True)
    eda_meta = build_eda_bundle()

    print("[Atlas] Rebuilding Unified OTC/Market Catalog bundle (41,631)...", flush=True)
    otc_meta = build_otc_bundle()

    ver = bump_cache_version(OUT_DIR)
    write_unified_html(541, 299, eda_meta["total"], 1988, otc_meta["total"], OUT_DIR)

    eda_mb = (DATA_DIR / "eda_master_data.js").stat().st_size / (1024 * 1024)
    otc_mb = (DATA_DIR / "otc_store_data.js").stat().st_size / (1024 * 1024)
    print(f"\nATLAS_BUILD_OK! (cache ?v={ver})")
    print(f"  EDA Products : {eda_meta['total']:,} (active={eda_meta['active_total']:,}, with_images={eda_meta['with_images']:,}, {eda_mb:.2f} MB)")
    print(f"  OTC Catalog  : {otc_meta['total']:,} (with_images={otc_meta['with_images']:,}, {otc_mb:.2f} MB)")


if __name__ == "__main__":
    main()

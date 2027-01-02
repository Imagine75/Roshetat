"""
Generates the Luxury Responsive Interactive HTML Atlas (`d:\\Pharmacy\\SehaCom_Share_Package\\index.html`)
with Pharmacist Editing Tools (Edit / Add / Delete / Revert + Confirmation Modals + Live EDA Autocomplete +
Dual LocalStorage & SQLite Sync) and Password-Protected Download Center (SHA-256 verified).
"""

from __future__ import annotations
from pathlib import Path

OUT_DIR = Path(r"d:\Pharmacy\SehaCom_Share_Package")
ADMIN_SHA256 = "5289b2abc3af93cfdcb1872aff3092555cc6bf0598409e3b91579b84afa2220f"


def render_luxury_atlas_html(sc_cnt: int, yp_cnt: int, eda_total: int, hf_cnt: int = 1988, otc_cnt: int = 41631) -> str:
    favicon_svg = (
        "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E"
        "%3Cdefs%3E%3ClinearGradient id='g' x1='0' y1='0' x2='1' y2='1'%3E"
        "%3Cstop offset='0%25' stop-color='%230D9488'/%3E%3Cstop offset='100%25' stop-color='%234F46E5'/%3E"
        "%3C/linearGradient%3E%3C/defs%3E"
        "%3Crect width='64' height='64' rx='16' fill='url(%23g)'/%3E"
        "%3Cpath d='M28 16h8v12h12v8H36v12h-8V36H16v-8h12z' fill='%23ffffff'/%3E%3C/svg%3E"
    )
    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>MedLink Atlas — الأطلس الصيدلي المصري</title>
<link rel="icon" type="image/svg+xml" href="{favicon_svg}">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.2/css/all.min.css" crossorigin="anonymous" referrerpolicy="no-referrer">
<script defer src="https://cdnjs.cloudflare.com/ajax/libs/jszip/3.10.1/jszip.min.js" crossorigin="anonymous" referrerpolicy="no-referrer"></script>
<style>
  :root {{
    --bg: #EEF3FA;
    --bg-grad: radial-gradient(circle at 85% -10%, rgba(13,148,136,0.12), transparent 42%),
               radial-gradient(circle at 12% 10%, rgba(79,70,229,0.10), transparent 38%);
    --card: #FFFFFF;
    --soft: #F7F9FC;
    --soft-2: #E9EFF8;
    --border: #DCE4F0;
    --text: #0B1324;
    --muted: #607089;
    --primary: #0D9488;
    --indigo: #4F46E5;
    --blue: #2563EB;
    --primary-soft: #DCFDF7;
    --primary-text: #0F766E;
    --img-bg: #0B1120;
    --shadow: 0 10px 30px rgba(15, 23, 42, 0.06);
    --row-hover: #EFF6FF;
    --glass: rgba(255, 255, 255, 0.86);
  }}
  body.dark {{
    --bg: #070D19;
    --bg-grad: radial-gradient(circle at 85% -10%, rgba(20,184,166,0.14), transparent 44%),
               radial-gradient(circle at 10% 10%, rgba(99,102,241,0.14), transparent 40%);
    --card: #101A2F;
    --soft: #16233E;
    --soft-2: #1D2E50;
    --border: #24375C;
    --text: #F1F5F9;
    --muted: #94A3B8;
    --primary: #14B8A6;
    --indigo: #818CF8;
    --blue: #60A5FA;
    --primary-soft: #0F3438;
    --primary-text: #5EEAD4;
    --img-bg: #040710;
    --shadow: 0 12px 34px rgba(0, 0, 0, 0.45);
    --row-hover: #192948;
    --glass: rgba(16, 26, 47, 0.88);
  }}

  @keyframes fadeSlide {{ from {{ opacity: 0; transform: translateY(10px); }} to {{ opacity: 1; transform: translateY(0); }} }}
  @keyframes cardStagger {{ from {{ opacity: 0; transform: translateY(12px) scale(0.985); }} to {{ opacity: 1; transform: translateY(0) scale(1); }} }}
  @keyframes imgPop {{ from {{ opacity: 0.25; transform: scale(0.97); }} to {{ opacity: 1; transform: scale(1); }} }}
  @keyframes modalIn {{ from {{ opacity: 0; transform: scale(0.94) translateY(8px); }} to {{ opacity: 1; transform: scale(1) translateY(0); }} }}
  @keyframes starBounce {{ 0% {{ transform: scale(1); }} 40% {{ transform: scale(1.32); }} 100% {{ transform: scale(1); }} }}

  .anim-section {{ animation: fadeSlide 0.28s cubic-bezier(0.22, 1, 0.36, 1) both; }}
  .img-anim {{ animation: imgPop 0.25s cubic-bezier(0.22, 1, 0.36, 1); }}
  .star-pop {{ animation: starBounce 0.32s cubic-bezier(0.34, 1.56, 0.64, 1); }}

  * {{ box-sizing: border-box; -webkit-tap-highlight-color: transparent; }}
  html {{ width: 100%; max-width: 100%; overflow-x: clip; }}
  button:active {{ transform: scale(0.96); }}
  body {{
    margin: 0;
    width: 100%; max-width: 100%;
    font-family: 'Segoe UI', Tahoma, Arial, sans-serif;
    background-color: var(--bg);
    background-image: var(--bg-grad);
    background-attachment: fixed;
    color: var(--text);
    line-height: 1.6;
    transition: background-color 0.25s ease, color 0.25s ease;
    overflow-x: clip;
  }}

  /* Frosted Glass Sticky Header */
  header {{
    position: sticky; top: 0; z-index: 40;
    background: var(--glass);
    backdrop-filter: blur(14px);
    border-bottom: 1px solid var(--border);
    padding: 11px 22px;
  }}
  .head-in {{
    max-width: 1380px; margin: 0 auto;
    display: flex; align-items: center; justify-content: space-between;
    gap: 14px; flex-wrap: wrap;
  }}
  .logo {{
    display: flex; align-items: center; gap: 11px;
    font-size: 18px; font-weight: 800; color: var(--text);
  }}
  .logo-dot {{
    width: 38px; height: 38px; border-radius: 12px;
    background: linear-gradient(135deg, #0D9488, #4F46E5);
    color: #fff; display: grid; place-items: center; font-size: 17px;
    box-shadow: 0 5px 14px rgba(79, 70, 229, 0.28);
  }}

  .tabs {{
    display: inline-flex; gap: 4px; padding: 4px;
    background: var(--soft-2); border-radius: 14px; border: 1px solid var(--border);
  }}
  .tabs button {{
    border: none; background: transparent; color: var(--muted);
    padding: 8px 15px; border-radius: 10px;
    font-family: inherit; font-size: 13px; font-weight: 700;
    cursor: pointer; transition: 0.18s;
    display: inline-flex; align-items: center; gap: 7px; white-space: nowrap;
  }}
  .tabs button .cnt {{
    font-size: 11px; padding: 1px 7px; border-radius: 99px;
    background: rgba(100,116,139,0.15); font-weight: 800;
  }}
  .tabs button.active {{
    background: linear-gradient(135deg, #0D9488, #4F46E5);
    color: #fff; box-shadow: 0 4px 14px rgba(79, 70, 229, 0.28);
  }}
  .tabs button.active .cnt {{ background: rgba(255,255,255,0.22); color: #fff; }}

  .head-right {{ display: flex; align-items: center; gap: 8px; }}
  .sync-dot {{
    font-size: 11.5px; font-weight: 700; padding: 5px 10px; border-radius: 99px;
    background: var(--soft); border: 1px solid var(--border); color: var(--muted);
    display: inline-flex; align-items: center; gap: 6px;
  }}
  .sync-dot.live {{ background: #DCFCE7; color: #15803D; border-color: #86EFAC; }}
  body.dark .sync-dot.live {{ background: rgba(16,185,129,0.18); color: #6EE7B7; border-color: rgba(16,185,129,0.4); }}

  .icon-btn {{
    width: 38px; height: 38px; border-radius: 11px;
    border: 1px solid var(--border); background: var(--soft);
    color: var(--text); font-size: 15px; cursor: pointer;
    display: inline-grid; place-items: center; transition: 0.16s;
  }}
  .icon-btn:hover {{ border-color: var(--indigo); color: var(--indigo); }}

  main {{ max-width: 1380px; width: 100%; margin: 20px auto 52px auto; padding: 0 22px; }}
  section {{ width: 100%; max-width: 100%; min-width: 0; }}

  /* Search & Filter Strip */
  .search-strip {{
    display: flex; align-items: center; justify-content: space-between;
    gap: 12px; flex-wrap: wrap; margin-bottom: 18px; width: 100%; max-width: 100%;
  }}
  .search-wrap {{ position: relative; flex: 1 1 260px; min-width: 0; max-width: 500px; width: 100%; }}
  .search-wrap i {{
    position: absolute; right: 15px; top: 50%; transform: translateY(-50%);
    color: var(--muted); font-size: 14px; pointer-events: none;
  }}
  .search-input {{
    width: 100%; padding: 11px 42px 11px 16px; border-radius: 13px;
    border: 1px solid var(--border); background: var(--card);
    color: var(--text); font-size: 14px; font-family: inherit;
    outline: none; box-shadow: var(--shadow); transition: 0.16s;
  }}
  .search-input:focus {{ border-color: var(--indigo); box-shadow: 0 0 0 3px rgba(79,70,229,0.14); }}

  .pill-row {{ display: flex; align-items: center; gap: 7px; flex-wrap: wrap; }}
  .pill {{
    border: 1px solid var(--border); background: var(--card); color: var(--text);
    padding: 8px 13px; border-radius: 11px;
    font-family: inherit; font-size: 12.5px; font-weight: 700;
    cursor: pointer; transition: 0.16s;
    display: inline-flex; align-items: center; gap: 6px;
  }}
  .pill:hover {{ border-color: var(--indigo); color: var(--indigo); }}
  .pill.active {{
    background: linear-gradient(135deg, #0D9488, #4F46E5);
    border-color: transparent; color: #fff;
    box-shadow: 0 4px 12px rgba(79, 70, 229, 0.24);
  }}

  /* Split Rx Layout */
  .rx-layout {{ display: grid; grid-template-columns: minmax(0, 1.06fr) minmax(0, 0.94fr); gap: 22px; align-items: start; width: 100%; }}
  @media (max-width: 960px) {{ .rx-layout {{ grid-template-columns: minmax(0, 1fr); gap: 14px; }} }}

  .card {{
    background: var(--card); border: 1px solid var(--border);
    border-radius: 20px; box-shadow: var(--shadow); overflow: hidden;
    min-width: 0; max-width: 100%; width: 100%;
  }}

  .img-box {{
    position: relative; background: var(--img-bg);
    height: 600px; max-height: 70vh;
    display: flex; align-items: center; justify-content: center; overflow: hidden;
    user-select: none; -webkit-user-select: none;
  }}
  .img-box.can-pan {{ cursor: grab; touch-action: none; }}
  .img-box.panning {{ cursor: grabbing; touch-action: none; }}
  .img-box img {{
    max-width: 95%; max-height: 95%; object-fit: contain;
    border-radius: 8px; transition: transform 0.16s cubic-bezier(0.22, 1, 0.36, 1);
    cursor: zoom-in; user-select: none; -webkit-user-drag: none; will-change: transform;
  }}
  .img-box.can-pan img {{ cursor: grab; }}
  .img-box.panning img {{ cursor: grabbing; transition: none !important; }}
  .img-float-tools {{
    position: absolute; top: 14px; left: 14px; z-index: 5; display: flex; align-items: center; gap: 5px;
    background: rgba(11, 17, 32, 0.82); backdrop-filter: blur(8px);
    padding: 5px 6px; border-radius: 12px; border: 1px solid rgba(255,255,255,0.14);
  }}
  .img-float-tools button {{
    border: none; background: transparent; color: #fff;
    width: 32px; height: 32px; border-radius: 8px; font-size: 13px; cursor: pointer; display: grid; place-items: center;
    transition: background 0.15s, transform 0.12s;
  }}
  .img-float-tools button:hover {{ background: rgba(255,255,255,0.18); }}
  .img-float-tools button.active {{
    background: linear-gradient(135deg, #0D9488, #4F46E5); color: #fff;
    box-shadow: 0 2px 10px rgba(79, 70, 229, 0.45);
  }}
  .zoom-pct {{
    color: #CBD5E1; font-size: 11px; font-weight: 800; padding: 0 5px;
    min-width: 38px; text-align: center; direction: ltr; user-select: none;
  }}

  .rx-nav {{
    padding: 13px 18px; display: flex; align-items: center; justify-content: space-between;
    border-top: 1px solid var(--border); background: var(--card);
  }}
  .nav-btn {{
    border: 1px solid var(--border); background: var(--soft); color: var(--text);
    padding: 8px 16px; border-radius: 11px; font-family: inherit; font-size: 13px; font-weight: 700;
    cursor: pointer; transition: 0.16s; display: inline-flex; align-items: center; gap: 7px;
  }}
  .nav-btn:hover {{ background: linear-gradient(135deg, #0D9488, #4F46E5); border-color: transparent; color: #fff; }}
  .jump-wrap {{ display: inline-flex; align-items: center; gap: 6px; font-size: 13.5px; font-weight: 800; color: var(--muted); }}
  .jump-wrap input {{
    width: 62px; padding: 6px; border-radius: 9px; border: 1px solid var(--border);
    background: var(--soft); color: var(--text); text-align: center; font-weight: 800; font-size: 14px; outline: none;
  }}
  .jump-wrap input:focus {{ border-color: var(--indigo); }}

  /* Answer Panel */
  .ans-head {{
    padding: 15px 18px;
    background: linear-gradient(135deg, rgba(13,148,136,0.10), rgba(79,70,229,0.08));
    border-bottom: 1px solid var(--border);
    display: flex; align-items: center; justify-content: space-between; gap: 10px; flex-wrap: wrap;
  }}
  .ans-title {{ font-size: 15.5px; font-weight: 800; display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }}
  .ans-actions {{ display: flex; gap: 6px; flex-wrap: wrap; }}
  .soft-btn {{
    border: 1px solid var(--border); background: var(--card); color: var(--text);
    padding: 6px 11px; border-radius: 10px; font-family: inherit; font-size: 12px; font-weight: 700;
    cursor: pointer; display: inline-flex; align-items: center; gap: 6px; transition: 0.15s;
  }}
  .soft-btn:hover {{ border-color: var(--indigo); color: var(--indigo); }}
  .soft-btn.on {{ background: linear-gradient(135deg, #0D9488, #4F46E5); border-color: transparent; color: #fff; }}

  .ans-body {{ padding: 16px 18px; }}
  .ans-bottom-bar {{
    display: flex; align-items: center; justify-content: space-between; gap: 10px; flex-wrap: wrap;
    margin-top: 14px; padding-top: 14px; border-top: 1px dashed var(--border);
  }}
  .btn-add-drug {{
    border: 1.5px dashed var(--primary); background: var(--primary-soft); color: var(--primary-text);
    padding: 9px 16px; border-radius: 12px; font-family: inherit; font-size: 13px; font-weight: 800;
    cursor: pointer; display: inline-flex; align-items: center; gap: 7px; transition: 0.16s;
  }}
  .btn-add-drug:hover {{ background: var(--primary); color: #fff; border-style: solid; }}
  .btn-revert {{
    border: 1px solid #FECACA; background: #FEF2F2; color: #B91C1C;
    padding: 8px 13px; border-radius: 11px; font-family: inherit; font-size: 12px; font-weight: 700;
    cursor: pointer; display: inline-flex; align-items: center; gap: 6px;
  }}
  body.dark .btn-revert {{ background: rgba(239,68,68,0.16); color: #FCA5A5; border-color: rgba(239,68,68,0.35); }}

  /* Luxury Drug Cards */
  .med-card {{
    background: var(--soft); border: 1px solid var(--border);
    border-right: 5px solid #10B981; border-radius: 16px;
    padding: 14px 16px; margin-bottom: 12px;
    transition: transform 0.18s cubic-bezier(0.22, 1, 0.36, 1), box-shadow 0.18s ease;
    animation: cardStagger 0.3s cubic-bezier(0.22, 1, 0.36, 1) both;
  }}
  .med-card:hover {{ transform: translateY(-2px); box-shadow: 0 10px 24px rgba(15,23,42,0.08); }}
  .med-card.st-exact {{ border-right-color: #10B981; }}
  .med-card.st-market {{ border-right-color: #0284C7; }}
  .med-card.st-fuzzy {{ border-right-color: #F59E0B; }}
  .med-card.st-active {{ border-right-color: #6366F1; }}
  .med-card.st-unm {{ border-right-color: #F43F5E; }}

  .med-header {{
    display: flex; align-items: center; justify-content: space-between;
    gap: 10px; flex-wrap: wrap; margin-bottom: 9px;
  }}
  .med-title-wrap {{ display: flex; align-items: center; gap: 10px; min-width: 0; flex: 1; }}
  /* Drug Box Thumbnail replacing index number inside Rx cards */
  .med-thumb-wrap {{
    position: relative; width: 62px; height: 62px; min-width: 62px; min-height: 62px; max-width: 62px; max-height: 62px;
    flex-shrink: 0; border-radius: 13px; background: #FFFFFF; border: 1.5px solid var(--border);
    overflow: visible; box-shadow: 0 4px 12px rgba(15,23,42,0.07);
  }}
  body.dark .med-thumb-wrap {{ background: #0E172A; }}
  .med-thumb-inner {{
    width: 100%; height: 100%; border-radius: 11px; overflow: hidden;
    display: flex; align-items: center; justify-content: center; padding: 3px;
  }}
  .med-thumb-img {{
    max-width: 100%; max-height: 100%; width: auto; height: auto;
    object-fit: contain; border-radius: 8px; cursor: zoom-in; display: block;
  }}
  .med-thumb-fallback {{
    width: 100%; height: 100%; border-radius: 11px;
    background: linear-gradient(135deg, rgba(13,148,136,0.14), rgba(79,70,229,0.14));
    color: var(--primary); display: grid; place-items: center; font-size: 22px;
  }}
  .med-num-badge {{
    position: absolute; top: -7px; right: -7px; z-index: 2; min-width: 22px; height: 22px; padding: 0 5px;
    border-radius: 99px; background: linear-gradient(135deg, #0D9488, #4F46E5);
    color: #fff; font-weight: 800; font-size: 11px; display: grid; place-items: center;
    box-shadow: 0 2px 8px rgba(79,70,229,0.35); border: 2px solid var(--card);
  }}
  .eda-thumb-cell {{ display: flex; align-items: center; gap: 11px; }}
  .eda-thumb {{
    width: 46px; height: 46px; min-width: 46px; max-width: 46px; max-height: 46px;
    border-radius: 10px; background: #FFFFFF; border: 1px solid var(--border);
    object-fit: contain; padding: 2px; flex-shrink: 0; cursor: zoom-in; overflow: hidden; display: block;
  }}
  body.dark .eda-thumb {{ background: #0E172A; }}
  .eda-thumb-ph {{
    width: 46px; height: 46px; border-radius: 10px; flex-shrink: 0;
    background: var(--soft-2); color: var(--muted); display: grid; place-items: center; font-size: 16px;
  }}

  /* ==================== OTC E-COMMERCE STOREFRONT ==================== */
  .otc-cats-bar {{
    display: flex; gap: 7px; flex-wrap: wrap; margin-bottom: 14px;
  }}
  .otc-cat-chip {{
    border: 1px solid var(--border); background: var(--card); color: var(--text);
    padding: 7px 12px; border-radius: 99px; font-family: inherit; font-size: 12px; font-weight: 700;
    cursor: pointer; transition: 0.16s; display: inline-flex; align-items: center; gap: 6px;
  }}
  .otc-cat-chip span {{ font-size: 10.5px; opacity: 0.72; font-weight: 800; }}
  .otc-cat-chip:hover {{ border-color: var(--indigo); color: var(--indigo); }}
  .otc-cat-chip.active {{
    background: linear-gradient(135deg, #0D9488, #4F46E5); color: #fff; border-color: transparent;
    box-shadow: 0 4px 12px rgba(79,70,229,0.24);
  }}
  .otc-grid {{
    display: grid; grid-template-columns: repeat(auto-fill, minmax(min(100%, 255px), 1fr));
    gap: 16px; width: 100%;
  }}
  .otc-card {{
    background: var(--card); border: 1px solid var(--border); border-radius: 18px;
    overflow: hidden; box-shadow: var(--shadow); display: flex; flex-direction: column;
    transition: transform 0.2s cubic-bezier(0.22,1,0.36,1), border-color 0.2s, box-shadow 0.2s;
    animation: cardStagger 0.25s cubic-bezier(0.22,1,0.36,1) both;
  }}
  .otc-card:hover {{ transform: translateY(-4px); border-color: var(--indigo); box-shadow: 0 14px 30px rgba(15,23,42,0.11); }}
  .otc-stage {{
    position: relative; height: 170px; background: #FFFFFF;
    border-bottom: 1px solid var(--border); display: flex; align-items: center; justify-content: center;
    padding: 12px; overflow: hidden;
  }}
  body.dark .otc-stage {{ background: #0C1425; }}
  .otc-stage img {{ max-width: 92%; max-height: 92%; object-fit: contain; cursor: zoom-in; transition: transform 0.2s; }}
  .otc-card:hover .otc-stage img {{ transform: scale(1.05); }}
  .otc-stage-ph {{ font-size: 44px; color: var(--primary); opacity: 0.35; }}
  .otc-price-float {{
    position: absolute; bottom: 10px; left: 10px;
    background: linear-gradient(135deg, #0D9488, #0F766E); color: #fff;
    padding: 4px 10px; border-radius: 99px; font-size: 13px; font-weight: 800;
    box-shadow: 0 4px 12px rgba(13,148,136,0.32); display: inline-flex; align-items: center; gap: 5px;
  }}
  .otc-old-pr {{ text-decoration: line-through; opacity: 0.78; font-size: 11px; font-weight: 600; }}
  .otc-cat-float {{
    position: absolute; top: 10px; right: 10px; max-width: 68%;
    background: rgba(15,23,42,0.75); backdrop-filter: blur(6px); color: #fff;
    padding: 3px 9px; border-radius: 99px; font-size: 10.5px; font-weight: 700;
    white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
  }}
  .otc-body {{ padding: 13px 14px; display: flex; flex-direction: column; flex: 1; gap: 5px; }}
  .otc-ar {{ font-size: 14px; font-weight: 800; color: var(--text); line-height: 1.4; }}
  .otc-en {{ font-size: 12.2px; font-weight: 700; color: var(--muted); direction: ltr; text-align: right; }}
  .otc-act {{ font-size: 11.5px; color: var(--primary-text); font-weight: 600; direction: ltr; text-align: right; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }}
  .otc-actions {{
    margin-top: auto; padding-top: 10px; border-top: 1px dashed var(--border);
    display: flex; gap: 6px;
  }}
  .otc-actions button {{
    flex: 1; border: 1px solid var(--border); background: var(--soft); color: var(--text);
    padding: 7px 8px; border-radius: 10px; font-family: inherit; font-size: 11.8px; font-weight: 800;
    cursor: pointer; display: inline-flex; align-items: center; justify-content: center; gap: 5px; transition: 0.15s;
  }}
  .otc-actions button.det:hover {{ background: linear-gradient(135deg, #0D9488, #4F46E5); color: #fff; border-color: transparent; }}
  .otc-actions button.sim:hover {{ background: #4F46E5; color: #fff; border-color: transparent; }}

  .med-idx {{
    width: 30px; height: 30px; border-radius: 10px;
    background: linear-gradient(135deg, #0D9488, #4F46E5);
    color: #fff; font-weight: 800; font-size: 13px; display: grid; place-items: center; flex-shrink: 0;
  }}
  .med-name {{
    font-size: 16.5px; font-weight: 800; direction: ltr; text-align: right; color: var(--text);
    overflow-wrap: anywhere; word-break: break-word; min-width: 0;
  }}
  .med-card-tools {{ display: flex; gap: 5px; flex-shrink: 0; }}
  .mtool {{
    width: 30px; height: 30px; border-radius: 9px;
    border: 1px solid var(--border); background: var(--card); color: var(--muted);
    cursor: pointer; display: grid; place-items: center; font-size: 12px; transition: 0.15s;
  }}
  .mtool.edit:hover {{ border-color: #2563EB; color: #2563EB; background: #EFF6FF; }}
  .mtool.del:hover  {{ border-color: #E11D48; color: #E11D48; background: #FFF1F2; }}

  /* Colorful Clinical Labels */
  .lbl-row {{ display: flex; flex-wrap: wrap; gap: 6px; align-items: center; margin-bottom: 9px; }}
  .clbl {{
    display: inline-flex; align-items: center; gap: 5px; max-width: 100%;
    padding: 3.5px 10px; border-radius: 99px; font-size: 11.8px; font-weight: 700;
    white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
  }}
  .clbl-exact  {{ background: #DCFCE7; color: #15803D; border: 1px solid #86EFAC; }}
  .clbl-market {{ background: #E0F2FE; color: #0369A1; border: 1px solid #7DD3FC; }}
  .clbl-fuzzy  {{ background: #FEF3C7; color: #B45309; border: 1px solid #FDE68A; }}
  .clbl-arch   {{ background: #F1F5F9; color: #475569; border: 1px solid #CBD5E1; }}
  body.dark .clbl-arch {{ background: rgba(148,163,184,0.18); color: #CBD5E1; border-color: rgba(148,163,184,0.35); }}

  /* Rx Curation Action Bar (Ready / Unclear / Archive / Note) */
  .cur-bar {{
    display: flex; flex-wrap: wrap; align-items: center; gap: 7px;
    padding: 10px 16px; background: var(--soft); border-bottom: 1px solid var(--border);
  }}
  .cur-lbl {{ font-size: 12px; font-weight: 800; color: var(--muted); margin-left: 4px; display: inline-flex; align-items: center; gap: 5px; }}
  .cur-btn {{
    border: 1.5px solid var(--border); background: var(--card); color: var(--text);
    padding: 6px 11px; border-radius: 10px; font-family: inherit; font-size: 12.2px;
    font-weight: 800; cursor: pointer; display: inline-flex; align-items: center; gap: 6px;
    transition: all .16s;
  }}
  .cur-btn:hover {{ transform: translateY(-1px); border-color: var(--indigo); }}
  .cur-btn.act-ready {{ background: #10B981; color: #fff; border-color: #059669; box-shadow: 0 4px 12px rgba(16,185,129,0.28); }}
  .cur-btn.act-unclear {{ background: #F59E0B; color: #fff; border-color: #D97706; box-shadow: 0 4px 12px rgba(245,158,11,0.28); }}
  .cur-btn.act-archived {{ background: #E11D48; color: #fff; border-color: #BE123C; box-shadow: 0 4px 12px rgba(225,29,72,0.26); }}
  .cur-note-chip {{
    font-size: 11.8px; font-weight: 700; color: var(--muted); background: var(--soft-2);
    padding: 4px 10px; border-radius: 99px; max-width: 100%; overflow: hidden; text-overflow: ellipsis; white-space: nowrap;
  }}
  .g-card.is-archived {{ opacity: 0.62; border: 1.5px dashed #F43F5E; }}
  .clbl-active {{ background: #E0E7FF; color: #4338CA; border: 1px solid #C7D2FE; }}
  .clbl-unm    {{ background: #FFE4E6; color: #BE123C; border: 1px solid #FECDD3; }}
  .clbl-str    {{ background: #E0F2FE; color: #0369A1; border: 1px solid #BAE6FD; }}
  .clbl-frm    {{ background: #F3E8FF; color: #7E22CE; border: 1px solid #E9D5FF; }}
  .clbl-price  {{ background: #FEF9C3; color: #854D0E; border: 1px solid #FEF08A; }}
  .clbl-dose   {{ background: #CCFBF1; color: #0F766E; border: 1px solid #99F6E4; }}
  .clbl-edited {{ background: #EDE9FE; color: #6D28D9; border: 1px solid #C4B5FD; }}

  body.dark .clbl-exact  {{ background: rgba(16,185,129,0.18); color: #6EE7B7; border-color: rgba(16,185,129,0.35); }}
  body.dark .clbl-market {{ background: rgba(14,165,233,0.20); color: #7DD3FC; border-color: rgba(56,189,248,0.40); }}
  body.dark .clbl-fuzzy  {{ background: rgba(245,158,11,0.18); color: #FCD34D; border-color: rgba(245,158,11,0.35); }}
  body.dark .clbl-active {{ background: rgba(99,102,241,0.22); color: #A5B4FC; border-color: rgba(99,102,241,0.4); }}
  body.dark .clbl-unm    {{ background: rgba(244,63,94,0.18); color: #FDA4AF; border-color: rgba(244,63,94,0.35); }}
  body.dark .clbl-str    {{ background: rgba(14,165,233,0.18); color: #7DD3FC; border-color: rgba(14,165,233,0.35); }}
  body.dark .clbl-frm    {{ background: rgba(168,85,247,0.18); color: #D8B4FE; border-color: rgba(168,85,247,0.35); }}
  body.dark .clbl-price  {{ background: rgba(234,179,8,0.2); color: #FDE047; border-color: rgba(234,179,8,0.35); }}
  body.dark .clbl-dose   {{ background: rgba(20,184,166,0.18); color: #5EEAD4; border-color: rgba(20,184,166,0.35); }}
  body.dark .clbl-edited {{ background: rgba(139,92,246,0.22); color: #DDD6FE; border-color: rgba(139,92,246,0.4); }}

  /* Separated Clickable Active Ingredient Pills */
  .ing-wrap {{
    display: flex; flex-wrap: wrap; gap: 6px; align-items: center; flex: 1 1 200px; min-width: 0;
  }}
  .ing-chip {{
    display: inline-flex; align-items: center; gap: 5px; direction: ltr;
    padding: 4px 10px; border-radius: 99px; font-size: 11.5px; font-weight: 700;
    background: rgba(13,148,136,0.10); color: var(--primary-text);
    border: 1px solid rgba(13,148,136,0.28); cursor: pointer; transition: 0.15s;
    max-width: 100%; overflow-wrap: anywhere;
  }}
  .ing-chip:hover {{
    background: #0D9488; color: #fff; border-color: #0D9488; transform: translateY(-1px);
  }}
  body.dark .ing-chip {{
    background: rgba(20,184,166,0.15); color: #5EEAD4; border-color: rgba(20,184,166,0.34);
  }}
  body.dark .ing-chip:hover {{ background: #14B8A6; color: #042F2E; }}

  /* Clean 3-Tab Download Center Sub-Navigation */
  .dl-subtabs {{
    display: flex; gap: 8px; flex-wrap: wrap; margin: 4px 0 18px 0;
    padding: 6px; background: var(--card); border: 1px solid var(--border);
    border-radius: 16px; box-shadow: var(--shadow);
  }}
  .dl-subtab {{
    flex: 1 1 180px; border: none; background: transparent; color: var(--muted);
    padding: 11px 14px; border-radius: 12px; font-family: inherit; font-size: 13.5px; font-weight: 800;
    cursor: pointer; transition: 0.16s; display: inline-flex; align-items: center; justify-content: center; gap: 8px;
  }}
  .dl-subtab:hover {{ background: var(--soft); color: var(--text); }}
  .dl-subtab.active {{
    background: linear-gradient(135deg, #0D9488, #4F46E5); color: #fff;
    box-shadow: 0 5px 15px rgba(79,70,229,0.26);
  }}
  .dl-group-lbl {{
    font-size: 11px; font-weight: 800; color: var(--muted); margin: 8px 0 5px 0;
    display: flex; align-items: center; gap: 5px;
  }}
  .dl-btn.img-zip {{
    background: linear-gradient(135deg, #D97706, #EA580C); color: #fff; border-color: transparent;
  }}

  .med-footer {{
    display: flex; align-items: center; justify-content: space-between;
    gap: 10px; flex-wrap: wrap; padding-top: 8px; border-top: 1px dashed var(--border);
  }}
  .med-active-txt {{
    font-size: 12px; color: var(--muted); font-weight: 600;
    display: flex; align-items: center; gap: 6px; flex: 1 1 160px; min-width: 0;
  }}
  .med-active-txt span {{ direction: ltr; text-align: right; color: var(--text); opacity: 0.86; overflow-wrap: anywhere; word-break: break-word; }}

  .btn-alt-pill {{
    border: 1px solid rgba(79,70,229,0.28); background: rgba(79,70,229,0.08); color: var(--indigo);
    padding: 5px 12px; border-radius: 99px; font-family: inherit; font-size: 11.8px; font-weight: 800;
    cursor: pointer; display: inline-flex; align-items: center; gap: 6px; transition: 0.15s;
  }}
  .btn-alt-pill:hover {{ background: #4F46E5; color: #fff; border-color: #4F46E5; }}

  .quiz-box {{
    text-align: center; padding: 56px 20px; background: var(--soft); border-radius: 16px; border: 2px dashed var(--border);
  }}
  .quiz-box i {{ font-size: 36px; color: var(--indigo); margin-bottom: 10px; }}

  /* Grid View */
  .grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(min(100%, 280px), 1fr)); gap: 16px; width: 100%; }}
  .g-card {{
    background: var(--card); border: 1px solid var(--border); border-radius: 16px; overflow: hidden;
    box-shadow: var(--shadow); cursor: pointer;
    transition: transform 0.2s cubic-bezier(0.22, 1, 0.36, 1), border-color 0.2s, box-shadow 0.2s;
    animation: cardStagger 0.28s cubic-bezier(0.22, 1, 0.36, 1) both;
  }}
  .g-card:hover {{ transform: translateY(-4px); border-color: var(--indigo); box-shadow: 0 14px 28px rgba(15,23,42,0.1); }}
  .g-card img {{ width: 100%; height: 205px; object-fit: contain; background: var(--img-bg); display: block; }}
  .g-info {{ padding: 13px 15px; }}
  .g-top {{ display: flex; justify-content: space-between; align-items: center; font-size: 13px; font-weight: 800; margin-bottom: 6px; }}
  .g-meds {{ font-size: 12.5px; color: var(--muted); direction: ltr; text-align: right; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }}

  /* Comfortable Modern EDA Table */
  .eda-table-card {{ background: var(--card); border: 1px solid var(--border); border-radius: 18px; box-shadow: var(--shadow); overflow: hidden; }}
  .eda-scope-bar {{
    display: flex; flex-wrap: wrap; gap: 8px; align-items: center;
    background: var(--card); border: 1px solid var(--border); border-radius: 16px;
    padding: 7px; margin-bottom: 14px; box-shadow: var(--shadow);
  }}
  .eda-scope-btn {{
    flex: 1 1 200px; border: none; background: transparent; color: var(--muted);
    font-family: inherit; font-size: 13.5px; font-weight: 800; padding: 10px 14px;
    border-radius: 12px; cursor: pointer; display: inline-flex; align-items: center;
    justify-content: center; gap: 8px; transition: all .2s;
  }}
  .eda-scope-btn:hover {{ background: var(--soft-2); color: var(--text); }}
  .eda-scope-btn.active {{
    background: linear-gradient(135deg, var(--primary), var(--indigo)); color: #fff;
    box-shadow: 0 6px 16px rgba(79,70,229,0.25);
  }}
  .eda-scope-cnt {{
    padding: 2px 8px; border-radius: 99px; font-size: 11.5px; font-weight: 800;
    background: rgba(15,23,42,0.08);
  }}
  .eda-scope-btn.active .eda-scope-cnt {{ background: rgba(255,255,255,0.22); color: #fff; }}
  body.dark .eda-scope-cnt {{ background: rgba(255,255,255,0.1); }}
  .eda-scroll {{ overflow-x: auto; }}
  table.eda-tbl {{ width: 100%; border-collapse: separate; border-spacing: 0; font-size: 13.5px; }}
  table.eda-tbl thead th {{
    background: linear-gradient(135deg, #0F172A, #1E3A8A, #0F766E);
    color: #F8FAFC; padding: 14px 15px; text-align: right; font-weight: 700; font-size: 13px; white-space: nowrap;
  }}
  table.eda-tbl thead th i {{ margin-left: 6px; color: #5EEAD4; }}
  table.eda-tbl tbody td {{ padding: 14px 15px; border-bottom: 1px solid var(--border); vertical-align: middle; }}
  table.eda-tbl tbody tr:nth-child(even) {{ background: var(--soft); }}
  table.eda-tbl tbody tr:hover {{ background: var(--row-hover); }}
  table.eda-tbl tbody tr:last-child td {{ border-bottom: none; }}
  .td-brand {{ font-weight: 800; font-size: 14.5px; direction: ltr; text-align: right; }}
  .td-ar {{ font-size: 12.5px; color: var(--muted); margin-top: 2px; }}
  .td-active {{ font-size: 12.5px; direction: ltr; text-align: right; color: var(--primary-text); font-weight: 600; max-width: 300px; }}
  .td-comp {{ font-size: 12px; color: var(--muted); max-width: 170px; }}

  /* ==================== DOWNLOAD CENTER (PASSWORD PROTECTED) ==================== */
  .lock-screen {{
    max-width: 460px; margin: 42px auto;
    background: var(--card); border: 1px solid var(--border); border-radius: 24px;
    padding: 36px 28px; text-align: center; box-shadow: var(--shadow);
    animation: modalIn 0.3s cubic-bezier(0.22, 1, 0.36, 1);
  }}
  .lock-icon {{
    width: 72px; height: 72px; margin: 0 auto 16px auto; border-radius: 22px;
    background: linear-gradient(135deg, #0D9488, #4F46E5);
    color: #fff; display: grid; place-items: center; font-size: 30px;
    box-shadow: 0 10px 26px rgba(79, 70, 229, 0.32);
  }}
  .pw-wrap {{ position: relative; margin: 18px 0 14px 0; }}
  .pw-wrap input {{
    width: 100%; padding: 13px 16px 13px 44px; border-radius: 13px;
    border: 1.5px solid var(--border); background: var(--soft); color: var(--text);
    font-size: 15px; font-family: Consolas, monospace; outline: none; direction: ltr; text-align: center;
  }}
  .pw-wrap input:focus {{ border-color: var(--indigo); background: var(--card); }}
  .pw-eye {{
    position: absolute; left: 12px; top: 50%; transform: translateY(-50%);
    border: none; background: transparent; color: var(--muted); cursor: pointer; font-size: 15px;
  }}
  .btn-unlock {{
    width: 100%; padding: 13px; border: none; border-radius: 13px;
    background: linear-gradient(135deg, #0D9488, #4F46E5); color: #fff;
    font-family: inherit; font-size: 14.5px; font-weight: 800; cursor: pointer;
    box-shadow: 0 6px 18px rgba(79, 70, 229, 0.28); transition: 0.16s;
  }}
  .btn-unlock:hover {{ opacity: 0.94; transform: translateY(-1px); }}
  .pw-err {{ color: #E11D48; font-size: 13px; font-weight: 700; margin-top: 10px; min-height: 20px; }}

  .dl-kpis {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 210px), 1fr)); gap: 14px; margin-bottom: 20px; width: 100%; }}
  .dl-kpi {{
    background: var(--card); border: 1px solid var(--border); border-radius: 16px;
    padding: 16px 18px; box-shadow: var(--shadow); border-top: 4px solid var(--primary); min-width: 0;
  }}
  .dl-kpi .lbl {{ font-size: 12.5px; color: var(--muted); font-weight: 700; }}
  .dl-kpi .val {{ font-size: 25px; font-weight: 800; margin: 4px 0 2px 0; }}
  .dl-kpi .sub {{ font-size: 12px; color: var(--primary-text); font-weight: 700; }}

  .dl-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 290px), 1fr)); gap: 16px; margin-bottom: 22px; width: 100%; }}
  .dl-card {{
    background: var(--card); border: 1px solid var(--border); border-radius: 18px;
    padding: 18px 20px; box-shadow: var(--shadow); display: flex; flex-direction: column; justify-content: space-between; min-width: 0;
  }}
  .dl-card h3 {{ margin: 0 0 6px 0; font-size: 15.5px; display: flex; align-items: center; gap: 9px; }}
  .dl-card p {{ margin: 0 0 14px 0; font-size: 13px; color: var(--muted); }}
  .dl-btns {{ display: flex; gap: 8px; flex-wrap: wrap; }}
  .dl-btn {{
    border: 1px solid var(--border); background: var(--soft); color: var(--text);
    padding: 8px 13px; border-radius: 10px; font-family: inherit; font-size: 12.5px; font-weight: 800;
    cursor: pointer; display: inline-flex; align-items: center; gap: 6px; transition: 0.15s;
  }}
  .dl-btn:hover {{ background: linear-gradient(135deg, #0D9488, #4F46E5); color: #fff; border-color: transparent; }}
  .dl-btn.primary {{ background: linear-gradient(135deg, #0D9488, #4F46E5); color: #fff; border-color: transparent; }}
  .dl-btn.zip {{ background: linear-gradient(135deg, #0F766E, #2563EB); color: #fff; border-color: transparent; box-shadow: 0 4px 12px rgba(37,99,235,0.22); }}
  .dl-btn.zip:hover {{ opacity: 0.93; }}
  .dl-btn.qwen {{ background: linear-gradient(135deg, #7C3AED, #4F46E5); color: #fff; border-color: transparent; }}

  .dl-hero {{
    background: linear-gradient(135deg, #0F172A 0%, #1E3A8A 55%, #0F766E 100%);
    color: #fff; border-radius: 22px; padding: 22px 24px; margin-bottom: 18px;
    box-shadow: 0 14px 34px rgba(15, 23, 42, 0.22);
    display: flex; align-items: center; justify-content: space-between; gap: 18px; flex-wrap: wrap;
  }}
  .dl-hero h3 {{ margin: 0 0 6px 0; font-size: 18.5px; display: flex; align-items: center; gap: 9px; }}
  .dl-hero p {{ margin: 0 0 12px 0; color: #CBD5E1; font-size: 13.3px; max-width: 680px; }}
  .dl-meta-row {{ display: flex; flex-wrap: wrap; gap: 6px; margin-bottom: 12px; }}
  .dl-chip {{
    display: inline-flex; align-items: center; gap: 5px;
    padding: 3px 9px; border-radius: 99px; font-size: 11.5px; font-weight: 800;
    background: var(--soft); border: 1px solid var(--border); color: var(--muted);
  }}
  .dl-chip.sz {{ background: rgba(13,148,136,0.12); color: var(--primary-text); border-color: rgba(13,148,136,0.3); }}
  .dl-chip.fmt {{ background: rgba(79,70,229,0.11); color: var(--indigo); border-color: rgba(79,70,229,0.28); }}
  .dl-hero .dl-chip {{ background: rgba(255,255,255,0.14); color: #F8FAFC; border-color: rgba(255,255,255,0.22); }}
  .dl-seg {{ display: flex; flex-wrap: wrap; gap: 5px; margin-bottom: 11px; }}
  .dl-seg button {{
    border: 1px solid var(--border); background: var(--soft); color: var(--muted);
    padding: 4.5px 10px; border-radius: 99px; font-family: inherit; font-size: 11.5px; font-weight: 800;
    cursor: pointer; transition: 0.14s;
  }}
  .dl-seg button.active {{ background: var(--indigo); color: #fff; border-color: transparent; }}
  .zip-bar-track {{
    width: 100%; height: 14px; background: var(--soft); border: 1px solid var(--border);
    border-radius: 99px; overflow: hidden; margin: 12px 0 8px 0;
  }}
  .zip-bar-fill {{
    height: 100%; width: 0%; background: linear-gradient(90deg, #0D9488, #4F46E5);
    border-radius: 99px; transition: width 0.15s ease;
  }}

  /* ==================== MODALS (EDIT & CONFIRMATION) ==================== */
  .modal-bg {{
    display: none; position: fixed; inset: 0; z-index: 110;
    background: rgba(7, 13, 25, 0.68); backdrop-filter: blur(6px);
    align-items: center; justify-content: center; padding: 18px;
  }}
  .modal-bg.open {{ display: flex; }}
  .modal-box {{
    width: 100%; max-width: 520px;
    background: var(--card); border: 1px solid var(--border); border-radius: 22px;
    box-shadow: 0 24px 60px rgba(0,0,0,0.35); overflow: hidden;
    animation: modalIn 0.24s cubic-bezier(0.22, 1, 0.36, 1);
  }}
  .modal-head {{
    padding: 16px 20px; background: linear-gradient(135deg, #0F172A, #1E3A8A);
    color: #fff; display: flex; align-items: center; justify-content: space-between;
  }}
  .modal-head h3 {{ margin: 0; font-size: 16px; display: flex; align-items: center; gap: 8px; }}
  .modal-close {{ border: none; background: rgba(255,255,255,0.16); color: #fff; width: 32px; height: 32px; border-radius: 9px; cursor: pointer; }}
  .modal-body {{ padding: 18px 20px; max-height: 74vh; overflow-y: auto; }}
  .fg {{ margin-bottom: 12px; position: relative; }}
  .fg label {{ display: block; font-size: 12.5px; font-weight: 800; color: var(--muted); margin-bottom: 5px; }}
  .fg input, .fg select {{
    width: 100%; padding: 10px 13px; border-radius: 11px;
    border: 1.5px solid var(--border); background: var(--soft); color: var(--text);
    font-family: inherit; font-size: 14px; outline: none;
  }}
  .fg input:focus, .fg select:focus {{ border-color: var(--indigo); background: var(--card); }}
  .fg-row {{ display: grid; grid-template-columns: 1fr 1fr; gap: 10px; }}

  .ac-drop {{
    position: absolute; top: 100%; left: 0; right: 0; z-index: 20;
    background: var(--card); border: 1px solid var(--border); border-radius: 12px;
    box-shadow: 0 12px 28px rgba(0,0,0,0.18); max-height: 190px; overflow-y: auto; margin-top: 4px;
  }}
  .ac-item {{
    padding: 9px 12px; cursor: pointer; border-bottom: 1px solid var(--border);
    display: flex; justify-content: space-between; align-items: center; gap: 8px; font-size: 13px;
  }}
  .ac-item:hover {{ background: var(--row-hover); }}

  .modal-foot {{
    padding: 14px 20px; border-top: 1px solid var(--border); background: var(--soft);
    display: flex; justify-content: flex-end; gap: 9px;
  }}
  .confirm-diff {{
    background: var(--soft); border: 1px solid var(--border); border-radius: 12px;
    padding: 12px 14px; margin: 12px 0; font-size: 13.5px; line-height: 1.7;
  }}

  .pager {{ display: flex; justify-content: center; align-items: center; gap: 14px; margin-top: 22px; }}
  #lb {{
    display: none; position: fixed; inset: 0; background: rgba(5,10,20,0.92); backdrop-filter: blur(6px);
    z-index: 120; align-items: center; justify-content: center; padding: 20px; cursor: zoom-out;
  }}
  #lb img {{ max-width: 94vw; max-height: 90vh; object-fit: contain; border-radius: 10px; }}
  .toast {{
    position: fixed; bottom: 22px; left: 22px; background: #0F172A; color: #fff;
    padding: 11px 18px; border-radius: 12px; font-size: 13px; font-weight: 700;
    opacity: 0; transform: translateY(14px); pointer-events: none; transition: 0.22s; z-index: 140;
    display: flex; align-items: center; gap: 8px; box-shadow: 0 10px 28px rgba(0,0,0,0.3);
  }}
  .toast.show {{ opacity: 1; transform: translateY(0); }}
  .hidden {{ display: none !important; }}

  /* ==================== MOBILE RESPONSIVE (ZERO OVERFLOW FROM 320px TO 860px) ==================== */
  @media (max-width: 860px) {{
    header {{ padding: 10px 12px; }}
    .head-in {{ gap: 10px; width: 100%; }}
    .logo {{ font-size: 16px; gap: 9px; }}
    .logo-dot {{ width: 34px; height: 34px; border-radius: 10px; font-size: 15px; }}
    .icon-btn {{ width: 34px; height: 34px; border-radius: 10px; }}
    .sync-dot {{ display: none; }}

    /* Clean 2x2 Grid Tabs on Mobile — ALL 4 tabs 100% visible, ZERO horizontal clipping! */
    .tabs {{
      order: 3; width: 100%; max-width: 100%;
      display: grid; grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 6px; padding: 5px; border-radius: 14px;
    }}
    .tabs button {{
      width: 100%; min-width: 0; justify-content: center;
      padding: 9px 6px; font-size: 11.8px; gap: 4px;
      white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
    }}
    .tabs button .cnt {{ font-size: 10.5px; padding: 1px 6px; flex-shrink: 0; }}

    main {{ margin: 12px auto 34px auto; padding: 0 10px; }}
    .search-strip {{ flex-direction: column; align-items: stretch; gap: 10px; margin-bottom: 14px; }}
    .search-wrap {{ max-width: 100%; width: 100%; flex: none; }}
    .search-input {{ padding: 10px 38px 10px 12px; font-size: 13.5px; }}

    /* Wrap filter pills cleanly inside screen width — ZERO off-screen cut-off! */
    .pill-row {{
      width: 100%; max-width: 100%;
      display: flex; flex-wrap: wrap; gap: 6px;
      overflow-x: visible; padding-bottom: 0;
    }}
    .pill {{
      flex: 0 1 auto; padding: 7px 10px; font-size: 11.8px; gap: 5px;
      border-radius: 10px;
    }}

    /* Prescription Image Viewer + Non-overlapping Floating Toolbar */
    .card {{ border-radius: 16px; }}
    .img-box {{
      height: 360px; max-height: 52vh;
      padding: 46px 8px 8px 8px;
    }}
    .img-box img {{ max-width: 100%; max-height: 100%; }}
    .img-float-tools {{ top: 8px; left: 8px; padding: 4px; gap: 3px; border-radius: 10px; }}
    .img-float-tools button {{ width: 28px; height: 28px; font-size: 12px; }}

    /* Compact Thumb-Friendly Nav Bar */
    .rx-nav {{ padding: 10px 10px; gap: 6px; }}
    .nav-btn {{ padding: 7px 11px; font-size: 12px; gap: 5px; border-radius: 10px; flex-shrink: 0; }}
    .jump-wrap {{ gap: 4px; font-size: 12px; }}
    .jump-wrap input {{ width: 50px; padding: 5px 4px; font-size: 12.5px; }}

    /* Answer Panel & Drug Cards */
    .ans-head {{ padding: 12px 12px; gap: 8px; }}
    .ans-title {{ font-size: 14px; gap: 6px; }}
    .ans-body {{ padding: 12px; }}
    .med-card {{ padding: 12px; border-radius: 14px; }}
    .med-name {{ font-size: 15px; }}
    .med-idx {{ width: 26px; height: 26px; font-size: 12px; border-radius: 8px; }}
    .clbl {{ font-size: 11px; padding: 3px 8px; white-space: normal; line-height: 1.35; }}
    .med-active-txt {{ flex: 1 1 100%; min-width: 0; }}
    /* Separated Clickable Active Ingredient Pills */
  .ing-wrap {{
    display: flex; flex-wrap: wrap; gap: 6px; align-items: center; flex: 1 1 200px; min-width: 0;
  }}
  .ing-chip {{
    display: inline-flex; align-items: center; gap: 5px; direction: ltr;
    padding: 4px 10px; border-radius: 99px; font-size: 11.5px; font-weight: 700;
    background: rgba(13,148,136,0.10); color: var(--primary-text);
    border: 1px solid rgba(13,148,136,0.28); cursor: pointer; transition: 0.15s;
    max-width: 100%; overflow-wrap: anywhere;
  }}
  .ing-chip:hover {{
    background: #0D9488; color: #fff; border-color: #0D9488; transform: translateY(-1px);
  }}
  body.dark .ing-chip {{
    background: rgba(20,184,166,0.15); color: #5EEAD4; border-color: rgba(20,184,166,0.34);
  }}
  body.dark .ing-chip:hover {{ background: #14B8A6; color: #042F2E; }}

  /* Clean 3-Tab Download Center Sub-Navigation */
  .dl-subtabs {{
    display: flex; gap: 8px; flex-wrap: wrap; margin: 4px 0 18px 0;
    padding: 6px; background: var(--card); border: 1px solid var(--border);
    border-radius: 16px; box-shadow: var(--shadow);
  }}
  .dl-subtab {{
    flex: 1 1 180px; border: none; background: transparent; color: var(--muted);
    padding: 11px 14px; border-radius: 12px; font-family: inherit; font-size: 13.5px; font-weight: 800;
    cursor: pointer; transition: 0.16s; display: inline-flex; align-items: center; justify-content: center; gap: 8px;
  }}
  .dl-subtab:hover {{ background: var(--soft); color: var(--text); }}
  .dl-subtab.active {{
    background: linear-gradient(135deg, #0D9488, #4F46E5); color: #fff;
    box-shadow: 0 5px 15px rgba(79,70,229,0.26);
  }}
  .dl-group-lbl {{
    font-size: 11px; font-weight: 800; color: var(--muted); margin: 8px 0 5px 0;
    display: flex; align-items: center; gap: 5px;
  }}
  .dl-btn.img-zip {{
    background: linear-gradient(135deg, #D97706, #EA580C); color: #fff; border-color: transparent;
  }}

  .med-footer {{ flex-direction: column; align-items: stretch; gap: 8px; }}
    .btn-alt-pill {{ justify-content: center; width: 100%; padding: 7px 12px; }}
    .ans-bottom-bar {{ flex-direction: column; align-items: stretch; }}
    .btn-add-drug, .btn-revert {{ width: 100%; justify-content: center; }}

    /* Grid View on Mobile */
    .grid {{ grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px; }}
    .g-card img {{ height: 140px; }}
    .g-info {{ padding: 9px 10px; }}
    .g-top {{ font-size: 11.5px; }}

    /* Download Center Mobile */
    .lock-screen {{ margin: 20px auto; padding: 24px 16px; border-radius: 18px; }}
    .dl-kpis {{ grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px; }}
    .dl-kpi {{ padding: 12px; }}
    .dl-kpi .val {{ font-size: 20px; }}
    .dl-grid {{ grid-template-columns: minmax(0, 1fr); gap: 12px; }}
    .dl-card {{ padding: 14px; }}
    .dl-btns {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(115px, 1fr)); gap: 7px; }}
    .dl-btn {{ justify-content: center; font-size: 12px; padding: 8px 8px; }}

    /* Modals Mobile */
    .modal-bg {{ padding: 10px; }}
    .modal-box {{ border-radius: 18px; max-height: 92dvh; display: flex; flex-direction: column; }}
    .modal-body {{ padding: 14px; flex: 1; overflow-y: auto; }}
    .modal-foot {{ padding: 12px 14px; }}
    .fg-row {{ grid-template-columns: minmax(0, 1fr); }}

    /* EDA Table -> Clean Stacked Mobile Cards */
    .eda-table-card {{ background: transparent; border: none; box-shadow: none; overflow: visible; }}
    .eda-scroll {{ overflow-x: visible; }}
    table.eda-tbl thead {{ display: none; }}
    table.eda-tbl, table.eda-tbl tbody, table.eda-tbl tr, table.eda-tbl td {{ display: block; width: 100%; max-width: 100%; }}
    table.eda-tbl tbody tr {{
      background: var(--card) !important; border: 1px solid var(--border);
      border-radius: 16px; padding: 12px; margin-bottom: 11px; box-shadow: var(--shadow);
    }}
    table.eda-tbl tbody td {{
      padding: 7px 0; border-bottom: 1px dashed var(--border);
      display: flex; align-items: flex-start; justify-content: space-between; gap: 8px; flex-wrap: wrap;
    }}
    table.eda-tbl tbody td > div {{ max-width: 100%; min-width: 0; }}
    table.eda-tbl tbody td:last-child {{ border-bottom: none; padding-top: 10px; justify-content: stretch; }}
    table.eda-tbl tbody td::before {{ content: attr(data-label); font-size: 11.5px; font-weight: 800; color: var(--muted); flex-shrink: 0; }}
    .td-brand, .td-active, .td-comp {{ max-width: 100%; overflow-wrap: anywhere; word-break: break-word; }}
    .toast {{ left: 10px; right: 10px; bottom: 14px; justify-content: center; font-size: 12.5px; }}
  }}

  @media (max-width: 390px) {{
    .tabs button {{ font-size: 11.2px; padding: 8px 4px; gap: 4px; }}
    .grid {{ grid-template-columns: minmax(0, 1fr); }}
    .jump-wrap span:first-child {{ display: none; }}
  }}
</style>
</head>
<body>

<header>
  <div class="head-in">
    <div class="logo">
      <div class="logo-dot"><i class="fa-solid fa-prescription-bottle-medical"></i></div>
      <span>MedLink Atlas</span>
    </div>

    <nav class="tabs">
      <button id="tSC" class="active" onclick="switchTab('sehacom')">
        <i class="fa-solid fa-file-prescription"></i> صحة كوم <span class="cnt">{sc_cnt}</span>
      </button>
      <button id="tYP" onclick="switchTab('yopharma')">
        <i class="fa-brands fa-telegram"></i> تليجرام <span class="cnt">{yp_cnt}</span>
      </button>
      <button id="tHF" onclick="switchTab('huggingface')">
        <i class="fa-solid fa-face-smile-beam"></i> Hugging Face <span class="cnt">{hf_cnt:,}</span>
      </button>
      <button id="tOTC" onclick="switchTab('otc')">
        <i class="fa-solid fa-store"></i> تصفح الأدوية <span class="cnt">{otc_cnt:,}</span>
      </button>
      <button id="tEDA" onclick="switchTab('eda')">
        <i class="fa-solid fa-database"></i> هيئة الدواء <span class="cnt">{eda_total:,}</span>
      </button>
      <button id="tDL" onclick="switchTab('downloads')">
        <i class="fa-solid fa-cloud-arrow-down"></i> مركز التحميل <span class="cnt" id="editBadgeCnt">0</span>
      </button>
    </nav>

    <div class="head-right">
      <span id="syncIndicator" class="sync-dot" title="حالة الحفظ"><i class="fa-solid fa-hard-drive"></i> حفظ محلي</span>
      <button id="btnTheme" class="icon-btn" title="الوضع الليلي / النهاري" onclick="toggleTheme()">
        <i class="fa-solid fa-moon"></i>
      </button>
    </div>
  </div>
</header>

<main>
  <!-- ==================== PRESCRIPTIONS (SEHACOM + TELEGRAM) ==================== -->
  <section id="rxSec">
    <div class="search-strip">
      <div class="search-wrap">
        <i class="fa-solid fa-magnifying-glass"></i>
        <input id="rxQ" class="search-input" type="text" placeholder="ابحث باسم دواء أو رقم روشتة أو مادة فعالة..." oninput="filterRx()">
      </div>
      <div class="pill-row">
        <button id="fAll" class="pill active" onclick="setSubFilter('all')"><i class="fa-solid fa-layer-group"></i> الكل</button>
        <button id="fDone" class="pill hidden" onclick="setSubFilter('Done')"><i class="fa-solid fa-circle-check"></i> دقيقة</button>
        <button id="fRev" class="pill hidden" onclick="setSubFilter('Review')"><i class="fa-solid fa-clock"></i> مراجعة</button>
        <button id="fCurActive" class="pill" onclick="setCurFilter('active_only')" title="إخفاء الروشتات المؤرشفة"><i class="fa-solid fa-filter"></i> بدون المؤرشفة</button>
        <button id="fCurReady" class="pill" onclick="setCurFilter('ready')"><i class="fa-solid fa-circle-check" style="color:#10B981;"></i> جاهزة <span id="cntCurReady">0</span></button>
        <button id="fCurUnclear" class="pill" onclick="setCurFilter('unclear')"><i class="fa-solid fa-triangle-exclamation" style="color:#F59E0B;"></i> غير واضحة <span id="cntCurUnclear">0</span></button>
        <button id="fCurArch" class="pill" onclick="setCurFilter('archived')"><i class="fa-solid fa-box-archive" style="color:#E11D48;"></i> مؤرشفة <span id="cntCurArch">0</span></button>
        <button id="fEdited" class="pill" onclick="toggleEditedOnly()"><i class="fa-solid fa-user-check"></i> المُعدّلة</button>
        <button id="fFav" class="pill" onclick="toggleFavOnly()"><i class="fa-solid fa-star"></i> المفضلة</button>
        <button id="btnViewToggle" class="pill" onclick="toggleRxMode()"><i class="fa-solid fa-grip"></i> عرض الكل</button>
      </div>
    </div>

    <div id="focusBox" class="rx-layout">
      <div class="card">
        <div id="imgBox" class="img-box" onwheel="wheelZoom(event)">
          <div class="img-float-tools" onmousedown="event.stopPropagation()" ontouchstart="event.stopPropagation()">
            <button id="btnHand" title="أداة اليد — اسحب الصورة بالماوس أو الإصبع" onclick="togglePanMode()"><i class="fa-solid fa-hand"></i></button>
            <button title="تكبير" onclick="zoom(0.35)"><i class="fa-solid fa-magnifying-glass-plus"></i></button>
            <span id="zoomPct" class="zoom-pct">100%</span>
            <button title="تصغير" onclick="zoom(-0.35)"><i class="fa-solid fa-magnifying-glass-minus"></i></button>
            <button title="تدوير" onclick="rot(-90)"><i class="fa-solid fa-rotate-left"></i></button>
            <button title="إعادة ضبط" onclick="resetImg()"><i class="fa-solid fa-compress"></i></button>
            <button title="ملء الشاشة" onclick="openLb()"><i class="fa-solid fa-expand"></i></button>
          </div>
          <img id="rxImg" src="" alt="صورة الروشتة" draggable="false" ondblclick="toggleQuickZoom()">
        </div>
        <div class="rx-nav">
          <button class="nav-btn" onclick="step(-1)"><i class="fa-solid fa-chevron-right"></i> السابقة</button>
          <div class="jump-wrap">
            <span>روشتة</span>
            <input id="jumpNum" type="number" min="1" value="1" onchange="jump(this.value)">
            <span id="totalLbl"></span>
          </div>
          <button class="nav-btn" onclick="step(1)">التالية <i class="fa-solid fa-chevron-left"></i></button>
        </div>
      </div>

      <div class="card">
        <div class="ans-head">
          <div class="ans-title">
            <i class="fa-solid fa-clipboard-check" style="color:var(--primary);"></i>
            <span id="rxCode">SC_0001</span>
            <span id="rxBadge" class="clbl clbl-dose"></span>
            <span id="rxCurBadge" class="clbl hidden"></span>
            <span id="rxEditedTag" class="clbl clbl-edited hidden"><i class="fa-solid fa-user-check"></i> مُعدّلة</span>
          </div>
          <div class="ans-actions">
            <button id="btnHide" class="soft-btn" onclick="toggleQuiz()"><i class="fa-regular fa-eye-slash"></i> إخفاء</button>
            <button id="btnStar" class="soft-btn" onclick="toggleStar()"><i class="fa-regular fa-star"></i></button>
            <button class="soft-btn" title="نسخ الحل" onclick="copyAns()"><i class="fa-regular fa-copy"></i></button>
          </div>
        </div>

        <div id="rxCurBar" class="cur-bar">
          <span class="cur-lbl"><i class="fa-solid fa-tags"></i> حالة الروشتة:</span>
          <button id="btnCurReady" class="cur-btn" onclick="toggleRxCuration('ready')"><i class="fa-solid fa-circle-check"></i> جاهزة للتدريب</button>
          <button id="btnCurUnclear" class="cur-btn" onclick="toggleRxCuration('unclear')"><i class="fa-solid fa-triangle-exclamation"></i> غير واضحة</button>
          <button id="btnCurArch" class="cur-btn" onclick="toggleRxCuration('archived')"><i class="fa-solid fa-box-archive"></i> أرشفة / استبعاد</button>
          <button id="btnCurNote" class="cur-btn" onclick="editRxCurationNote()" title="إضافة ملاحظة أو سبب الأرشفة"><i class="fa-regular fa-note-sticky"></i> ملاحظة</button>
          <span id="rxCurNoteTxt" class="cur-note-chip hidden"></span>
        </div>

        <div class="ans-body">
          <div id="quizBox" class="quiz-box hidden">
            <i class="fa-solid fa-brain"></i>
            <p>جرّب قراءة الروشتة أولاً ثم اضغط لإظهار الحل</p>
            <button class="pill active" onclick="reveal()"><i class="fa-regular fa-eye"></i> إظهار الحل</button>
          </div>
          <div id="medsBox"></div>

          <div id="editControlsBar" class="ans-bottom-bar">
            <button class="btn-add-drug" onclick="openDrugModal(-1)">
              <i class="fa-solid fa-plus"></i> إضافة صنف جديد للروشتة
            </button>
            <button id="btnRevertRx" class="btn-revert hidden" onclick="askRevertRx()">
              <i class="fa-solid fa-rotate-left"></i> استرجاع الأصل
            </button>
          </div>
        </div>
      </div>
    </div>

    <div id="gridBox" class="hidden">
      <div class="grid" id="rxGrid"></div>
      <div class="pager">
        <button class="nav-btn" onclick="gStep(-1)"><i class="fa-solid fa-chevron-right"></i> السابقة</button>
        <span id="gInfo" style="font-weight:800;font-size:13.5px;color:var(--muted);"></span>
        <button class="nav-btn" onclick="gStep(1)">التالية <i class="fa-solid fa-chevron-left"></i></button>
      </div>
    </div>
  </section>

  <!-- ==================== OTC / PHARMACY E-COMMERCE STOREFRONT (41,631) ==================== -->
  <section id="otcSec" class="hidden">
    <div class="search-strip">
      <div class="search-wrap" style="max-width:560px;">
        <i class="fa-solid fa-magnifying-glass"></i>
        <input id="otcQ" class="search-input" type="text" placeholder="ابحث في 41,631 منتج بالاسم العربي أو الإنجليزي أو المادة الفعالة أو الباركود..." oninput="debouncedOtc()">
      </div>
      <div class="pill-row">
        <button id="otcImgOnly" class="pill active" onclick="toggleOtcImgOnly()"><i class="fa-regular fa-image"></i> بالصور فقط</button>
        <button id="otcSortLow" class="pill" onclick="setOtcSort('low')"><i class="fa-solid fa-arrow-up-short-wide"></i> الأرخص</button>
        <button id="otcSortHigh" class="pill" onclick="setOtcSort('high')"><i class="fa-solid fa-arrow-down-wide-short"></i> الأغلى</button>
        <button id="otcPriceChg" class="pill" onclick="toggleOtcOldPrice()"><i class="fa-solid fa-tags"></i> تغير السعر</button>
      </div>
    </div>

    <div id="otcCatsBar" class="otc-cats-bar"></div>
    <div id="otcStat" style="font-size:13px;font-weight:700;color:var(--muted);margin-bottom:14px;display:flex;align-items:center;gap:8px;"></div>
    <div id="otcGrid" class="otc-grid"></div>

    <div class="pager">
      <button class="nav-btn" onclick="otcStep(-1)"><i class="fa-solid fa-chevron-right"></i> السابقة</button>
      <span id="otcInfo" style="font-weight:800;font-size:13.5px;color:var(--muted);"></span>
      <button class="nav-btn" onclick="otcStep(1)">التالية <i class="fa-solid fa-chevron-left"></i></button>
    </div>
  </section>

  <!-- ==================== EDA DATABASE TABLE (UNIFIED 82,795 WITH INSTANT 3-TAB FILTER) ==================== -->
  <section id="edaSec" class="hidden">
    <div class="eda-scope-bar">
      <button id="edaScopeAll" class="eda-scope-btn active" onclick="setEdaScope('all')">
        <i class="fa-solid fa-building-columns"></i> السجل الكامل لهيئة الدواء <span class="eda-scope-cnt">{eda_total:,}</span>
      </button>
      <button id="edaScopeActive" class="eda-scope-btn" onclick="setEdaScope('active')">
        <i class="fa-solid fa-bolt"></i> النشط بالسوق فقط <span class="eda-scope-cnt">18,655</span>
      </button>
      <button id="edaScopeArch" class="eda-scope-btn" onclick="setEdaScope('archive')">
        <i class="fa-solid fa-box-archive"></i> الأرشيف غير النشط فقط <span class="eda-scope-cnt">64,140</span>
      </button>
    </div>

    <div class="search-strip">
      <div class="search-wrap" style="max-width:560px;">
        <i class="fa-solid fa-magnifying-glass"></i>
        <input id="edaQ" class="search-input" type="text" placeholder="ابحث بالاسم التجاري (عربي أو إنجليزي) أو المادة الفعالة لإيجاد المثائل..." oninput="debouncedEda()">
      </div>
      <div class="pill-row">
        <button id="ecAll" class="pill active" onclick="setEdaCat(-1)"><i class="fa-solid fa-border-all"></i> الكل</button>
        <button id="ecHuman" class="pill" onclick="setEdaCat(0)"><i class="fa-solid fa-pills"></i> أدوية بشرية</button>
        <button id="ecMedOther" class="pill" onclick="setEdaCat(-2)"><i class="fa-solid fa-leaf"></i> بيولوجي وعشبي</button>
        <button id="ecCosm" class="pill" onclick="setEdaCat(5)"><i class="fa-solid fa-wand-magic-sparkles"></i> تجميل</button>
        <button id="ecVet" class="pill" onclick="setEdaCat(-3)"><i class="fa-solid fa-paw"></i> بيطري ومبيدات</button>
        <button id="ecPrice" class="pill" onclick="togglePriceSort()"><i class="fa-solid fa-arrow-up-short-wide"></i> الأرخص أولاً</button>
        <button id="ecMkt" class="pill" onclick="toggleMktOnly()"><i class="fa-solid fa-circle-check"></i> المتداول فقط</button>
      </div>
    </div>

    <div id="edaStat" style="font-size:13px;font-weight:700;color:var(--muted);margin-bottom:12px;display:flex;align-items:center;gap:8px;"></div>

    <div class="eda-table-card">
      <div class="eda-scroll">
        <table class="eda-tbl">
          <thead>
            <tr>
              <th><i class="fa-solid fa-capsules"></i> الاسم التجاري والعربي</th>
              <th><i class="fa-solid fa-atom"></i> المادة الفعالة</th>
              <th><i class="fa-solid fa-vial"></i> الشكل والتركيز</th>
              <th><i class="fa-solid fa-coins"></i> السعر</th>
              <th><i class="fa-solid fa-tags"></i> الحالة والتصنيف</th>
              <th><i class="fa-solid fa-building"></i> الشركة</th>
              <th><i class="fa-solid fa-shuffle"></i> المثائل</th>
            </tr>
          </thead>
          <tbody id="edaTbody"></tbody>
        </table>
      </div>
    </div>

    <div class="pager">
      <button class="nav-btn" onclick="eStep(-1)"><i class="fa-solid fa-chevron-right"></i> السابقة</button>
      <span id="eInfo" style="font-weight:800;font-size:13.5px;color:var(--muted);"></span>
      <button class="nav-btn" onclick="eStep(1)">التالية <i class="fa-solid fa-chevron-left"></i></button>
    </div>
  </section>

  <!-- ==================== PASSWORD-PROTECTED DOWNLOAD CENTER ==================== -->
  <section id="dlSec" class="hidden">
    <!-- Lock Screen -->
    <div id="dlLock" class="lock-screen">
      <div class="lock-icon"><i class="fa-solid fa-shield-halved"></i></div>
      <h2 style="margin:0 0 6px 0;font-size:20px;">مركز تحميل وتصدير الداتا المحمي</h2>
      <p style="margin:0;color:var(--muted);font-size:13.5px;">أدخل كلمة المرور للوصول إلى جميع نسخ البيانات المحدّثة بتعديلات الصيدلي وسجل المراجعة</p>
      <div class="pw-wrap">
        <input id="pwInput" type="password" placeholder="أدخل كلمة المرور..." onkeydown="if(event.key==='Enter') checkPassword()">
        <button class="pw-eye" type="button" onclick="togglePwVis()"><i id="pwEyeIco" class="fa-regular fa-eye"></i></button>
      </div>
      <button class="btn-unlock" onclick="checkPassword()"><i class="fa-solid fa-unlock-keyhole"></i> فتح مركز التحميل</button>
      <div id="pwErr" class="pw-err"></div>
    </div>

    <!-- Unlocked Portal -->
    <div id="dlPortal" class="hidden">
      <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:12px;margin-bottom:18px;">
        <div>
          <h2 style="margin:0;font-size:20px;display:flex;align-items:center;gap:10px;">
            <i class="fa-solid fa-cloud-arrow-down" style="color:var(--indigo);"></i>
            مركز تحميل البيانات والتعديلات المحدّثة
          </h2>
          <p style="margin:3px 0 0 0;font-size:13px;color:var(--muted);">جميع الملفات التالية تشمل أحدث التعديلات الصيدلانية مع الحفاظ الكامل على النسخة الأصلية (Raw Output)</p>
        </div>
        <button class="soft-btn" onclick="lockPortal()"><i class="fa-solid fa-lock"></i> قفل المركز</button>
      </div>

      <div class="dl-kpis" id="dlKpis"></div>

      <!-- CLEAN 3-TAB NAVIGATION INSIDE DOWNLOAD CENTER ONLY -->
      <div class="dl-subtabs">
        <button id="dltAll" class="dl-subtab active" onclick="switchDlSub('all')"><i class="fa-solid fa-boxes-packing"></i> الحزم الشاملة (بضغطة واحدة)</button>
        <button id="dltSrc" class="dl-subtab" onclick="switchDlSub('sources')"><i class="fa-solid fa-file-prescription"></i> حسب مصدر الروشتات</button>
        <button id="dltDb" class="dl-subtab" onclick="switchDlSub('dbs')"><i class="fa-solid fa-database"></i> قواعد الأدوية والنسخ الاحتياطي</button>
      </div>

      <!-- SUB-TAB 1: ALL-IN-ONE BUNDLES -->
      <div id="dlPaneAll">
        <div class="dl-hero">
          <div style="flex:1;min-width:260px;">
            <h3><i class="fa-solid fa-crown" style="color:#FDE047;"></i> الحزم الشاملة الكبرى — كل المشروع بضغطة واحدة</h3>
            <p>اختار الحزمة اللي تناسبك بالظبط مع <b>معرفة الحجم الفعلي بالـ MB قبل التحميل</b>: المشروع كله (صور الروشتات + صور العلب + كل قواعد البيانات)، أو كل الصور معًا، أو الروشتات فقط — شاملة أحدث تعديلات الصيادلة من Supabase!</p>
            <div class="dl-meta-row" id="heroMetaChips"></div>
          </div>
          <div class="dl-btns" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:8px;min-width:280px;max-width:520px;flex:1;">
            <button class="dl-btn" style="background:linear-gradient(135deg,#F59E0B,#E11D48);color:#fff;border:none;padding:11px 14px;justify-content:center;font-size:13px;" onclick="dlUltimateMasterZip('everything')">
              <i class="fa-solid fa-trophy"></i> المشروع الكامل (كل الصور + القواعد • ~181 MB)
            </button>
            <button class="dl-btn img-zip" style="padding:11px 14px;justify-content:center;font-size:13px;" onclick="dlUltimateMasterZip('all_images')">
              <i class="fa-solid fa-photo-film"></i> كل الصور فقط (5,328 صورة • ~151 MB)
            </button>
            <button class="dl-btn zip" style="padding:10px 14px;justify-content:center;font-size:13px;" onclick="dlZipBundle('combined', false)">
              <i class="fa-solid fa-file-zipper"></i> الروشتات كاملة: صور + Excel + DB (~118 MB)
            </button>
            <button class="dl-btn" style="background:rgba(255,255,255,0.14);color:#fff;border:1px solid rgba(255,255,255,0.28);padding:10px 14px;justify-content:center;font-size:12.8px;" onclick="dlZipBundle('combined', true)">
              <i class="fa-regular fa-images"></i> صور الروشتات فقط (2,828 صورة • ~114 MB)
            </button>
          </div>
        </div>

        <!-- GOOGLE DRIVE ORIGINAL QUALITY RAW TRAINING BUNDLES (INDIVIDUAL DIRECT LINKS) -->
        <div class="dl-card" style="margin-bottom:16px;border:1.5px solid rgba(245,158,11,0.45);background:linear-gradient(135deg,rgba(245,158,11,0.06),rgba(37,99,235,0.06));">
          <div>
            <h3><i class="fa-brands fa-google-drive" style="color:#16A34A;"></i> حزم الجودة الأصلية الخام للتدريب — تحميل مباشر من Google Drive</h3>
            <p>ملفات ZIP جاهزة ومحدّثة بأعلى دقة أصلية 100% (PNG/JPG خام لتدريب <b>Qwen-VL</b> وكل الـ <b>30,639</b> صورة علبة دواء) — اختار تحميل كل ملف على حدة مباشرة أو افتح المجلد كامل!</p>
            <div class="dl-meta-row">
              <span class="dl-chip"><i class="fa-solid fa-bolt"></i> تحميل مباشر سريع من Google Drive</span>
              <span class="dl-chip sz"><i class="fa-solid fa-hard-drive"></i> الإجمالي الكلي للـ 4 ملفات: 941.4 MB</span>
              <span class="dl-chip fmt">Original RAW • All 30,639 DrugBoxes • Parquet + CSV</span>
            </div>
          </div>
          <div class="dl-btns">
            <a class="dl-btn" style="background:linear-gradient(135deg,#EA580C,#D97706);color:#fff;border:none;text-decoration:none;" href="https://drive.google.com/uc?export=download&id=1okLMe-EQrU9NH3QenncMoyi7GnK5o9Ga" target="_blank" rel="noopener">
              <i class="fa-solid fa-graduation-cap"></i> روشتات Hugging Face الخام (1,988 • 412.9 MB)
            </a>
            <a class="dl-btn zip" style="text-decoration:none;" href="https://drive.google.com/uc?export=download&id=14LsSUyrhydEOTnvtcL9MONRDJl34JISd" target="_blank" rel="noopener">
              <i class="fa-solid fa-boxes-stacked"></i> كل صور علب الأدوية (30,639 علبة • 458.7 MB)
            </a>
            <a class="dl-btn primary" style="text-decoration:none;" href="https://drive.google.com/uc?export=download&id=1Q5nviS1y2akaMPtk3oE642CPBUL9HM53" target="_blank" rel="noopener">
              <i class="fa-solid fa-file-prescription"></i> صحة كوم + تليجرام الأصلية (840 • 42.9 MB)
            </a>
            <a class="dl-btn" style="text-decoration:none;" href="https://drive.google.com/uc?export=download&id=1zMi73fwI3pavBbNC_Ps58kQWj1JLp6y1" target="_blank" rel="noopener">
              <i class="fa-solid fa-database"></i> كل قواعد البيانات والتقارير (Parquet+CSV • 26.8 MB)
            </a>
            <a class="dl-btn" style="text-decoration:none;" href="https://drive.google.com/drive/folders/1CNsw_0-Xvs317ol_0l336wC8ewVYQtnY?usp=sharing" target="_blank" rel="noopener">
              <i class="fa-brands fa-google-drive"></i> فتح مجلد Drive الكامل
            </a>
          </div>
        </div>

        <!-- CURATION-BASED SMART EXPORT CARD (FINAL CLEAN / READY / UNCLEAR / ARCHIVED / PENDING / ALL) -->
        <div class="dl-card" style="margin-bottom:16px;border:1.5px solid rgba(16,185,129,0.40);background:linear-gradient(135deg,rgba(16,185,129,0.05),rgba(79,70,229,0.05));">
          <div>
            <h3><i class="fa-solid fa-filter-circle-dollar" style="color:#059669;"></i> تحميل الروشتات حسب حالة الفرز والمراجعة (متزامن مع Supabase)</h3>
            <p>اختار المجموعة اللي عايز تحمّلها بالظبط — سواء <b>النهائية النظيفة (بدون المؤرشفة)</b>، أو <b>الجاهزة للتدريب فقط</b>، أو <b>غير الواضحة للمراجعة</b>، أو <b>المؤرشفة</b>، أو <b>غير المفروزة بعد</b> — مع إظهار العدد والحجم قبل التحميل!</p>
            <div class="dl-seg" style="margin-top:8px;">
              <button id="dlCurClean" class="active" onclick="setDlCurMode('clean_final')">🏆 النهائية النظيفة (بدون المؤرشفة)</button>
              <button id="dlCurReady" onclick="setDlCurMode('curation_ready')">✅ الجاهزة للتدريب فقط</button>
              <button id="dlCurUnclear" onclick="setDlCurMode('curation_unclear')">⚠️ غير الواضحة فقط</button>
              <button id="dlCurArch" onclick="setDlCurMode('curation_archived')">📦 المؤرشفة فقط</button>
              <button id="dlCurPend" onclick="setDlCurMode('curation_pending')">⏳ قيد الفرز</button>
              <button id="dlCurAll" onclick="setDlCurMode('combined')">📚 الكل (شامل المؤرشفة)</button>
            </div>
            <div class="dl-meta-row" id="metaCurationDl"></div>
          </div>
          <div class="dl-btns">
            <button class="dl-btn zip" id="btnZipCurFull" onclick="dlZipBundle(dlCurMode, false)"><i class="fa-solid fa-box-open"></i> صور + Excel + DB (ZIP)</button>
            <button class="dl-btn img-zip" id="btnZipCurImg" onclick="dlZipBundle(dlCurMode, true)"><i class="fa-regular fa-images"></i> صور فقط (ZIP)</button>
            <button class="dl-btn qwen" onclick="dlDataset(dlCurMode,'qwen')"><i class="fa-solid fa-wand-magic-sparkles"></i> Qwen-VL</button>
            <button class="dl-btn primary" onclick="dlDataset(dlCurMode,'csv')"><i class="fa-solid fa-file-excel"></i> Excel CSV</button>
            <button class="dl-btn" onclick="dlDataset(dlCurMode,'jsonl')">JSONL</button>
            <button class="dl-btn" onclick="dlDataset(dlCurMode,'json')">JSON</button>
            <button class="dl-btn" onclick="dlDataset(dlCurMode,'sql')">SQLite .sql</button>
          </div>
        </div>

        <div class="dl-grid">
          <div class="dl-card">
            <div>
              <h3><i class="fa-solid fa-database" style="color:#7C3AED;"></i> كل قواعد البيانات والملفات النصية (بدون صور)</h3>
              <p>حمّل كل قواعد البيانات معًا في ملف ZIP واحد (روشتات + هيئة الدواء + OTC)، أو اختر صيغة واحدة للروشتات.</p>
              <div class="dl-meta-row" id="metaCombined"></div>
            </div>
            <div>
              <div class="dl-btns" style="margin-bottom:8px;">
                <button class="dl-btn zip" onclick="dlUltimateMasterZip('all_dbs')"><i class="fa-solid fa-boxes-stacked"></i> كل القواعد في ZIP (Rx + EDA + OTC • ~31 MB)</button>
              </div>
              <div class="dl-btns">
                <button class="dl-btn qwen" onclick="dlDataset('combined','qwen')"><i class="fa-solid fa-wand-magic-sparkles"></i> Qwen-VL (~2.1 MB)</button>
                <button class="dl-btn primary" onclick="dlDataset('combined','csv')"><i class="fa-solid fa-file-excel"></i> CSV (~1.8 MB)</button>
                <button class="dl-btn" onclick="dlDataset('combined','jsonl')">JSONL (~2.9 MB)</button>
                <button class="dl-btn" onclick="dlDataset('combined','json')">JSON (~3.0 MB)</button>
                <button class="dl-btn" onclick="dlDataset('combined','sql')">SQL (~3.4 MB)</button>
              </div>
            </div>
          </div>

          <div class="dl-card">
            <div>
              <h3><i class="fa-solid fa-images" style="color:#0D9488;"></i> حزمة صور علب الأدوية (30,639 صورة مستضافة بالكامل!)</h3>
              <p>تم رفع <b>كل الـ 30,639 صورة علبة دواء (451.2 MB)</b> — حمّل كل الـ 30,639 علبة مباشرة من Google Drive، أو علب الروشتات (~2,500) فورًا!</p>
              <div class="dl-meta-row" id="metaDrugBoxes"></div>
            </div>
            <div class="dl-btns">
              <a class="dl-btn" style="background:linear-gradient(135deg,#16A34A,#0D9488);color:#fff;border:none;text-decoration:none;" href="https://drive.google.com/uc?export=download&id=14LsSUyrhydEOTnvtcL9MONRDJl34JISd" target="_blank" rel="noopener"><i class="fa-brands fa-google-drive"></i> كل الـ 30,639 علبة ZIP (458.7 MB)</a>
              <button class="dl-btn zip" onclick="dlDrugBoxesZip(false)"><i class="fa-solid fa-file-zipper"></i> علب الروشتات فقط ZIP (~37 MB)</button>
              <button class="dl-btn img-zip" onclick="dlDrugBoxesZip(true)"><i class="fa-solid fa-box-open"></i> علب الروشتات + كتالوج OTC (~49 MB)</button>
              <button class="dl-btn" onclick="dlDrugBoxLinksCsv()"><i class="fa-solid fa-file-excel"></i> جدول روابط 30,791 صورة CSV (~3.8 MB)</button>
            </div>
          </div>

          <div class="dl-card">
            <div>
              <h3><i class="fa-solid fa-user-check" style="color:#2563EB;"></i> الروشتات المُعدّلة صيدلانيًا فقط</h3>
              <p>يصدّر فقط الروشتات اللي عدّلتها أو أضفت/حذفت فيها أصناف (صور فقط، أو صور + داتا، أو جداول فقط).</p>
              <div class="dl-meta-row" id="metaEdited"></div>
            </div>
            <div class="dl-btns">
              <button class="dl-btn zip" id="btnZipEdFull" onclick="dlZipBundle('edited_only', false)"><i class="fa-solid fa-file-zipper"></i> صور + داتا ZIP</button>
              <button class="dl-btn img-zip" id="btnZipEdImg" onclick="dlZipBundle('edited_only', true)"><i class="fa-regular fa-images"></i> صور فقط ZIP</button>
              <button class="dl-btn primary" onclick="dlDataset('edited_only','csv')"><i class="fa-solid fa-file-excel"></i> CSV</button>
              <button class="dl-btn" onclick="dlDataset('edited_only','jsonl')">JSONL</button>
              <button class="dl-btn" onclick="dlDataset('edited_only','sql')">SQL</button>
            </div>
          </div>
        </div>
      </div>

      <!-- SUB-TAB 2: BY PRESCRIPTION SOURCE -->
      <div id="dlPaneSources" class="hidden">
        <div class="dl-grid">
          <div class="dl-card">
            <div>
              <h3><i class="fa-solid fa-file-prescription" style="color:#0D9488;"></i> روشتات صحة كوم ({sc_cnt} روشتة)</h3>
              <p>كل الـ {sc_cnt} روشتة المحلولة صيدلانيًا بالتعديلات الجديدة + حفظ <code>original_raw</code>.</p>
              <div class="dl-meta-row" id="metaSehacom"></div>
            </div>
            <div>
              <div class="dl-group-lbl"><i class="fa-solid fa-file-zipper"></i> تحميل بالصور (ZIP):</div>
              <div class="dl-btns" style="margin-bottom:8px;">
                <button class="dl-btn zip" onclick="dlZipBundle('sehacom', false)"><i class="fa-solid fa-box-open"></i> كامل (صور + Excel + DB • ~17.4 MB)</button>
                <button class="dl-btn img-zip" onclick="dlZipBundle('sehacom', true)"><i class="fa-regular fa-images"></i> صور فقط ZIP (~16.8 MB)</button>
              </div>
              <div class="dl-group-lbl"><i class="fa-solid fa-table"></i> ملفات البيانات فقط:</div>
              <div class="dl-btns">
                <button class="dl-btn primary" onclick="dlDataset('sehacom','csv')"><i class="fa-solid fa-file-excel"></i> Excel CSV</button>
                <button class="dl-btn" onclick="dlDataset('sehacom','jsonl')">JSONL</button>
                <button class="dl-btn" onclick="dlDataset('sehacom','json')">JSON</button>
                <button class="dl-btn" onclick="dlDataset('sehacom','sql')">SQLite .sql</button>
              </div>
            </div>
          </div>

          <div class="dl-card">
            <div>
              <h3><i class="fa-brands fa-telegram" style="color:#2563EB;"></i> روشتات تليجرام ({yp_cnt} روشتة)</h3>
              <p>فلتر حسب الحالة وحمّل الصور والبيانات بالتعديلات والجرعات والتخصصات.</p>
              <div class="dl-seg">
                <button id="ypStAll" class="active" onclick="setDlYpMode('all')">الكل ({yp_cnt})</button>
                <button id="ypStDone" onclick="setDlYpMode('Done')">دقيقة فقط</button>
                <button id="ypStRev" onclick="setDlYpMode('Review')">للمراجعة</button>
              </div>
              <div class="dl-meta-row" id="metaYopharma"></div>
            </div>
            <div>
              <div class="dl-group-lbl"><i class="fa-solid fa-file-zipper"></i> تحميل بالصور (ZIP):</div>
              <div class="dl-btns" style="margin-bottom:8px;">
                <button class="dl-btn zip" id="btnZipYp" onclick="dlZipBundle(getYpScope(), false)"><i class="fa-solid fa-box-open"></i> كامل (صور + Excel + DB)</button>
                <button class="dl-btn img-zip" id="btnZipYpImg" onclick="dlZipBundle(getYpScope(), true)"><i class="fa-regular fa-images"></i> صور فقط ZIP</button>
              </div>
              <div class="dl-group-lbl"><i class="fa-solid fa-table"></i> ملفات البيانات فقط:</div>
              <div class="dl-btns">
                <button class="dl-btn primary" onclick="dlDataset(getYpScope(),'csv')"><i class="fa-solid fa-file-excel"></i> Excel CSV</button>
                <button class="dl-btn" onclick="dlDataset(getYpScope(),'jsonl')">JSONL</button>
                <button class="dl-btn" onclick="dlDataset(getYpScope(),'json')">JSON</button>
                <button class="dl-btn" onclick="dlDataset(getYpScope(),'sql')">SQLite .sql</button>
              </div>
            </div>
          </div>

          <div class="dl-card">
            <div>
              <h3><i class="fa-solid fa-face-smile-beam" style="color:#D97706;"></i> روشتات Hugging Face ({hf_cnt:,} روشتة)</h3>
              <p>كل الـ {hf_cnt:,} روشتة مصرية فريدة بالتشخيص والجرعات وتقييم الوضوح + مطابقة EDA V2.</p>
              <div class="dl-meta-row" id="metaHf"></div>
            </div>
            <div>
              <div class="dl-group-lbl"><i class="fa-solid fa-file-zipper"></i> تحميل بالصور (ZIP):</div>
              <div class="dl-btns" style="margin-bottom:8px;">
                <a class="dl-btn" style="background:linear-gradient(135deg,#EA580C,#D97706);color:#fff;border:none;text-decoration:none;" href="https://drive.google.com/uc?export=download&id=1okLMe-EQrU9NH3QenncMoyi7GnK5o9Ga" target="_blank" rel="noopener"><i class="fa-brands fa-google-drive"></i> الجودة الأصلية الخام للتدريب (412.9 MB)</a>
                <button class="dl-btn zip" onclick="dlZipBundle('huggingface', false)"><i class="fa-solid fa-box-open"></i> كامل (صور WebP + Excel + DB • ~73.7 MB)</button>
                <button class="dl-btn img-zip" onclick="dlZipBundle('huggingface', true)"><i class="fa-regular fa-images"></i> صور WebP فقط ZIP (~71.3 MB)</button>
              </div>
              <div class="dl-group-lbl"><i class="fa-solid fa-table"></i> ملفات البيانات فقط:</div>
              <div class="dl-btns">
                <button class="dl-btn primary" onclick="dlDataset('huggingface','csv')"><i class="fa-solid fa-file-excel"></i> Excel CSV</button>
                <button class="dl-btn" onclick="dlDataset('huggingface','jsonl')">JSONL</button>
                <button class="dl-btn" onclick="dlDataset('huggingface','json')">JSON</button>
                <button class="dl-btn" onclick="dlDataset('huggingface','sql')">SQLite .sql</button>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- SUB-TAB 3: DRUG DATABASES & AUDIT BACKUP -->
      <div id="dlPaneDbs" class="hidden">
        <div class="dl-grid">
          <div class="dl-card">
            <div>
              <h3><i class="fa-solid fa-database" style="color:#0F766E;"></i> قاعدة هيئة الدواء المصرية ({eda_total:,})</h3>
              <p>مثرية بأسعار السوق المحدّثة وروابط الصور — اختار القاعدة الكاملة أو النشط بالسوق أو البشري المتداول فقط.</p>
              <div class="dl-seg">
                <button id="edaDlAll" class="active" onclick="setDlEdaMode('all')">الكل ({eda_total:,})</button>
                <button id="edaDlActive" onclick="setDlEdaMode('active')">النشط (18,655)</button>
                <button id="edaDlHuman" onclick="setDlEdaMode('human_mkt')">البشري المتداول (8,649)</button>
              </div>
              <div class="dl-meta-row" id="metaEda"></div>
            </div>
            <div class="dl-btns">
              <button class="dl-btn primary" id="btnEdaCsv" onclick="dlEda('csv')"><i class="fa-solid fa-file-excel"></i> Excel CSV</button>
              <button class="dl-btn" id="btnEdaJson" onclick="dlEda('json')"><i class="fa-solid fa-code"></i> JSON</button>
              <button class="dl-btn" id="btnEdaSql" onclick="dlEda('sql')"><i class="fa-solid fa-database"></i> SQLite (.sql)</button>
            </div>
          </div>

          <div class="dl-card">
            <div>
              <h3><i class="fa-solid fa-store" style="color:#E11D48;"></i> كتالوج الأدوية والـ OTC ({otc_cnt:,} منتج نظيف)</h3>
              <p>منقّى من الصفوف الوهمية والأسعار الصفرية — يضم الأسعار المحدّثة والباركود والفارماكولوجي وروابط الـ 30,737 صورة علبة.</p>
              <div class="dl-meta-row" id="metaOtc"></div>
            </div>
            <div class="dl-btns">
              <button class="dl-btn primary" onclick="dlOtc('csv')"><i class="fa-solid fa-file-excel"></i> Excel CSV (~11 MB)</button>
              <button class="dl-btn" onclick="dlOtc('json')"><i class="fa-solid fa-code"></i> JSON (~20 MB)</button>
              <button class="dl-btn" onclick="dlOtc('sql')"><i class="fa-solid fa-database"></i> SQLite .sql (~14 MB)</button>
            </div>
          </div>

          <div class="dl-card">
            <div>
              <h3><i class="fa-solid fa-clock-rotate-left" style="color:#D97706;"></i> سجل التعديلات والمزامنة السحابية</h3>
              <p>صدّر نسخة احتياطية من تعديلات الصيادلة، استورد ملفًا من جهاز آخر، أو اسحب آخر تحديثات Supabase.</p>
              <div class="dl-meta-row" id="metaAudit"></div>
            </div>
            <div class="dl-btns">
              <button class="dl-btn primary" onclick="exportAuditBackup()"><i class="fa-solid fa-file-export"></i> تصدير JSON</button>
              <label class="dl-btn" style="cursor:pointer;"><i class="fa-solid fa-file-import"></i> استيراد JSON
                <input type="file" accept=".json" style="display:none;" onchange="importAuditBackup(event)">
              </label>
              <button class="dl-btn" onclick="initServerSync().then(() => {{ renderDownloadCenter(); toast('تم تحديث التعديلات من السحابة'); }})"><i class="fa-solid fa-rotate"></i> مزامنة الآن</button>
            </div>
          </div>
        </div>

        <div class="card" style="padding:18px 20px;">
          <h3 style="margin:0 0 12px 0;font-size:15.5px;display:flex;align-items:center;gap:8px;">
            <i class="fa-solid fa-list-check" style="color:var(--primary);"></i>
            آخر التعديلات المسجلة في سجل المراجعة (Audit Log)
          </h3>
          <div id="auditLogWrap" style="max-height:280px;overflow-y:auto;"></div>
        </div>
      </div>
    </div>
  </section>
</main>

<!-- ==================== EDIT / ADD DRUG MODAL ==================== -->
<div id="editModal" class="modal-bg" onclick="if(event.target===this) closeEditModal()">
  <div class="modal-box">
    <div class="modal-head">
      <h3 id="editModalTitle"><i class="fa-solid fa-pen-to-square"></i> تعديل صنف</h3>
      <button class="modal-close" onclick="closeEditModal()"><i class="fa-solid fa-xmark"></i></button>
    </div>
    <div class="modal-body">
      <div class="fg">
        <label>اسم الدواء (ابدأ الكتابة لظهور اقتراحات هيئة الدواء التلقائية)</label>
        <input id="edName" type="text" dir="ltr" placeholder="e.g. Augmentin 1g tab" oninput="onEdNameInput()" autocomplete="off">
        <div id="edAcDrop" class="ac-drop hidden"></div>
      </div>
      <div class="fg-row">
        <div class="fg">
          <label>التركيز (Strength)</label>
          <input id="edStr" type="text" dir="ltr" placeholder="e.g. 500mg / 1g">
        </div>
        <div class="fg">
          <label>الشكل الدوائي (Dosage Form)</label>
          <input id="edFrm" type="text" dir="ltr" placeholder="e.g. Tablet / Syrup / Cap">
        </div>
      </div>
      <div class="fg">
        <label>الجرعة بالعربي (اختياري)</label>
        <input id="edDose" type="text" placeholder="مثال: قرص كل 12 ساعة بعد الأكل">
      </div>
      <div class="fg">
        <label>المادة الفعالة (Active Ingredient)</label>
        <input id="edAct" type="text" dir="ltr" placeholder="e.g. Amoxicillin + Clavulanic acid">
      </div>
    </div>
    <div class="modal-foot">
      <button class="soft-btn" onclick="closeEditModal()">إلغاء</button>
      <button class="pill active" onclick="requestSaveDrugConfirm()"><i class="fa-solid fa-check"></i> مراجعة وحفظ التعديل</button>
    </div>
  </div>
</div>

<!-- ==================== EXPLICIT CONFIRMATION MODAL ==================== -->
<div id="confirmModal" class="modal-bg" onclick="if(event.target===this) closeConfirmModal()">
  <div class="modal-box" style="max-width:460px;">
    <div class="modal-head" id="confirmHead">
      <h3><i class="fa-solid fa-circle-question"></i> تأكيد حفظ التعديلات</h3>
      <button class="modal-close" onclick="closeConfirmModal()"><i class="fa-solid fa-xmark"></i></button>
    </div>
    <div class="modal-body">
      <div id="confirmMsg" style="font-size:14.5px;font-weight:700;"></div>
      <div id="confirmDiff" class="confirm-diff"></div>
    </div>
    <div class="modal-foot">
      <button class="soft-btn" onclick="closeConfirmModal()">تراجع</button>
      <button id="confirmOkBtn" class="pill active" onclick="executeConfirmedAction()"><i class="fa-solid fa-check-double"></i> نعم، متأكد</button>
    </div>
  </div>
</div>

<!-- ==================== OTC PRODUCT DETAILS MODAL ==================== -->
<div id="otcModal" class="modal-bg" onclick="if(event.target===this) closeOtcModal()">
  <div class="modal-box" style="max-width:580px;">
    <div class="modal-head">
      <h3 id="otcModalTitle"><i class="fa-solid fa-capsules"></i> تفاصيل المستحضر</h3>
      <button class="modal-close" onclick="closeOtcModal()"><i class="fa-solid fa-xmark"></i></button>
    </div>
    <div class="modal-body" id="otcModalBody"></div>
    <div class="modal-foot" id="otcModalFoot"></div>
  </div>
</div>

<!-- ==================== ZIP PACKAGING PROGRESS MODAL ==================== -->
<div id="zipModal" class="modal-bg">
  <div class="modal-box" style="max-width:460px;">
    <div class="modal-head">
      <h3><i class="fa-solid fa-file-zipper"></i> جاري تجهيز وضغط الحزمة (ZIP)</h3>
    </div>
    <div class="modal-body">
      <div id="zipStatus" style="font-size:14px;font-weight:800;">جاري تجميع الصور وملفات قاعدة البيانات...</div>
      <div class="zip-bar-track"><div id="zipBar" class="zip-bar-fill"></div></div>
      <div id="zipSub" style="font-size:12.5px;color:var(--muted);font-weight:700;direction:ltr;text-align:center;">0%</div>
    </div>
    <div class="modal-foot">
      <button class="soft-btn" onclick="cancelZipPack()"><i class="fa-solid fa-xmark"></i> إلغاء</button>
    </div>
  </div>
</div>

<div id="lb" onclick="closeLb()"><img id="lbImg" src=""></div>
<div id="toast" class="toast"></div>

<script src="data/sehacom_data.js?v=20270102_3"></script>
<script src="data/yopharma_api_data.js?v=20270102_3"></script>
<script src="data/hf_data.js?v=20270102_3"></script>
<script src="data/eda_master_data.js?v=20270102_3"></script>
<script defer src="data/otc_store_data.js?v=20270102_3"></script>
<script src="data/supabase_config.js?v=20270102_3"></script>
<script>
/* Compact Pure-JS SHA-256 (works 100% offline on file:/// as well as http://!) */
function sha256Hex(str) {{
  const utf8 = unescape(encodeURIComponent(str));
  const bytes = [];
  for (let i = 0; i < utf8.length; i++) bytes.push(utf8.charCodeAt(i));
  const bitLen = bytes.length * 8;
  bytes.push(0x80);
  while ((bytes.length % 64) !== 56) bytes.push(0);
  for (let i = 7; i >= 0; i--) bytes.push(Math.floor(bitLen / Math.pow(2, i * 8)) & 0xff);

  const K = [
    0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,
    0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,
    0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,
    0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,
    0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,
    0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,
    0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,
    0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2
  ];
  let H = [0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19];
  const R = (x, n) => (x >>> n) | (x << (32 - n));

  for (let off = 0; off < bytes.length; off += 64) {{
    const W = new Array(64);
    for (let i = 0; i < 16; i++) {{
      W[i] = (bytes[off + i*4] << 24) | (bytes[off + i*4 + 1] << 16) | (bytes[off + i*4 + 2] << 8) | bytes[off + i*4 + 3];
    }}
    for (let i = 16; i < 64; i++) {{
      const s0 = R(W[i-15], 7) ^ R(W[i-15], 18) ^ (W[i-15] >>> 3);
      const s1 = R(W[i-2], 17) ^ R(W[i-2], 19) ^ (W[i-2] >>> 10);
      W[i] = (W[i-16] + s0 + W[i-7] + s1) | 0;
    }}
    let [a,b,c,d,e,f,g,h] = H;
    for (let i = 0; i < 64; i++) {{
      const S1 = R(e, 6) ^ R(e, 11) ^ R(e, 25);
      const ch = (e & f) ^ ((~e) & g);
      const t1 = (h + S1 + ch + K[i] + W[i]) | 0;
      const S0 = R(a, 2) ^ R(a, 13) ^ R(a, 22);
      const maj = (a & b) ^ (a & c) ^ (b & c);
      const t2 = (S0 + maj) | 0;
      h = g; g = f; f = e; e = (d + t1) | 0;
      d = c; c = b; b = a; a = (t1 + t2) | 0;
    }}
    H = [H[0]+a, H[1]+b, H[2]+c, H[3]+d, H[4]+e, H[5]+f, H[6]+g, H[7]+h].map(x => x >>> 0);
  }}
  return H.map(x => x.toString(16).padStart(8, '0')).join('');
}}

const ADMIN_HASH = "{ADMIN_SHA256}";
const LS_FAV = 'medlink_atlas_favs_v1';
const LS_DARK = 'medlink_atlas_dark_v2';
const LS_EDITS = 'medlink_atlas_edits_v2';
const LS_AUDIT = 'medlink_atlas_audit_v2';
const LS_CURATION = 'medlink_atlas_curation_v1';

let tab = 'sehacom';
let rxMode = 'focus';
let subFilter = 'all';
let curFilter = 'all'; // 'all' | 'active_only' | 'ready' | 'unclear' | 'archived'
let favOnly = false;
let editedOnly = false;
let quiz = false, revealed = false;
let portalUnlocked = false;
let serverSyncLive = false;
let supabaseLive = false;
let syncModeLabel = 'محفوظ في ذاكرة المتصفح';

let favs = new Set(JSON.parse(localStorage.getItem(LS_FAV) || '[]'));
let editsStore = JSON.parse(localStorage.getItem(LS_EDITS) || '{{"sehacom":{{}},"yopharma":{{}},"huggingface":{{}}}}');
if (!editsStore.sehacom) editsStore.sehacom = {{}};
if (!editsStore.yopharma) editsStore.yopharma = {{}};
if (!editsStore.huggingface) editsStore.huggingface = {{}};
let curationStore = JSON.parse(localStorage.getItem(LS_CURATION) || '{{"sehacom":{{}},"yopharma":{{}},"huggingface":{{}}}}');
if (!curationStore.sehacom) curationStore.sehacom = {{}};
if (!curationStore.yopharma) curationStore.yopharma = {{}};
if (!curationStore.huggingface) curationStore.huggingface = {{}};
let auditLog = JSON.parse(localStorage.getItem(LS_AUDIT) || '[]');

let rxList = [], rxIdx = 0, gPage = 0;
const G_PER = 18;
let sc = 1, dg = 0, panX = 0, panY = 0, panMode = false;

let edaCat = -1, edaMkt = false, edaPriceAsc = false, edaScope = 'all';
let edaList = [], ePage = 0, eTimer = null;
const E_PER = 35;

let otcCat = -1, otcImgOnly = true, otcOldOnly = false, otcSort = 'default';
let otcList = [], otcPage = 0, otcTimer = null, otcCatsBuilt = false;
const OTC_PER = 24;

let editingMedIndex = -1; // -1 = adding new
let pendingConfirmFn = null;

const $ = id => document.getElementById(id);
const esc = s => String(s || '').replace(/[&<>"']/g, c => ({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}}[c]));

function toast(msg) {{
  const t = $('toast');
  t.innerHTML = `<i class="fa-solid fa-circle-check" style="color:#5EEAD4;"></i> <span>${{esc(msg)}}</span>`;
  t.classList.add('show');
  clearTimeout(t._t);
  t._t = setTimeout(() => t.classList.remove('show'), 2100);
}}

function persistLocal() {{
  localStorage.setItem(LS_EDITS, JSON.stringify(editsStore));
  localStorage.setItem(LS_CURATION, JSON.stringify(curationStore));
  localStorage.setItem(LS_AUDIT, JSON.stringify(auditLog.slice(0, 500)));
  updateEditCounters();
}}

function getRxCuration(srcName, rxId) {{
  return (curationStore[srcName] && curationStore[srcName][rxId]) || {{ status: 'pending', note: '' }};
}}

function updateCurationPillCounts() {{
  const map = curationStore[tab] || {{}};
  let r = 0, u = 0, a = 0;
  Object.values(map).forEach(v => {{
    if (v.status === 'ready') r++;
    else if (v.status === 'unclear') u++;
    else if (v.status === 'archived') a++;
  }});
  if ($('cntCurReady')) $('cntCurReady').textContent = r;
  if ($('cntCurUnclear')) $('cntCurUnclear').textContent = u;
  if ($('cntCurArch')) $('cntCurArch').textContent = a;
}}

function updateEditCounters() {{
  const c1 = Object.keys(editsStore.sehacom || {{}}).length;
  const c2 = Object.keys(editsStore.yopharma || {{}}).length;
  const c3 = Object.keys(editsStore.huggingface || {{}}).length;
  const k1 = Object.keys(curationStore.sehacom || {{}}).length;
  const k2 = Object.keys(curationStore.yopharma || {{}}).length;
  const k3 = Object.keys(curationStore.huggingface || {{}}).length;
  $('editBadgeCnt').textContent = (c1 + c2 + c3 + k1 + k2 + k3);
  updateCurationPillCounts();
  if (portalUnlocked) renderDownloadCenter();
}}

/* Cloud (Supabase) + Local (SQLite server.py) Auto-Sync */
function getSbConfig() {{
  const c = window.MEDLINK_SUPABASE || {{}};
  const url = String(c.url || '').trim().replace(/\/+$/, '');
  const key = String(c.anonKey || '').trim();
  return (url && key) ? {{ url, key }} : null;
}}

function sbHeaders(key, extra) {{
  return Object.assign({{
    'apikey': key,
    'Authorization': 'Bearer ' + key,
    'Content-Type': 'application/json'
  }}, extra || {{}});
}}

async function initServerSync() {{
  const ind = $('syncIndicator');

  // 1) Try Supabase Cloud Postgres first if configured in data/supabase_config.js
  const sb = getSbConfig();
  if (sb) {{
    try {{
      const [rEdits, rCur, rLogs] = await Promise.all([
        fetch(`${{sb.url}}/rest/v1/rx_edits?select=source,rx_id,meds_json,updated_at`, {{ headers: sbHeaders(sb.key) }}),
        fetch(`${{sb.url}}/rest/v1/rx_curation?select=source,rx_id,status,note,updated_at`, {{ headers: sbHeaders(sb.key) }}),
        fetch(`${{sb.url}}/rest/v1/edit_audit_log?select=timestamp,source,rx_id,action,summary&order=id.desc&limit=200`, {{ headers: sbHeaders(sb.key) }})
      ]);
      if (rEdits.ok) {{
        const rows = await rEdits.json();
        supabaseLive = true;
        syncModeLabel = 'متزامن لحظيًا مع Supabase';
        ind.classList.add('live');
        ind.style.cursor = 'pointer';
        ind.title = 'اضغط لتحديث التعديلات وحالات الفرز من Supabase الآن';
        ind.onclick = () => initServerSync().then(() => toast('تم تحديث التعديلات وحالات الفرز من Supabase'));
        ind.innerHTML = '<i class="fa-solid fa-cloud"></i> Supabase متصل';
        const fresh = {{ sehacom: {{}}, yopharma: {{}}, huggingface: {{}} }};
        (rows || []).forEach(r => {{
          if (fresh[r.source]) {{
            fresh[r.source][r.rx_id] = {{ meds: r.meds_json, updated_at: r.updated_at || '' }};
          }}
        }});
        editsStore = fresh;
        if (rCur && rCur.ok) {{
          const crows = await rCur.json();
          const freshCur = {{ sehacom: {{}}, yopharma: {{}}, huggingface: {{}} }};
          (crows || []).forEach(r => {{
            if (freshCur[r.source]) {{
              freshCur[r.source][r.rx_id] = {{ status: r.status, note: r.note || '', updated_at: r.updated_at || '' }};
            }}
          }});
          curationStore = freshCur;
        }}
        if (rLogs.ok) {{
          const logs = await rLogs.json();
          if (Array.isArray(logs)) auditLog = logs;
        }}
        persistLocal();
        filterRx();
        return;
      }}
    }} catch (e) {{
      console.warn('Supabase sync unavailable, falling back:', e);
    }}
  }}

  // 2) Fallback: Local Python SQLite server (`python server.py`)
  if (!location.protocol.startsWith('http')) return;
  try {{
    const r = await fetch('/api/edits');
    if (!r.ok) return;
    const data = await r.json();
    serverSyncLive = true;
    syncModeLabel = 'متزامن لحظيًا مع SQLite';
    ind.classList.add('live');
    ind.innerHTML = '<i class="fa-solid fa-database"></i> متصل بـ SQLite';
    ['sehacom', 'yopharma', 'huggingface'].forEach(src => {{
      Object.assign(editsStore[src], (data.edits && data.edits[src]) || {{}});
    }});
    if (Array.isArray(data.audit_log) && data.audit_log.length) {{
      auditLog = data.audit_log;
    }}
    persistLocal();
    filterRx();
  }} catch (e) {{}}
}}

async function pushEditToServer(source, rxId, action, summary, meds, originalRaw) {{
  const now = new Date().toISOString();

  // 1) Push to Supabase Cloud Postgres
  const sb = getSbConfig();
  if (sb && supabaseLive) {{
    try {{
      if (action === 'reset') {{
        await fetch(
          `${{sb.url}}/rest/v1/rx_edits?source=eq.${{encodeURIComponent(source)}}&rx_id=eq.${{encodeURIComponent(rxId)}}`,
          {{ method: 'DELETE', headers: sbHeaders(sb.key) }}
        );
      }} else {{
        await fetch(
          `${{sb.url}}/rest/v1/rx_edits?on_conflict=source,rx_id`,
          {{
            method: 'POST',
            headers: sbHeaders(sb.key, {{ 'Prefer': 'resolution=merge-duplicates,return=minimal' }}),
            body: JSON.stringify({{
              source, rx_id: rxId, meds_json: meds, original_raw: originalRaw || '', updated_at: now
            }})
          }}
        );
      }}
      await fetch(`${{sb.url}}/rest/v1/edit_audit_log`, {{
        method: 'POST',
        headers: sbHeaders(sb.key, {{ 'Prefer': 'return=minimal' }}),
        body: JSON.stringify({{
          timestamp: now, source, rx_id: rxId, action, summary, details_json: meds
        }})
      }});
      return;
    }} catch (e) {{
      toast('تعذر المزامنة مع Supabase — تم الحفظ محليًا مؤقتًا');
    }}
  }}

  // 2) Fallback: Push to local Python SQLite server
  if (!serverSyncLive) return;
  try {{
    await fetch('/api/save_edit', {{
      method: 'POST',
      headers: {{ 'Content-Type': 'application/json' }},
      body: JSON.stringify({{ source, rx_id: rxId, action, summary, meds, original_raw: originalRaw }})
    }});
  }} catch (e) {{}}
}}

/* Effective medications for an item (returns pharmacist-edited copy if exists, else original untouched!) */
function getEffectiveMeds(source, item) {{
  const ov = editsStore[source] && editsStore[source][item.id];
  return ov && Array.isArray(ov.meds) ? ov.meds : item.m;
}}
function isItemEdited(source, itemId) {{
  return Boolean(editsStore[source] && editsStore[source][itemId]);
}}

/* Live EDA Lookup inside Browser (checks all 82,795 official Egyptian drugs instantaneously!) */
function lookupInEdaLive(nameStr) {{
  const clean = String(nameStr || '').toLowerCase()
    .replace(/\\b\\d+(?:[.,/]\\d+)?\\s*(?:mg|gm|g|ml|mcg|ug|iu|%)?\\b/gi, ' ')
    .replace(/\\b(tabs?|tablets?|caps?|capsules?|syr|syp|syrup|susp|eff|sachet|amp|vial|cream|oint|gel|drops?|spray|supp|sr|xr|mr|cr)\\b/gi, ' ')
    .replace(/[^a-z0-9\\u0600-\\u06FF]+/g, ' ').trim();
  const compact = clean.replace(/\\s+/g, '');
  if (compact.length < 3) return {{ st: 'unmatched', tn: '', ac: '', pr: null }};

  const rows = window.EDA_ROWS || [];
  let best = null;
  for (let i = 0; i < rows.length; i++) {{
    const r = rows[i]; // [trade, ar, active, form, str, price, cat_idx, mkt, comp]
    const tnClean = r[0].toLowerCase()
      .replace(/\\b\\d+(?:[.,/]\\d+)?\\s*(?:mg|gm|g|ml|mcg|ug|iu|%)?\\b/gi, ' ')
      .replace(/\\b(tabs?|tablets?|caps?|capsules?|syr|syp|syrup|susp|eff|sachet|amp|vial|cream|oint|gel|drops?|spray|supp|sr|xr|mr|cr)\\b/gi, ' ')
      .replace(/[^a-z0-9\\u0600-\\u06FF]+/g, ' ').trim();
    const tnComp = tnClean.replace(/\\s+/g, '');
    if (tnComp === compact) {{
      return {{ st: r[6] === 5 ? 'cosmetic_brand' : 'exact_brand', tn: r[0], ac: r[2], pr: r[5], im: r[9] || '', ct: r[10] || '' }};
    }}
    if (!best && compact.length >= 5 && tnComp.startsWith(compact) && r[6] <= 4) {{
      best = {{ st: 'exact_brand', tn: r[0], ac: r[2], pr: r[5], im: r[9] || '', ct: r[10] || '' }};
    }}
  }}
  return best || {{ st: 'unmatched', tn: '', ac: '', pr: null }};
}}

function toggleTheme() {{
  const isD = document.body.classList.toggle('dark');
  $('btnTheme').innerHTML = isD ? '<i class="fa-solid fa-sun"></i>' : '<i class="fa-solid fa-moon"></i>';
  localStorage.setItem(LS_DARK, isD ? '1' : '0');
}}

function switchTab(next) {{
  tab = next;
  $('tSC').classList.toggle('active', next === 'sehacom');
  $('tYP').classList.toggle('active', next === 'yopharma');
  $('tHF').classList.toggle('active', next === 'huggingface');
  $('tOTC').classList.toggle('active', next === 'otc');
  $('tEDA').classList.toggle('active', next === 'eda');
  $('tDL').classList.toggle('active', next === 'downloads');

  const isRx = (next === 'sehacom' || next === 'yopharma' || next === 'huggingface');
  $('rxSec').classList.toggle('hidden', !isRx);
  $('otcSec').classList.toggle('hidden', next !== 'otc');
  $('edaSec').classList.toggle('hidden', next !== 'eda');
  $('dlSec').classList.toggle('hidden', next !== 'downloads');

  const sec = next === 'eda' ? $('edaSec') : (next === 'downloads' ? $('dlSec') : (next === 'otc' ? $('otcSec') : $('rxSec')));
  sec.classList.remove('anim-section'); void sec.offsetWidth; sec.classList.add('anim-section');

  if (next === 'otc') {{
    initOtcStore();
  }} else if (next === 'eda') {{
    if (!edaList.length && !$('edaQ').value) searchEda();
  }} else if (next === 'downloads') {{
    if (portalUnlocked) renderDownloadCenter();
    else setTimeout(() => $('pwInput').focus(), 100);
  }} else {{
    const isYp = next === 'yopharma';
    $('fDone').classList.toggle('hidden', !isYp);
    $('fRev').classList.toggle('hidden', !isYp);
    subFilter = 'all'; updateSubPills();
    rxIdx = 0; gPage = 0; revealed = false; resetImg();
    filterRx();
  }}
}}

function setSubFilter(v) {{ subFilter = v; updateSubPills(); filterRx(); }}
function updateSubPills() {{
  $('fAll').classList.toggle('active', subFilter === 'all');
  $('fDone').classList.toggle('active', subFilter === 'Done');
  $('fRev').classList.toggle('active', subFilter === 'Review');
}}
function toggleFavOnly() {{ favOnly = !favOnly; $('fFav').classList.toggle('active', favOnly); filterRx(); }}
function toggleEditedOnly() {{ editedOnly = !editedOnly; $('fEdited').classList.toggle('active', editedOnly); filterRx(); }}

function toggleRxMode() {{
  rxMode = rxMode === 'focus' ? 'grid' : 'focus';
  $('focusBox').classList.toggle('hidden', rxMode !== 'focus');
  $('gridBox').classList.toggle('hidden', rxMode !== 'grid');
  $('btnViewToggle').innerHTML = rxMode === 'focus'
    ? '<i class="fa-solid fa-grip"></i> عرض الكل'
    : '<i class="fa-solid fa-book-open"></i> روشتة واحدة';
  renderRx();
}}

function setCurFilter(cf) {{
  curFilter = (curFilter === cf) ? 'all' : cf;
  if ($('fCurActive')) $('fCurActive').classList.toggle('active', curFilter === 'active_only');
  if ($('fCurReady')) $('fCurReady').classList.toggle('active', curFilter === 'ready');
  if ($('fCurUnclear')) $('fCurUnclear').classList.toggle('active', curFilter === 'unclear');
  if ($('fCurArch')) $('fCurArch').classList.toggle('active', curFilter === 'archived');
  filterRx();
}}

async function pushCurationToServer(source, rxId, status, note, summary) {{
  const now = new Date().toISOString();
  const sb = getSbConfig();
  if (sb && supabaseLive) {{
    try {{
      if (status === 'pending') {{
        await fetch(
          `${{sb.url}}/rest/v1/rx_curation?source=eq.${{encodeURIComponent(source)}}&rx_id=eq.${{encodeURIComponent(rxId)}}`,
          {{ method: 'DELETE', headers: sbHeaders(sb.key) }}
        );
      }} else {{
        await fetch(`${{sb.url}}/rest/v1/rx_curation`, {{
          method: 'POST',
          headers: sbHeaders(sb.key, {{ 'Prefer': 'resolution=merge-duplicates' }}),
          body: JSON.stringify({{ source: source, rx_id: rxId, status: status, note: note || '', updated_at: now }})
        }});
      }}
      await fetch(`${{sb.url}}/rest/v1/edit_audit_log`, {{
        method: 'POST',
        headers: sbHeaders(sb.key),
        body: JSON.stringify({{ timestamp: now, source: source, rx_id: rxId, action: 'curation_' + status, summary: summary }})
      }});
    }} catch (e) {{
      console.warn('Supabase curation push failed:', e);
      toast('تم الحفظ محليًا — تعذر الإرسال لـ Supabase الآن');
    }}
  }}
}}

function applyRxCuration(status, noteOverride) {{
  if (!rxList.length) return;
  const it = rxList[rxIdx];
  const cur = getRxCuration(tab, it.id);
  const nextNote = noteOverride !== undefined ? noteOverride : (cur.note || '');
  const now = new Date().toISOString();
  const labels = {{ ready: 'جاهزة للتدريب', unclear: 'غير واضحة / للمراجعة', archived: 'مؤرشفة / مستبعدة', pending: 'إلغاء الفرز (قيد المراجعة)' }};
  if (status === 'pending') {{
    delete curationStore[tab][it.id];
  }} else {{
    curationStore[tab][it.id] = {{ status: status, note: nextNote, updated_at: now }};
  }}
  const summary = `تحديث حالة الروشتة: ${{labels[status] || status}}${{nextNote ? ' (' + nextNote + ')' : ''}}`;
  auditLog.unshift({{ timestamp: now, source: tab, rx_id: it.id, action: 'curation_' + status, summary: summary }});
  persistLocal();
  pushCurationToServer(tab, it.id, status, nextNote, summary);
  toast(summary);
  if (curFilter !== 'all') filterRx(); else renderFocus();
}}

function toggleRxCuration(targetStatus) {{
  if (!rxList.length) return;
  const it = rxList[rxIdx];
  const cur = getRxCuration(tab, it.id);
  if (cur.status === targetStatus) {{
    applyRxCuration('pending', '');
    return;
  }}
  if (targetStatus === 'archived') {{
    openConfirmModal(
      'تأكيد أرشفة واستبعاد الروشتة',
      `هل تريد أرشفة الروشتة <b>${{esc(it.id)}}</b> (لن تُحذف — يمكنك استرجاعها أو تحميلها من قسم المؤرشفة في أي وقت)؟`,
      () => applyRxCuration('archived')
    );
  }} else {{
    applyRxCuration(targetStatus);
  }}
}}

function editRxCurationNote() {{
  if (!rxList.length) return;
  const it = rxList[rxIdx];
  const cur = getRxCuration(tab, it.id);
  const val = prompt('أضف ملاحظة أو سبب الفرز/الأرشفة (مثال: خط غير واضح / ليست روشتة / صورة مهزوزة):', cur.note || '');
  if (val === null) return;
  const st = cur.status === 'pending' ? 'unclear' : cur.status;
  applyRxCuration(st, val.trim().slice(0, 160));
}}

function filterRx() {{
  const src = tab === 'yopharma' ? (window.YOPHARMA_ITEMS || [])
    : (tab === 'huggingface' ? (window.HF_ITEMS || []) : (window.SEHACOM_ITEMS || []));
  const q = ($('rxQ').value || '').toLowerCase().trim();
  updateCurationPillCounts();
  rxList = src.filter(x => {{
    const curSt = getRxCuration(tab, x.id).status;
    if (curFilter === 'active_only' && curSt === 'archived') return false;
    if (curFilter === 'ready' && curSt !== 'ready') return false;
    if (curFilter === 'unclear' && curSt !== 'unclear') return false;
    if (curFilter === 'archived' && curSt !== 'archived') return false;
    if (favOnly && !favs.has(x.id)) return false;
    if (editedOnly && !isItemEdited(tab, x.id)) return false;
    if (tab === 'yopharma' && subFilter !== 'all' && x.st !== subFilter) return false;
    if (!q) return true;
    const meds = getEffectiveMeds(tab, x);
    return x.id.toLowerCase().includes(q) || String(x.i) === q || (x.sp || '').toLowerCase().includes(q)
      || (getRxCuration(tab, x.id).note || '').toLowerCase().includes(q)
      || meds.some(d => (d.n||'').toLowerCase().includes(q) || (d.tn||'').toLowerCase().includes(q) || (d.ac||'').toLowerCase().includes(q));
  }});
  if (rxIdx >= rxList.length) rxIdx = Math.max(0, rxList.length - 1);
  gPage = 0;
  renderRx();
}}

function step(d) {{ if (!rxList.length) return; rxIdx = (rxIdx + d + rxList.length) % rxList.length; revealed = false; resetImg(); renderFocus(); }}
function jump(v) {{
  const n = parseInt(v, 10); if (isNaN(n)) return;
  const i = rxList.findIndex(x => x.i === n);
  if (i !== -1) rxIdx = i; else if (n >= 1 && n <= rxList.length) rxIdx = n - 1;
  revealed = false; resetImg(); renderFocus();
}}
function openCard(id) {{
  const i = rxList.findIndex(x => x.id === id);
  if (i !== -1) rxIdx = i;
  rxMode = 'focus';
  $('focusBox').classList.remove('hidden'); $('gridBox').classList.add('hidden');
  $('btnViewToggle').innerHTML = '<i class="fa-solid fa-grip"></i> عرض الكل';
  revealed = false; resetImg(); renderFocus();
  window.scrollTo({{ top: 0, behavior: 'smooth' }});
}}

function togglePanMode() {{
  panMode = !panMode;
  $('btnHand').classList.toggle('active', panMode);
  updatePanCursor();
  if (panMode) toast('وضع اليد مفعّل — اسحب الصورة بالماوس أو الإصبع');
}}
function updatePanCursor() {{
  const box = $('imgBox');
  if (!box) return;
  const active = panMode || sc > 1.01;
  box.classList.toggle('can-pan', active);
}}
function zoom(d) {{
  sc = Math.max(0.6, Math.min(5, +(sc + d).toFixed(2)));
  if (sc <= 1) {{ panX = 0; panY = 0; }}
  applyTf();
}}
function toggleQuickZoom() {{
  if (sc > 1.1) {{ resetImg(); }}
  else {{ sc = 2.25; panX = 0; panY = 0; applyTf(); }}
}}
function rot(d) {{ dg = (dg + d) % 360; applyTf(); }}
function resetImg() {{ sc = 1; dg = 0; panX = 0; panY = 0; applyTf(); }}
function applyTf() {{
  $('rxImg').style.transform = `translate3d(${{panX}}px, ${{panY}}px, 0) scale(${{sc}}) rotate(${{dg}}deg)`;
  const zp = $('zoomPct'); if (zp) zp.textContent = Math.round(sc * 100) + '%';
  updatePanCursor();
}}
function wheelZoom(e) {{
  e.preventDefault();
  zoom(e.deltaY < 0 ? 0.25 : -0.25);
}}
function openLb() {{ const it = rxList[rxIdx]; if (!it) return; $('lbImg').src = it.img; $('lbImg').style.transform = `rotate(${{dg}}deg)`; $('lb').style.display = 'flex'; }}
function openBoxLb(url) {{ if (!url) return; $('lbImg').src = url; $('lbImg').style.transform = 'none'; $('lb').style.display = 'flex'; }}
function closeLb() {{ $('lb').style.display = 'none'; }}

function toggleQuiz() {{ quiz = !quiz; revealed = false; $('btnHide').classList.toggle('on', quiz); renderFocus(); }}
function reveal() {{ revealed = true; renderFocus(); }}
function toggleStar() {{
  const it = rxList[rxIdx]; if (!it) return;
  if (favs.has(it.id)) {{ favs.delete(it.id); toast('أُزيلت من المفضلة'); }}
  else {{ favs.add(it.id); toast('تم الحفظ في المفضلة'); }}
  localStorage.setItem(LS_FAV, JSON.stringify([...favs]));
  const sb = $('btnStar'); sb.classList.remove('star-pop'); void sb.offsetWidth; sb.classList.add('star-pop');
  renderFocus();
}}
function copyAns() {{
  const it = rxList[rxIdx]; if (!it) return;
  const meds = getEffectiveMeds(tab, it);
  const txt = meds.map(d => `${{d.n}}${{d.s ? ' ' + d.s : ''}}${{d.f ? ' (' + d.f + ')' : ''}}${{d.fa ? ' — ' + d.fa : ''}}`).join('\\n');
  navigator.clipboard.writeText(txt).then(() => toast('تم نسخ الأصناف بنجاح'));
}}

function findInEda(q) {{
  const clean = String(q || '').split(/[,;+\\(]/)[0].replace(/\\d+[.,/\\d]*\\s*(mg|gm|g|ml|mcg|iu|%)/gi, '').trim();
  $('edaQ').value = clean;
  edaCat = -1; updateEdaPills();
  switchTab('eda');
  searchEda();
  toast(`نتائج هيئة الدواء لـ: ${{clean}}`);
}}

function renderFocus() {{
  const box = $('medsBox'), qz = $('quizBox'), ebar = $('editControlsBar');
  if (!rxList.length) {{
    $('rxCode').textContent = '—'; $('rxBadge').textContent = '0'; $('rxImg').src = '';
    $('rxEditedTag').classList.add('hidden'); ebar.classList.add('hidden');
    box.innerHTML = '<div style="text-align:center;padding:40px;color:var(--muted);font-weight:700;">لا توجد نتائج مطابقة</div>';
    qz.classList.add('hidden'); return;
  }}
  const it = rxList[rxIdx];
  const meds = getEffectiveMeds(tab, it);
  const edited = isItemEdited(tab, it.id);

  $('rxCode').textContent = it.id;
  $('rxBadge').innerHTML = (tab === 'yopharma' || tab === 'huggingface') && it.sp
    ? `<i class="fa-solid fa-pills"></i> ${{meds.length}} أدوية • ${{esc(it.sp)}}`
    : `<i class="fa-solid fa-pills"></i> ${{meds.length}} أدوية`;
  $('rxEditedTag').classList.toggle('hidden', !edited);
  $('btnRevertRx').classList.toggle('hidden', !edited);
  const cur = getRxCuration(tab, it.id);
  const cBadge = $('rxCurBadge');
  if (cur.status === 'ready') {{
    cBadge.className = 'clbl clbl-exact'; cBadge.innerHTML = '<i class="fa-solid fa-circle-check"></i> جاهزة للتدريب';
  }} else if (cur.status === 'unclear') {{
    cBadge.className = 'clbl clbl-fuzzy'; cBadge.innerHTML = '<i class="fa-solid fa-triangle-exclamation"></i> غير واضحة';
  }} else if (cur.status === 'archived') {{
    cBadge.className = 'clbl clbl-unm'; cBadge.innerHTML = '<i class="fa-solid fa-box-archive"></i> مؤرشفة';
  }} else {{
    cBadge.className = 'clbl hidden'; cBadge.innerHTML = '';
  }}
  if ($('btnCurReady')) {{
    $('btnCurReady').classList.toggle('act-ready', cur.status === 'ready');
    $('btnCurUnclear').classList.toggle('act-unclear', cur.status === 'unclear');
    $('btnCurArch').classList.toggle('act-archived', cur.status === 'archived');
    const nt = $('rxCurNoteTxt');
    if (cur.note) {{ nt.classList.remove('hidden'); nt.textContent = '📝 ' + cur.note; }}
    else {{ nt.classList.add('hidden'); nt.textContent = ''; }}
  }}
  $('jumpNum').value = it.i;
  $('totalLbl').textContent = `/ ${{rxList.length}}`;
  const im = $('rxImg'); im.classList.remove('img-anim'); void im.offsetWidth; im.classList.add('img-anim'); im.src = it.img;

  const starred = favs.has(it.id);
  $('btnStar').innerHTML = starred ? '<i class="fa-solid fa-star"></i>' : '<i class="fa-regular fa-star"></i>';
  $('btnStar').classList.toggle('on', starred);

  const hide = quiz && !revealed;
  qz.classList.toggle('hidden', !hide);
  box.classList.toggle('hidden', hide);
  ebar.classList.toggle('hidden', hide);

  box.innerHTML = meds.map((d, k) => {{
    let cardCls = 'st-unm';
    let edaBadge = '<span class="clbl clbl-unm"><i class="fa-solid fa-circle-xmark"></i> غير مطابق</span>';
    if (d.st === 'exact_brand' || d.st === 'cosmetic_brand' || d.st === 'smart_eda') {{
      cardCls = 'st-exact';
      edaBadge = `<span class="clbl clbl-exact"><i class="fa-solid fa-circle-check"></i> مطابق EDA: ${{esc(d.tn || d.n)}}</span>`;
    }} else if (d.st === 'market_catalog') {{
      cardCls = 'st-market';
      edaBadge = '<span class="clbl clbl-market"><i class="fa-solid fa-store"></i> كتالوج السوق (OTC / مكمل)</span>';
    }} else if (d.st === 'high_fuzzy') {{
      cardCls = 'st-fuzzy';
      edaBadge = `<span class="clbl clbl-fuzzy"><i class="fa-solid fa-circle-exclamation"></i> قريب من EDA: ${{esc(d.tn)}}</span>`;
    }} else if (d.st === 'active_only') {{
      cardCls = 'st-active';
      edaBadge = '<span class="clbl clbl-active"><i class="fa-solid fa-flask"></i> مادة فعالة مباشرة</span>';
    }}

    const labels = [edaBadge];
    if (d.s) labels.push(`<span class="clbl clbl-str"><i class="fa-solid fa-weight-scale"></i> التركيز: ${{esc(d.s)}}</span>`);
    if (d.f) labels.push(`<span class="clbl clbl-frm"><i class="fa-solid fa-capsules"></i> الشكل: ${{esc(d.f)}}</span>`);
    if (d.pr != null) {{
      const oldH = (d.op && d.op != d.pr) ? ` <s style="opacity:0.62;font-size:10.5px;">${{d.op}}</s>` : '';
      labels.push(`<span class="clbl clbl-price"><i class="fa-solid fa-coins"></i> السعر: ${{d.pr}} ج.م${{oldH}}</span>`);
    }}
    if (d.ct) labels.push(`<span class="clbl clbl-active"><i class="fa-solid fa-tag"></i> ${{esc(d.ct)}}</span>`);
    if (d.fa) labels.push(`<span class="clbl clbl-dose"><i class="fa-solid fa-clock"></i> ${{esc(d.fa)}}</span>`);
    if (d.edited) labels.push('<span class="clbl clbl-edited"><i class="fa-solid fa-pen"></i> مُعدّل</span>');

    const qTarget = esc((d.ac || d.tn || d.n || '').replace(/'/g, ''));
    const acParts = String(d.ac || '').split(/\\s*[;\\n]+\\s*|\\s+\\+\\s+/).map(s => s.trim()).filter(Boolean);
    const activeHtml = acParts.length
      ? `<div class="ing-wrap">${{acParts.map(p => {{
          const pEsc = esc(p.replace(/'/g, ''));
          return `<span class="ing-chip" title="اضغط للبحث عن مثائل هذه المادة" onclick="findInEda('${{pEsc}}')"><i class="fa-solid fa-atom"></i> ${{esc(p)}}</span>`;
        }}).join('')}}</div>`
      : '<div class="med-active-txt"><i class="fa-solid fa-atom" style="opacity:0.4;"></i><span style="opacity:0.6;">المادة الفعالة غير مسجلة</span></div>';

    const boxSrc = d.im || d.imu || '';
    const boxEsc = esc(boxSrc.replace(/'/g, ''));
    const backupEsc = esc((d.im && d.imu ? d.imu : '').replace(/'/g, ''));
    const fallbackIco = '<div class="med-thumb-fallback"><i class="fa-solid fa-capsules"></i></div>';
    const onErrJs = backupEsc
      ? `if(!this.dataset.fb){{this.dataset.fb='1';this.src='${{backupEsc}}';}}else{{this.outerHTML='<div class=med-thumb-fallback><i class=\\'fa-solid fa-capsules\\'></i></div>';}}`
      : `this.outerHTML='<div class=med-thumb-fallback><i class=\\'fa-solid fa-capsules\\'></i></div>'`;
    const thumbHtml = boxSrc
      ? `<div class="med-thumb-wrap">
           <div class="med-thumb-inner"><img class="med-thumb-img" src="${{boxEsc}}" referrerpolicy="no-referrer" loading="lazy" alt="${{esc(d.n)}}" onclick="openBoxLb(this.src)" onerror="${{onErrJs}}"></div>
           <span class="med-num-badge">#${{k + 1}}</span>
         </div>`
      : `<div class="med-thumb-wrap"><div class="med-thumb-inner">${{fallbackIco}}</div><span class="med-num-badge">#${{k + 1}}</span></div>`;

    return `
      <div class="med-card ${{cardCls}}" style="animation-delay:${{Math.min(k * 50, 300)}}ms;">
        <div class="med-header">
          <div class="med-title-wrap">
            ${{thumbHtml}}
            <div class="med-name">${{esc(d.n)}}</div>
          </div>
          <div class="med-card-tools">
            <button class="mtool edit" title="تعديل الصنف" onclick="openDrugModal(${{k}})"><i class="fa-solid fa-pen-to-square"></i></button>
            <button class="mtool del" title="حذف الصنف" onclick="askDeleteDrug(${{k}})"><i class="fa-solid fa-trash-can"></i></button>
          </div>
        </div>
        <div class="lbl-row">${{labels.join('')}}</div>
        <div class="med-footer">
          ${{activeHtml}}
          <button class="btn-alt-pill" onclick="findInEda('${{qTarget}}')">
            <i class="fa-solid fa-shuffle"></i> مثائل هيئة الدواء
          </button>
        </div>
      </div>`;
  }}).join('') || '<div style="text-align:center;padding:26px;color:var(--muted);font-weight:700;">لا توجد أصناف في هذه الروشتة — اضغط "إضافة صنف جديد"</div>';
}}

/* ==================== PHARMACIST EDIT / ADD / DELETE WITH EXPLICIT CONFIRMATION ==================== */
function openDrugModal(idx) {{
  const it = rxList[rxIdx]; if (!it) return;
  editingMedIndex = idx;
  $('edAcDrop').classList.add('hidden');
  if (idx === -1) {{
    $('editModalTitle').innerHTML = '<i class="fa-solid fa-plus"></i> إضافة صنف جديد للروشتة';
    $('edName').value = ''; $('edStr').value = ''; $('edFrm').value = ''; $('edDose').value = ''; $('edAct').value = '';
  }} else {{
    const d = getEffectiveMeds(tab, it)[idx];
    $('editModalTitle').innerHTML = `<i class="fa-solid fa-pen-to-square"></i> تعديل الصنف #${{idx + 1}}`;
    $('edName').value = d.n || '';
    $('edStr').value = d.s || '';
    $('edFrm').value = d.f || '';
    $('edDose').value = d.fa || '';
    $('edAct').value = d.ac || '';
  }}
  $('editModal').classList.add('open');
  setTimeout(() => $('edName').focus(), 80);
}}
function closeEditModal() {{ $('editModal').classList.remove('open'); }}

function onEdNameInput() {{
  const q = ($('edName').value || '').toLowerCase().trim();
  const drop = $('edAcDrop');
  if (q.length < 2) {{ drop.classList.add('hidden'); return; }}
  const rows = window.EDA_ROWS || [];
  const hits = [];
  for (let i = 0; i < rows.length && hits.length < 8; i++) {{
    if (rows[i][6] <= 5 && rows[i][0].toLowerCase().includes(q)) hits.push(rows[i]);
  }}
  if (!hits.length) {{ drop.classList.add('hidden'); return; }}
  drop.innerHTML = hits.map((r, i) => `
    <div class="ac-item" onclick="pickEdaSuggestion(${{i}})">
      <div style="direction:ltr;text-align:left;"><b>${{esc(r[0])}}</b><br><small style="color:var(--muted);">${{esc(r[2]).slice(0,55)}}</small></div>
      <span class="clbl clbl-price">${{r[5] != null ? r[5] + ' ج' : 'EDA'}}</span>
    </div>`).join('');
  drop._hits = hits;
  drop.classList.remove('hidden');
}}

function pickEdaSuggestion(i) {{
  const r = ($('edAcDrop')._hits || [])[i];
  if (!r) return;
  $('edName').value = r[0];
  if (r[4]) $('edStr').value = r[4];
  if (r[3]) $('edFrm').value = r[3];
  if (r[2]) $('edAct').value = r[2];
  $('edAcDrop').classList.add('hidden');
}}

function openConfirmModal(titleHtml, msgText, diffHtml, onOk) {{
  $('confirmHead').innerHTML = `<h3>${{titleHtml}}</h3><button class="modal-close" onclick="closeConfirmModal()"><i class="fa-solid fa-xmark"></i></button>`;
  $('confirmMsg').textContent = msgText;
  $('confirmDiff').innerHTML = diffHtml;
  pendingConfirmFn = onOk;
  $('confirmModal').classList.add('open');
}}
function closeConfirmModal() {{ $('confirmModal').classList.remove('open'); pendingConfirmFn = null; }}
function executeConfirmedAction() {{ const fn = pendingConfirmFn; closeConfirmModal(); if (fn) fn(); }}

function requestSaveDrugConfirm() {{
  const it = rxList[rxIdx]; if (!it) return;
  const newName = $('edName').value.trim();
  if (!newName) {{ toast('يرجى كتابة اسم الدواء أولاً'); return; }}
  const newStr = $('edStr').value.trim();
  const newFrm = $('edFrm').value.trim();
  const newDose = $('edDose').value.trim();
  const newAct = $('edAct').value.trim();

  const curMeds = getEffectiveMeds(tab, it);
  const oldObj = editingMedIndex >= 0 ? curMeds[editingMedIndex] : null;
  const diffHtml = oldObj
    ? `<div><b>الاسم القديم:</b> <span style="color:#E11D48;direction:ltr;">${{esc(oldObj.n)}}</span></div>
       <div><b>الاسم الجديد:</b> <span style="color:#0D9488;font-weight:800;direction:ltr;">${{esc(newName)}}</span></div>
       ${{newStr ? `<div><b>التركيز:</b> ${{esc(newStr)}}</div>` : ''}}
       ${{newFrm ? `<div><b>الشكل:</b> ${{esc(newFrm)}}</div>` : ''}}
       ${{newDose ? `<div><b>الجرعة:</b> ${{esc(newDose)}}</div>` : ''}}`
    : `<div><b>إضافة صنف جديد للروشتة (${{it.id}}):</b></div>
       <div style="color:#0D9488;font-weight:800;direction:ltr;">${{esc(newName)}} ${{esc(newStr)}} ${{esc(newFrm)}}</div>`;

  openConfirmModal(
    '<i class="fa-solid fa-circle-question"></i> تأكيد حفظ التعديلات',
    'هل أنت متأكد من حفظ هذه التعديلات في قاعدة بيانات الروشتة؟',
    diffHtml,
    () => commitDrugSave(it, editingMedIndex, newName, newStr, newFrm, newDose, newAct)
  );
}}

function commitDrugSave(it, idx, n, s, f, fa, ac) {{
  const meds = JSON.parse(JSON.stringify(getEffectiveMeds(tab, it)));
  const edaHit = lookupInEdaLive(n);
  const newRec = {{
    n, s, f, fa,
    ac: ac || edaHit.ac || '',
    st: edaHit.st,
    tn: edaHit.tn,
    pr: edaHit.pr,
    im: edaHit.im || '',
    ct: edaHit.ct || '',
    edited: true
  }};
  let action = 'edit_drug', summary = '';
  if (idx === -1) {{
    meds.push(newRec);
    action = 'add_drug';
    summary = `إضافة صنف جديد: ${{n}}`;
  }} else {{
    const oldN = meds[idx].n;
    meds[idx] = Object.assign({{}}, meds[idx], newRec);
    summary = `تعديل: ${{oldN}} ← ${{n}}`;
  }}

  const now = new Date().toISOString().slice(0, 19);
  editsStore[tab][it.id] = {{ meds, updated_at: now }};
  auditLog.unshift({{ timestamp: now, source: tab, rx_id: it.id, action, summary }});
  persistLocal();
  pushEditToServer(tab, it.id, action, summary, meds, it.raw || '');
  closeEditModal();
  renderFocus();
  toast('تم حفظ التعديل بنجاح وتحديث مطابقة هيئة الدواء');
}}

function askDeleteDrug(idx) {{
  const it = rxList[rxIdx]; if (!it) return;
  const meds = getEffectiveMeds(tab, it);
  const target = meds[idx];
  if (!target) return;
  openConfirmModal(
    '<i class="fa-solid fa-trash-can"></i> تأكيد حذف الصنف',
    'هل أنت متأكد من حذف هذا الصنف من الروشتة؟',
    `<div style="color:#E11D48;font-weight:800;direction:ltr;">${{esc(target.n)}} ${{esc(target.s || '')}}</div>
     <div style="font-size:12px;color:var(--muted);margin-top:4px;">ملاحظة: النسخة الأصلية تظل محفوظة ويمكنك استرجاعها في أي وقت.</div>`,
    () => {{
      const copy = JSON.parse(JSON.stringify(meds));
      copy.splice(idx, 1);
      const now = new Date().toISOString().slice(0, 19);
      const summary = `حذف صنف: ${{target.n}}`;
      editsStore[tab][it.id] = {{ meds: copy, updated_at: now }};
      auditLog.unshift({{ timestamp: now, source: tab, rx_id: it.id, action: 'delete_drug', summary }});
      persistLocal();
      pushEditToServer(tab, it.id, 'delete_drug', summary, copy, it.raw || '');
      renderFocus();
      toast('تم حذف الصنف وحفظ التعديل');
    }}
  );
}}

function askRevertRx() {{
  const it = rxList[rxIdx]; if (!it) return;
  openConfirmModal(
    '<i class="fa-solid fa-rotate-left"></i> استرجاع الأصل',
    `هل أنت متأكد من إلغاء التعديلات على الروشتة ${{it.id}} واسترجاع النسخة الأصلية؟`,
    `<div>سيتم إرجاع الأصناف الأصلية (${{it.m.length}} أصناف) وتسجيل عملية الاسترجاع في السجل.</div>`,
    () => {{
      delete editsStore[tab][it.id];
      const now = new Date().toISOString().slice(0, 19);
      auditLog.unshift({{ timestamp: now, source: tab, rx_id: it.id, action: 'reset', summary: 'استرجاع النسخة الأصلية' }});
      persistLocal();
      pushEditToServer(tab, it.id, 'reset', 'استرجاع النسخة الأصلية', it.m, it.raw || '');
      renderFocus();
      toast('تم استرجاع النسخة الأصلية');
    }}
  );
}}

/* ==================== GRID VIEW ==================== */
function gStep(d) {{
  const maxP = Math.max(0, Math.ceil(rxList.length / G_PER) - 1);
  gPage = Math.max(0, Math.min(maxP, gPage + d));
  renderGrid(); window.scrollTo({{ top: 0, behavior: 'smooth' }});
}}
function renderGrid() {{
  const maxP = Math.max(0, Math.ceil(rxList.length / G_PER) - 1);
  if (gPage > maxP) gPage = maxP;
  const sl = rxList.slice(gPage * G_PER, (gPage + 1) * G_PER);
  $('gInfo').textContent = `صفحة ${{gPage + 1}} من ${{maxP + 1}}`;
  $('rxGrid').innerHTML = sl.map((x, idx) => {{
    const meds = getEffectiveMeds(tab, x);
    const ed = isItemEdited(tab, x.id);
    const curSt = getRxCuration(tab, x.id).status;
    const curIco = curSt === 'ready' ? '<i class="fa-solid fa-circle-check" style="color:#10B981;" title="جاهزة"></i>'
      : (curSt === 'unclear' ? '<i class="fa-solid fa-triangle-exclamation" style="color:#F59E0B;" title="غير واضحة"></i>'
      : (curSt === 'archived' ? '<i class="fa-solid fa-box-archive" style="color:#E11D48;" title="مؤرشفة"></i>' : ''));
    return `
      <div class="g-card ${{curSt === 'archived' ? 'is-archived' : ''}}" style="animation-delay:${{Math.min(idx * 28, 280)}}ms;" onclick="openCard('${{x.id}}')">
        <img src="${{x.img}}" loading="lazy" alt="${{x.id}}">
        <div class="g-info">
          <div class="g-top">
            <span>#${{x.i}} • ${{x.id}} ${{curIco}} ${{ed ? '<i class="fa-solid fa-user-check" style="color:#7C3AED;"></i>' : ''}} ${{favs.has(x.id) ? '<i class="fa-solid fa-star" style="color:#F59E0B;"></i>' : ''}}</span>
            <span class="clbl clbl-dose"><i class="fa-solid fa-pills"></i> ${{meds.length}}</span>
          </div>
          <div class="g-meds">${{meds.map(d => esc(d.n)).join(' • ')}}</div>
        </div>
      </div>`;
  }}).join('');
}}
function renderRx() {{ if (rxMode === 'focus') renderFocus(); else renderGrid(); }}

/* ==================== EDA DATABASE TABLE (UNIFIED SINGLE-FILE 82,795) ==================== */
function setEdaScope(scope) {{
  edaScope = scope;
  $('edaScopeAll').classList.toggle('active', scope === 'all');
  $('edaScopeActive').classList.toggle('active', scope === 'active');
  $('edaScopeArch').classList.toggle('active', scope === 'archive');
  $('ecVet').classList.toggle('hidden', scope === 'active');
  if (scope === 'active' && edaCat === -3) {{ edaCat = -1; updateEdaPills(); }}
  if (scope === 'archive' && edaMkt) {{ edaMkt = false; $('ecMkt').classList.remove('active'); }}
  searchEda();
}}

function setEdaCat(c) {{ edaCat = c; updateEdaPills(); searchEda(); }}
function updateEdaPills() {{
  $('ecAll').classList.toggle('active', edaCat === -1);
  $('ecHuman').classList.toggle('active', edaCat === 0);
  $('ecMedOther').classList.toggle('active', edaCat === -2);
  $('ecCosm').classList.toggle('active', edaCat === 5);
  $('ecVet').classList.toggle('active', edaCat === -3);
}}
function togglePriceSort() {{ edaPriceAsc = !edaPriceAsc; $('ecPrice').classList.toggle('active', edaPriceAsc); searchEda(); }}
function toggleMktOnly() {{ edaMkt = !edaMkt; $('ecMkt').classList.toggle('active', edaMkt); searchEda(); }}
function debouncedEda() {{ clearTimeout(eTimer); eTimer = setTimeout(searchEda, 160); }}

function searchEda() {{
  const rows = window.EDA_ROWS || [];
  const q = ($('edaQ').value || '').toLowerCase().trim();
  const out = [];
  for (let i = 0; i < rows.length; i++) {{
    const r = rows[i];
    if (edaScope === 'active' && r[7] === 0) continue;
    if (edaScope === 'archive' && r[7] !== 0) continue;
    if (edaCat === -2) {{ if (r[6] < 1 || r[6] > 4) continue; }}
    else if (edaCat === -3) {{ if (r[6] !== 6 && r[6] !== 7) continue; }}
    else if (edaCat !== -1 && r[6] !== edaCat) continue;
    if (edaMkt && r[7] !== 1) continue;
    if (q && !(r[0].toLowerCase().includes(q) || r[1].toLowerCase().includes(q) || r[2].toLowerCase().includes(q))) continue;
    out.push(r);
  }}
  if (edaPriceAsc) out.sort((a, b) => (a[5] == null || a[5] <= 0 ? 1e9 : a[5]) - (b[5] == null || b[5] <= 0 ? 1e9 : b[5]));
  edaList = out; ePage = 0;
  const scopeLbl = edaScope === 'all' ? 'السجل الكامل لهيئة الدواء' : (edaScope === 'active' ? 'القاعدة النشطة بالسوق فقط' : 'الأرشيف غير النشط فقط');
  $('edaStat').innerHTML = `<i class="fa-solid fa-database" style="color:var(--primary);"></i> عرض <b>${{edaList.length.toLocaleString()}}</b> مستحضر من <b>${{scopeLbl}}</b>`;
  renderEda();
}}

function eStep(d) {{
  const maxP = Math.max(0, Math.ceil(edaList.length / E_PER) - 1);
  ePage = Math.max(0, Math.min(maxP, ePage + d));
  renderEda(); window.scrollTo({{ top: 0, behavior: 'smooth' }});
}}
const EDA_CAT_FALLBACK = {{ 0:'أدوية بشرية', 1:'مستحضرات بيولوجية', 2:'أدوية طوارئ ونواقص', 3:'أدوية عشبية', 4:'مكملات ومستحضرات تكميلية', 5:'تجميل وعناية', 6:'أدوية بيطرية', 7:'مبيدات ومطهرات' }};
function renderEda() {{
  const cats = (window.EDA_META && window.EDA_META.categories) || [];
  const maxP = Math.max(0, Math.ceil(edaList.length / E_PER) - 1);
  if (ePage > maxP) ePage = maxP;
  const sl = edaList.slice(ePage * E_PER, (ePage + 1) * E_PER);
  $('eInfo').textContent = `صفحة ${{ePage + 1}} من ${{maxP + 1}}`;
  $('edaTbody').innerHTML = sl.map(r => {{
    const catAr = (cats[r[6]] && cats[r[6]].ar) || EDA_CAT_FALLBACK[r[6]] || '';
    const actEsc = esc(r[2].replace(/'/g, ''));
    const mktPill = r[7] === 1
      ? '<span class="clbl clbl-exact"><i class="fa-solid fa-circle-check"></i> متداول</span>'
      : (r[7] === 2
        ? '<span class="clbl clbl-market"><i class="fa-solid fa-store"></i> متوفر بالسوق</span>'
        : '<span class="clbl clbl-unm"><i class="fa-solid fa-box-archive"></i> أرشيف / غير متداول</span>');
    const pricePill = r[5] != null
      ? `<span class="clbl clbl-price"><i class="fa-solid fa-coins"></i> ${{r[5]}} ج.م</span>`
      : '<span style="color:var(--muted);">—</span>';
    const formPills = [];
    if (r[3]) formPills.push(`<span class="clbl clbl-frm">${{esc(r[3])}}</span>`);
    if (r[4]) {{
      const strTxt = /^(0\.0+\s*comb|comb\s*0\.0+)$/i.test(String(r[4]).trim()) ? 'تركيبة مركّبة' : r[4];
      formPills.push(`<span class="clbl clbl-str">${{esc(strTxt)}}</span>`);
    }}
    if (r[10]) formPills.push(`<span class="clbl clbl-active">${{esc(r[10])}}</span>`);
    const imSrc = r[9] || '';
    const imEsc = esc(imSrc.replace(/'/g, ''));
    const edaThumb = imSrc
      ? `<img class="eda-thumb" src="${{imEsc}}" referrerpolicy="no-referrer" loading="lazy" alt="${{esc(r[0])}}" onclick="openBoxLb(this.src)" onerror="this.outerHTML='<div class=eda-thumb-ph><i class=\\'fa-solid fa-pills\\'></i></div>'">`
      : '<div class="eda-thumb-ph"><i class="fa-solid fa-pills"></i></div>';
    return `
      <tr>
        <td data-label="الدواء"><div class="eda-thumb-cell">${{edaThumb}}<div><div class="td-brand">${{esc(r[0])}}</div>${{r[1] ? `<div class="td-ar">${{esc(r[1])}}</div>` : ''}}</div></div></td>
        <td data-label="المادة الفعالة"><div class="td-active">${{esc(r[2]) || '—'}}</div></td>
        <td data-label="الشكل والتركيز"><div style="display:flex;flex-wrap:wrap;gap:5px;justify-content:flex-end;">${{formPills.join('') || '—'}}</div></td>
        <td data-label="السعر">${{pricePill}}</td>
        <td data-label="الحالة"><div style="text-align:left;"><div>${{mktPill}}</div><div style="font-size:11.5px;color:var(--muted);margin-top:4px;">${{esc(catAr)}}</div></div></td>
        <td data-label="الشركة"><div class="td-comp">${{esc(r[8]) || '—'}}</div></td>
        <td data-label="">${{r[2] ? `<button class="btn-alt-pill" onclick="findInEda('${{actEsc}}')"><i class="fa-solid fa-shuffle"></i> المثائل</button>` : '—'}}</td>
      </tr>`;
  }}).join('') || '<tr><td colspan="7" style="text-align:center;padding:36px;color:var(--muted);font-weight:700;">لا توجد نتائج مطابقة</td></tr>';
}}

/* ==================== OTC / PHARMACY E-COMMERCE STOREFRONT ==================== */
function initOtcStore() {{
  if (!window.OTC_ROWS || !window.OTC_META) {{
    $('otcStat').innerHTML = '<i class="fa-solid fa-spinner fa-spin" style="color:var(--primary);"></i> جاري تحميل كتالوج الأدوية والـ OTC النظيف...';
    setTimeout(initOtcStore, 180);
    return;
  }}
  if (!otcCatsBuilt) {{
    otcCatsBuilt = true;
    const cats = window.OTC_META.categories || [];
    const bar = $('otcCatsBar');
    bar.innerHTML = `<button class="otc-cat-chip active" data-cid="-1" onclick="setOtcCat(-1)"><i class="fa-solid fa-border-all"></i> الكل <span>${{window.OTC_META.total.toLocaleString()}}</span></button>`
      + cats.map(c => `<button class="otc-cat-chip" data-cid="${{c.id}}" onclick="setOtcCat(${{c.id}})">${{esc(c.ar)}} <span>${{c.count.toLocaleString()}}</span></button>`).join('');
  }}
  if (!otcList.length && !$('otcQ').value) searchOtc();
}}

function setOtcCat(c) {{
  otcCat = c;
  document.querySelectorAll('#otcCatsBar .otc-cat-chip').forEach(b => b.classList.toggle('active', Number(b.dataset.cid) === c));
  searchOtc();
}}
function toggleOtcImgOnly() {{ otcImgOnly = !otcImgOnly; $('otcImgOnly').classList.toggle('active', otcImgOnly); searchOtc(); }}
function toggleOtcOldPrice() {{ otcOldOnly = !otcOldOnly; $('otcPriceChg').classList.toggle('active', otcOldOnly); searchOtc(); }}
function setOtcSort(m) {{
  otcSort = (otcSort === m) ? 'default' : m;
  $('otcSortLow').classList.toggle('active', otcSort === 'low');
  $('otcSortHigh').classList.toggle('active', otcSort === 'high');
  searchOtc();
}}
function debouncedOtc() {{ clearTimeout(otcTimer); otcTimer = setTimeout(searchOtc, 180); }}

function searchOtc() {{
  const rows = window.OTC_ROWS || [];
  const q = ($('otcQ').value || '').toLowerCase().trim();
  const out = [];
  for (let i = 0; i < rows.length; i++) {{
    const r = rows[i]; // [pid, ar, en, act, pr, op, cidx, sub, brand, bc, img, uses, pharma, umaj, umin, src]
    if (otcCat !== -1 && r[6] !== otcCat) continue;
    if (otcImgOnly && !r[10]) continue;
    if (otcOldOnly && !r[5]) continue;
    if (q && !(r[1].toLowerCase().includes(q) || r[2].toLowerCase().includes(q) || r[3].toLowerCase().includes(q) || r[9].includes(q) || r[8].toLowerCase().includes(q))) continue;
    out.push(r);
  }}
  if (otcSort === 'low') out.sort((a, b) => (a[4] == null || a[4] <= 0 ? 1e9 : a[4]) - (b[4] == null || b[4] <= 0 ? 1e9 : b[4]));
  else if (otcSort === 'high') out.sort((a, b) => (b[4] == null || b[4] <= 0 ? -1 : b[4]) - (a[4] == null || a[4] <= 0 ? -1 : a[4]));
  otcList = out; otcPage = 0;
  $('otcStat').innerHTML = `<i class="fa-solid fa-store" style="color:var(--primary);"></i> عرض <b>${{otcList.length.toLocaleString()}}</b> منتج من كتالوج الأدوية والـ OTC`;
  renderOtcGrid();
}}

function otcStep(d) {{
  const maxP = Math.max(0, Math.ceil(otcList.length / OTC_PER) - 1);
  otcPage = Math.max(0, Math.min(maxP, otcPage + d));
  renderOtcGrid(); window.scrollTo({{ top: 0, behavior: 'smooth' }});
}}

function renderOtcGrid() {{
  const cats = (window.OTC_META && window.OTC_META.categories) || [];
  const maxP = Math.max(0, Math.ceil(otcList.length / OTC_PER) - 1);
  if (otcPage > maxP) otcPage = maxP;
  const sl = otcList.slice(otcPage * OTC_PER, (otcPage + 1) * OTC_PER);
  $('otcInfo').textContent = `صفحة ${{otcPage + 1}} من ${{maxP + 1}}`;
  window._otcSlice = sl;

  $('otcGrid').innerHTML = sl.map((r, idx) => {{
    const catAr = cats[r[6]] ? cats[r[6]].ar : '';
    const imEsc = esc((r[10] || '').replace(/'/g, ''));
    const imgHtml = r[10]
      ? `<img src="${{imEsc}}" referrerpolicy="no-referrer" loading="lazy" alt="${{esc(r[1] || r[2])}}" onclick="openBoxLb(this.src)" onerror="this.outerHTML='<i class=\\'fa-solid fa-prescription-bottle-medical otc-stage-ph\\'></i>'">`
      : '<i class="fa-solid fa-prescription-bottle-medical otc-stage-ph"></i>';
    const isImp = /illegal import|مستورد|استيراد/i.test((r[2] || '') + ' ' + (r[1] || ''));
    const priceHtml = (r[4] != null && r[4] > 0)
      ? `<div class="otc-price-float">${{r[4]}} ج.م${{r[5] ? `<span class="otc-old-pr">${{r[5]}}</span>` : ''}}</div>`
      : `<div class="otc-price-float" style="background:rgba(15,23,42,0.82);font-size:11px;">${{isImp ? '🌐 مستورد (سعر متغير)' : '⏳ غير مسعّر رسميًا'}}</div>`;
    const simTarget = esc((r[3] || r[2] || r[1] || '').replace(/'/g, ''));
    return `
      <div class="otc-card" style="animation-delay:${{Math.min(idx * 20, 220)}}ms;">
        <div class="otc-stage">
          <span class="otc-cat-float">${{esc(catAr)}}</span>
          ${{imgHtml}}
          ${{priceHtml}}
        </div>
        <div class="otc-body">
          <div class="otc-ar">${{esc(r[1] || r[2])}}</div>
          ${{r[2] ? `<div class="otc-en">${{esc(r[2])}}</div>` : ''}}
          ${{r[3] ? `<div class="otc-act"><i class="fa-solid fa-atom"></i> ${{esc(r[3])}}</div>` : ''}}
          ${{r[8] ? `<div style="font-size:11px;color:var(--muted);"><i class="fa-solid fa-building"></i> ${{esc(r[8])}}</div>` : ''}}
          <div class="otc-actions">
            <button class="det" onclick="openOtcDetail(${{idx}})"><i class="fa-solid fa-circle-info"></i> التفاصيل</button>
            <button class="sim" onclick="findInEda('${{simTarget}}')"><i class="fa-solid fa-shuffle"></i> المثائل</button>
          </div>
        </div>
      </div>`;
  }}).join('') || '<div style="grid-column:1/-1;text-align:center;padding:42px;color:var(--muted);font-weight:700;">لا توجد منتجات مطابقة للبحث</div>';
}}

function openOtcDetail(idx) {{
  const r = (window._otcSlice || [])[idx];
  if (!r) return;
  const cats = (window.OTC_META && window.OTC_META.categories) || [];
  const catAr = cats[r[6]] ? cats[r[6]].ar : '';
  const imEsc = esc((r[10] || '').replace(/'/g, ''));
  $('otcModalTitle').innerHTML = `<i class="fa-solid fa-capsules"></i> ${{esc(r[1] || r[2])}}`;
  $('otcModalBody').innerHTML = `
    <div style="display:flex;gap:16px;flex-wrap:wrap;align-items:center;margin-bottom:14px;">
      <div style="width:130px;height:130px;border-radius:16px;background:#fff;border:1px solid var(--border);display:grid;place-items:center;padding:8px;flex-shrink:0;">
        ${{r[10] ? `<img src="${{imEsc}}" referrerpolicy="no-referrer" style="max-width:100%;max-height:100%;object-fit:contain;cursor:zoom-in;" onclick="openBoxLb(this.src)">` : '<i class="fa-solid fa-capsules" style="font-size:40px;color:var(--primary);"></i>'}}
      </div>
      <div style="flex:1;min-width:200px;">
        <div style="font-size:17px;font-weight:800;margin-bottom:4px;">${{esc(r[1])}}</div>
        ${{r[2] ? `<div style="font-size:13.5px;color:var(--muted);direction:ltr;text-align:right;font-weight:700;margin-bottom:8px;">${{esc(r[2])}}</div>` : ''}}
        <div class="lbl-row">
          ${{r[4] != null ? `<span class="clbl clbl-price"><i class="fa-solid fa-coins"></i> السعر: ${{r[4]}} ج.م${{r[5] ? ` (كان ${{r[5]}})` : ''}}</span>` : ''}}
          <span class="clbl clbl-active">${{esc(catAr)}}</span>
          ${{r[7] ? `<span class="clbl clbl-frm">${{esc(r[7])}}</span>` : ''}}
          ${{r[9] ? `<span class="clbl clbl-str"><i class="fa-solid fa-barcode"></i> ${{esc(r[9])}}</span>` : ''}}
        </div>
      </div>
    </div>
    ${{r[3] ? `<div class="confirm-diff"><b><i class="fa-solid fa-atom"></i> المادة الفعالة:</b><br><span style="direction:ltr;display:inline-block;">${{esc(r[3])}}</span></div>` : ''}}
    ${{r[11] ? `<div class="confirm-diff"><b><i class="fa-solid fa-notes-medical"></i> دواعي الاستعمال / الوصف:</b><br>${{esc(r[11])}}</div>` : ''}}
    ${{r[12] ? `<div class="confirm-diff"><b><i class="fa-solid fa-flask"></i> الفارماكولوجي:</b><br>${{esc(r[12])}}</div>` : ''}}
    <div style="display:flex;gap:10px;flex-wrap:wrap;font-size:12.5px;color:var(--muted);margin-top:8px;">
      ${{r[8] ? `<span><b>الشركة:</b> ${{esc(r[8])}}</span>` : ''}}
      ${{r[13] ? `<span><b>الوحدات:</b> ${{esc(r[13])}} ${{r[14] ? '/ ' + esc(r[14]) : ''}}</span>` : ''}}
      <span><b>الكود:</b> ${{esc(r[0])}}</span>
    </div>`;
  const simTarget = esc((r[3] || r[2] || r[1] || '').replace(/'/g, ''));
  $('otcModalFoot').innerHTML = `
    <button class="soft-btn" onclick="closeOtcModal()">إغلاق</button>
    <button class="pill active" onclick="closeOtcModal();findInEda('${{simTarget}}')"><i class="fa-solid fa-shuffle"></i> عرض المثائل في هيئة الدواء</button>`;
  $('otcModal').classList.add('open');
}}
function closeOtcModal() {{ $('otcModal').classList.remove('open'); }}

function dlOtc(fmt) {{
  const rows = window.OTC_ROWS || [];
  if (!rows.length) {{ toast('جاري تحميل كتالوج OTC — حاول بعد ثانيتين'); return; }}
  const cats = (window.OTC_META && window.OTC_META.categories) || [];
  const stamp = new Date().toISOString().slice(0, 10);
  if (fmt === 'json') {{
    const objs = rows.map(r => ({{
      product_id: r[0], name_ar: r[1], name_en: r[2], active_ingredient: r[3],
      price_egp: r[4], old_price_egp: r[5], category: cats[r[6]] ? cats[r[6]].ar : '',
      subcategory: r[7], company: r[8], barcode: r[9], image_url: r[10], uses: r[11], pharmacology: r[12]
    }}));
    triggerDownload(`medlink_otc_catalog_41k_${{stamp}}.json`, JSON.stringify(objs), 'application/json;charset=utf-8');
  }} else if (fmt === 'sql') {{
    const lines = [
      `-- MedLink Unified OTC & Drug Catalog SQLite Dump (${{rows.length}} products)`,
      'BEGIN TRANSACTION;',
      'CREATE TABLE IF NOT EXISTS otc_products (product_id TEXT PRIMARY KEY, name_ar TEXT, name_en TEXT, active_ingredient TEXT, price_egp REAL, old_price_egp REAL, category TEXT, subcategory TEXT, company TEXT, barcode TEXT, image_url TEXT, uses TEXT, pharmacology TEXT);'
    ];
    for (let i = 0; i < rows.length; i++) {{
      const r = rows[i];
      lines.push(`INSERT OR REPLACE INTO otc_products VALUES (${{sqlStr(r[0])}},${{sqlStr(r[1])}},${{sqlStr(r[2])}},${{sqlStr(r[3])}},${{r[4]==null?'NULL':Number(r[4])}},${{r[5]==null?'NULL':Number(r[5])}},${{sqlStr(cats[r[6]]?cats[r[6]].ar:'')}},${{sqlStr(r[7])}},${{sqlStr(r[8])}},${{sqlStr(r[9])}},${{sqlStr(r[10])}},${{sqlStr(r[11])}},${{sqlStr(r[12])}});`);
    }}
    lines.push('COMMIT;');
    triggerDownload(`medlink_otc_catalog_41k_sqlite_${{stamp}}.sql`, lines.join('\\n') + '\\n', 'application/sql;charset=utf-8');
  }} else {{
    const hdr = ['Product_ID','Name_AR','Name_EN','Active_Ingredient','Price_EGP','Old_Price_EGP','Category','Subcategory','Company','Barcode','Image_URL','Uses','Pharmacology'].join(',');
    const lines = rows.map(r => [r[0],r[1],r[2],r[3],r[4]??'',r[5]??'',cats[r[6]]?cats[r[6]].ar:'',r[7],r[8],r[9],r[10],r[11],r[12]].map(csvCell).join(','));
    triggerDownload(`medlink_otc_catalog_41k_${{stamp}}.csv`, '\\uFEFF' + [hdr, ...lines].join('\\r\\n'), 'text/csv;charset=utf-8');
  }}
}}

function switchDlSub(sub) {{
  $('dltAll').classList.toggle('active', sub === 'all');
  $('dltSrc').classList.toggle('active', sub === 'sources');
  $('dltDb').classList.toggle('active', sub === 'dbs');
  $('dlPaneAll').classList.toggle('hidden', sub !== 'all');
  $('dlPaneSources').classList.toggle('hidden', sub !== 'sources');
  $('dlPaneDbs').classList.toggle('hidden', sub !== 'dbs');
}}

function collectUniqueLocalDrugBoxes() {{
  const map = new Map();
  ['SEHACOM_ITEMS', 'YOPHARMA_ITEMS', 'HF_ITEMS'].forEach(k => {{
    (window[k] || []).forEach(it => {{
      (it.m || []).forEach(m => {{
        if (m.im && m.im.startsWith('images_drugs/')) {{
          const fn = m.im.split('/').pop();
          if (!map.has(fn)) map.set(fn, m.im);
        }}
      }});
    }});
  }});
  return Array.from(map.entries());
}}

async function dlDrugBoxesZip(includeDb) {{
  if (typeof JSZip === 'undefined') {{ toast('مكتبة ضغط ZIP تحتاج اتصالاً بالإنترنت'); return; }}
  const list = collectUniqueLocalDrugBoxes();
  if (!list.length) {{ toast('لا توجد صور علب محلية'); return; }}
  zipCancelled = false;
  $('zipModal').classList.add('open');
  $('zipBar').style.width = '2%';
  $('zipStatus').textContent = includeDb
    ? `جاري تجميع ${{list.length.toLocaleString()}} صورة علبة + كتالوج OTC وجدول الروابط...`
    : `جاري تجميع ${{list.length.toLocaleString()}} صورة علبة دواء (WebP)...`;
  $('zipSub').textContent = `0 / ${{list.length}}`;

  const zip = new JSZip();
  let done = 0, failed = 0, bytesLoaded = 0;
  const CONC = 16;
  for (let i = 0; i < list.length; i += CONC) {{
    if (zipCancelled) return;
    const chunk = list.slice(i, i + CONC);
    await Promise.all(chunk.map(async ([fn, url]) => {{
      try {{
        const resp = await fetch(url);
        if (!resp.ok) throw new Error('HTTP ' + resp.status);
        const buf = await resp.arrayBuffer();
        bytesLoaded += buf.byteLength;
        zip.file('DrugBoxes/' + fn, buf, {{ binary: true }});
      }} catch (e) {{ failed++; }}
      finally {{ done++; }}
    }}));
    $('zipBar').style.width = Math.round((done / list.length) * 85) + '%';
    $('zipSub').textContent = `${{done}} / ${{list.length}} boxes (${{fmtBytes(bytesLoaded)}}${{failed ? ' • failed: ' + failed : ''}})`;
  }}
  if (zipCancelled) return;
  if (includeDb) {{
    $('zipStatus').textContent = 'جاري إضافة كتالوج OTC وجدول روابط الـ 30,737 صورة...';
    const otcRows = window.OTC_ROWS || [];
    const cats = (window.OTC_META && window.OTC_META.categories) || [];
    const hdr = ['Product_ID','Name_AR','Name_EN','Active_Ingredient','Price_EGP','Old_Price_EGP','Category','Subcategory','Company','Barcode','Image_URL','Uses','Pharmacology'].join(',');
    const lines = otcRows.map(r => [r[0],r[1],r[2],r[3],r[4]??'',r[5]??'',cats[r[6]]?cats[r[6]].ar:'',r[7],r[8],r[9],r[10],r[11],r[12]].map(csvCell).join(','));
    zip.file('OTC_Clean_Catalog_35K.csv', '\\uFEFF' + [hdr, ...lines].join('\\r\\n'));
    const imgOnly = otcRows.filter(r => r[10]);
    const lHdr = ['Product_ID','Name_AR','Name_EN','Price_EGP','Category','Barcode','Image_URL'].join(',');
    const lLines = imgOnly.map(r => [r[0],r[1],r[2],r[4]??'',cats[r[6]]?cats[r[6]].ar:'',r[9],r[10]].map(csvCell).join(','));
    zip.file('DrugBox_Image_Links_30K.csv', '\\uFEFF' + [lHdr, ...lLines].join('\\r\\n'));
  }}
  $('zipStatus').textContent = 'جاري ضغط ملف ZIP النهائي...';
  const blob = await zip.generateAsync({{ type: 'blob', compression: 'STORE' }}, meta => {{
    $('zipBar').style.width = (85 + Math.round(meta.percent * 0.15)) + '%';
  }});
  if (zipCancelled) return;
  $('zipModal').classList.remove('open');
  const stamp = new Date().toISOString().slice(0, 10);
  const tag = includeDb ? 'DrugBoxes_And_Catalog' : 'DrugBoxes_Only';
  triggerDownload(`MedLink_${{tag}}_${{list.length}}_${{stamp}}.zip`, blob, 'application/zip');
}}

function buildEdaCsvText(mode) {{
  const allRows = window.EDA_ROWS || [];
  const rows = mode === 'human_mkt' ? allRows.filter(r => r[6] === 0 && r[7] === 1) : (mode === 'active' ? allRows.filter(r => r[7] !== 0) : allRows);
  const cats = (window.EDA_META && window.EDA_META.categories) || [];
  const hdr = ['Trade_Name','Arabic_Name','Active_Ingredients','Dosage_Form','Strength','Price_EGP','Category','Market_Status','Company','Image_URL'].join(',');
  const lines = rows.map(r => [
    r[0], r[1], r[2], r[3], r[4], r[5] ?? '',
    (cats[r[6]] && cats[r[6]].ar) || EDA_CAT_FALLBACK[r[6]] || '',
    r[7] === 1 ? 'Marketed' : (r[7] === 2 ? 'Market_Available' : 'Archived_NotMarketed'),
    r[8], r[9] || ''
  ].map(csvCell).join(','));
  return '\\uFEFF' + [hdr, ...lines].join('\\r\\n');
}}

function buildOtcCsvText() {{
  const rows = window.OTC_ROWS || [];
  const cats = (window.OTC_META && window.OTC_META.categories) || [];
  const hdr = ['Product_ID','Name_AR','Name_EN','Active_Ingredient','Price_EGP','Old_Price_EGP','Category','Subcategory','Company','Barcode','Image_URL','Uses','Pharmacology'].join(',');
  const lines = rows.map(r => [r[0],r[1],r[2],r[3],r[4]??'',r[5]??'',cats[r[6]]?cats[r[6]].ar:'',r[7],r[8],r[9],r[10],r[11],r[12]].map(csvCell).join(','));
  return '\\uFEFF' + [hdr, ...lines].join('\\r\\n');
}}

async function dlUltimateMasterZip(mode) {{
  if (typeof JSZip === 'undefined') {{ toast('مكتبة ضغط ZIP تحتاج اتصالاً بالإنترنت'); return; }}
  zipCancelled = false;
  $('zipModal').classList.add('open');
  $('zipBar').style.width = '2%';
  const zip = new JSZip();
  const stamp = new Date().toISOString().slice(0, 10);
  const recs = buildExportRecords('combined');
  const boxes = collectUniqueLocalDrugBoxes();
  const needRxImgs = (mode === 'everything' || mode === 'all_images');
  const needBoxImgs = (mode === 'everything' || mode === 'all_images');
  const needDbs = (mode === 'everything' || mode === 'all_dbs');

  if (needDbs) {{
    $('zipStatus').textContent = 'جاري تجهيز كل قواعد البيانات (الروشتات + EDA + OTC)...';
    $('zipSub').textContent = 'توليد Excel CSV + JSONL + JSON + Qwen-VL + SQLite...';
    zip.file('Databases/Prescriptions_All_2828.csv', buildCsvText(recs));
    zip.file('Databases/Prescriptions_All_2828.jsonl', recs.map(r => JSON.stringify(r)).join('\\n'));
    zip.file('Databases/Prescriptions_All_2828.json', JSON.stringify(recs, null, 2));
    zip.file('Databases/Prescriptions_QwenVL_2828.jsonl', buildQwenJsonl(recs));
    zip.file('Databases/Prescriptions_All_2828.sql', buildSqlDump(recs));
    zip.file('Databases/EDA_Full_82795.csv', buildEdaCsvText('all'));
    zip.file('Databases/EDA_Active_Market_18655.csv', buildEdaCsvText('active'));
    zip.file('Databases/EDA_Human_Marketed_8649.csv', buildEdaCsvText('human_mkt'));
    if (window.OTC_ROWS && window.OTC_ROWS.length) {{
      zip.file('Databases/OTC_Clean_Catalog_35607.csv', buildOtcCsvText());
    }}
    zip.file('README_MEDLINK_BUNDLE.txt',
      `MedLink AI Complete Dataset Bundle (${{stamp}})\\r\\n` +
      `- Mode: ${{mode}}\\r\\n` +
      `- Prescriptions: ${{recs.length}} (SehaCom + Telegram + HuggingFace)\\r\\n` +
      `- EDA Full: ${{(window.EDA_ROWS||[]).length}} | Active Market: 18,655 | Human Marketed: 8,649\\r\\n` +
      `- Clean OTC Catalog: ${{(window.OTC_ROWS||[]).length}} products\\r\\n` +
      `- Local Drug Box Images: ${{boxes.length}}\\r\\n`
    );
    $('zipBar').style.width = (needRxImgs ? '12%' : '70%');
  }}

  const totalImgs = (needRxImgs ? recs.length : 0) + (needBoxImgs ? boxes.length : 0);
  if (totalImgs > 0) {{
    let done = 0, failed = 0, bytesLoaded = 0;
    const CONC = 16;
    if (needRxImgs) {{
      $('zipStatus').textContent = `جاري تجميع صور الروشتات (${{recs.length.toLocaleString()}} صورة)...`;
      for (let i = 0; i < recs.length; i += CONC) {{
        if (zipCancelled) return;
        const chunk = recs.slice(i, i + CONC);
        await Promise.all(chunk.map(async r => {{
          try {{
            const resp = await fetch(r.web_img_url);
            if (!resp.ok) throw new Error('HTTP ' + resp.status);
            const buf = await resp.arrayBuffer();
            bytesLoaded += buf.byteLength;
            zip.file(r.image_rel_path, buf, {{ binary: true }});
          }} catch (e) {{ failed++; }}
          finally {{ done++; }}
        }}));
        $('zipBar').style.width = (12 + Math.round((done / totalImgs) * 73)) + '%';
        $('zipSub').textContent = `${{done.toLocaleString()}} / ${{totalImgs.toLocaleString()}} صورة (${{fmtBytes(bytesLoaded)}}${{failed ? ' • فشل: ' + failed : ''}})`;
      }}
    }}
    if (needBoxImgs && !zipCancelled) {{
      $('zipStatus').textContent = `جاري تجميع صور علب الأدوية (${{boxes.length.toLocaleString()}} صورة)...`;
      for (let i = 0; i < boxes.length; i += CONC) {{
        if (zipCancelled) return;
        const chunk = boxes.slice(i, i + CONC);
        await Promise.all(chunk.map(async ([fn, url]) => {{
          try {{
            const resp = await fetch(url);
            if (!resp.ok) throw new Error('HTTP ' + resp.status);
            const buf = await resp.arrayBuffer();
            bytesLoaded += buf.byteLength;
            zip.file('images/DrugBoxes/' + fn, buf, {{ binary: true }});
          }} catch (e) {{ failed++; }}
          finally {{ done++; }}
        }}));
        $('zipBar').style.width = (12 + Math.round((done / totalImgs) * 73)) + '%';
        $('zipSub').textContent = `${{done.toLocaleString()}} / ${{totalImgs.toLocaleString()}} صورة (${{fmtBytes(bytesLoaded)}}${{failed ? ' • فشل: ' + failed : ''}})`;
      }}
    }}
  }}
  if (zipCancelled) return;
  $('zipStatus').textContent = 'جاري إنشاء ملف ZIP الشامل النهائي...';
  const blob = await zip.generateAsync({{ type: 'blob', compression: needRxImgs ? 'STORE' : 'DEFLATE' }}, meta => {{
    $('zipBar').style.width = (85 + Math.round(meta.percent * 0.15)) + '%';
  }});
  if (zipCancelled) return;
  $('zipModal').classList.remove('open');
  const fnameMap = {{
    everything: `MedLink_COMPLETE_EVERYTHING_${{stamp}}.zip`,
    all_images: `MedLink_ALL_IMAGES_5328_${{stamp}}.zip`,
    all_dbs: `MedLink_ALL_DATABASES_${{stamp}}.zip`,
  }};
  triggerDownload(fnameMap[mode] || `MedLink_Bundle_${{stamp}}.zip`, blob, 'application/zip');
}}

function dlDrugBoxLinksCsv() {{
  const rows = (window.OTC_ROWS || []).filter(r => r[10]);
  if (!rows.length) {{ toast('جاري تحميل كتالوج OTC — حاول بعد ثانيتين'); return; }}
  const cats = (window.OTC_META && window.OTC_META.categories) || [];
  const stamp = new Date().toISOString().slice(0, 10);
  const hdr = ['Product_ID','Name_AR','Name_EN','Price_EGP','Category','Barcode','Image_URL'].join(',');
  const lines = rows.map(r => [r[0],r[1],r[2],r[4]??'',cats[r[6]]?cats[r[6]].ar:'',r[9],r[10]].map(csvCell).join(','));
  triggerDownload(`medlink_drug_box_images_30k_${{stamp}}.csv`, '\\uFEFF' + [hdr, ...lines].join('\\r\\n'), 'text/csv;charset=utf-8');
}}

/* ==================== PASSWORD-PROTECTED DOWNLOAD CENTER ==================== */
function togglePwVis() {{
  const inp = $('pwInput');
  const isPw = inp.type === 'password';
  inp.type = isPw ? 'text' : 'password';
  $('pwEyeIco').className = isPw ? 'fa-regular fa-eye-slash' : 'fa-regular fa-eye';
}}
function checkPassword() {{
  const val = $('pwInput').value;
  if (sha256Hex(val) === ADMIN_HASH) {{
    portalUnlocked = true;
    $('pwInput').value = '';
    $('pwErr').textContent = '';
    $('dlLock').classList.add('hidden');
    $('dlPortal').classList.remove('hidden');
    renderDownloadCenter();
    toast('مرحبًا بك في مركز التحميل');
  }} else {{
    $('pwErr').innerHTML = '<i class="fa-solid fa-triangle-exclamation"></i> كلمة المرور غير صحيحة — حاول مرة أخرى';
  }}
}}
function lockPortal() {{
  portalUnlocked = false;
  $('dlPortal').classList.add('hidden');
  $('dlLock').classList.remove('hidden');
  toast('تم قفل مركز التحميل');
}}

let dlYpMode = 'all';   // 'all' | 'Done' | 'Review'
let dlEdaMode = 'all';  // 'all' | 'active' | 'human_mkt'
let dlCurMode = 'clean_final'; // 'clean_final' | 'curation_ready' | 'curation_unclear' | 'curation_archived' | 'curation_pending' | 'combined'
let zipCancelled = false;

function setDlCurMode(m) {{
  dlCurMode = m;
  const map = {{
    clean_final: 'dlCurClean',
    curation_ready: 'dlCurReady',
    curation_unclear: 'dlCurUnclear',
    curation_archived: 'dlCurArch',
    curation_pending: 'dlCurPend',
    combined: 'dlCurAll',
  }};
  Object.entries(map).forEach(([k, id]) => {{
    if ($(id)) $(id).classList.toggle('active', k === m);
  }});
  renderDownloadCenter();
}}

function getYpScope() {{
  return dlYpMode === 'all' ? 'yopharma' : ('yopharma_' + dlYpMode.toLowerCase());
}}
function setDlYpMode(m) {{
  dlYpMode = m;
  $('ypStAll').classList.toggle('active', m === 'all');
  $('ypStDone').classList.toggle('active', m === 'Done');
  $('ypStRev').classList.toggle('active', m === 'Review');
  renderDownloadCenter();
}}
function setDlEdaMode(m) {{
  dlEdaMode = m;
  $('edaDlAll').classList.toggle('active', m === 'all');
  if ($('edaDlActive')) $('edaDlActive').classList.toggle('active', m === 'active');
  $('edaDlHuman').classList.toggle('active', m === 'human_mkt');
  renderDownloadCenter();
}}
function fmtBytes(b) {{
  if (b >= 1048576) return (b / 1048576).toFixed(1) + ' MB';
  return Math.max(1, Math.round(b / 1024)) + ' KB';
}}
function estImgMB(recs) {{
  let mb = 0;
  recs.forEach(r => {{
    if (r.source === 'sehacom_ground_truth') mb += 0.0311;
    else if (r.source === 'huggingface_rosheta') mb += 0.0359;
    else mb += 0.0869;
  }});
  return mb;
}}

function renderDownloadCenter() {{
  const scItems = window.SEHACOM_ITEMS || [];
  const ypItems = window.YOPHARMA_ITEMS || [];
  const hfItems = window.HF_ITEMS || [];
  const edaRows = window.EDA_ROWS || [];
  const scEd = Object.keys(editsStore.sehacom || {{}}).length;
  const ypEd = Object.keys(editsStore.yopharma || {{}}).length;
  const hfEd = Object.keys(editsStore.huggingface || {{}}).length;
  const ypDoneCnt = ypItems.filter(x => x.st === 'Done').length;
  const ypRevCnt = ypItems.length - ypDoneCnt;

  $('ypStDone').textContent = `دقيقة فقط (${{ypDoneCnt}})`;
  $('ypStRev').textContent = `للمراجعة (${{ypRevCnt}})`;

  const scRecs = buildExportRecords('sehacom');
  const ypRecs = buildExportRecords(getYpScope());
  const hfRecs = buildExportRecords('huggingface');
  const cbRecs = buildExportRecords('combined');
  const edRecs = buildExportRecords('edited_only');
  const curSelRecs = buildExportRecords(dlCurMode);
  const curCleanRecs = buildExportRecords('clean_final');
  const curReadyRecs = buildExportRecords('curation_ready');
  const curUnclearRecs = buildExportRecords('curation_unclear');
  const curArchRecs = buildExportRecords('curation_archived');
  const curPendRecs = buildExportRecords('curation_pending');
  const scDrugs = scRecs.reduce((s, r) => s + r.medications_count, 0);
  const ypDrugs = ypRecs.reduce((s, r) => s + r.medications_count, 0);
  const hfDrugs = hfRecs.reduce((s, r) => s + r.medications_count, 0);
  const cbDrugs = cbRecs.reduce((s, r) => s + r.medications_count, 0);
  const totalImgsMB = estImgMB(cbRecs);

  if ($('dlCurClean')) $('dlCurClean').textContent = `🏆 النهائية النظيفة (${{curCleanRecs.length.toLocaleString()}})`;
  if ($('dlCurReady')) $('dlCurReady').textContent = `✅ جاهزة (${{curReadyRecs.length}})`;
  if ($('dlCurUnclear')) $('dlCurUnclear').textContent = `⚠️ غير واضحة (${{curUnclearRecs.length}})`;
  if ($('dlCurArch')) $('dlCurArch').textContent = `📦 مؤرشفة (${{curArchRecs.length}})`;
  if ($('dlCurPend')) $('dlCurPend').textContent = `⏳ قيد الفرز (${{curPendRecs.length.toLocaleString()}})`;
  if ($('dlCurAll')) $('dlCurAll').textContent = `📚 الكل (${{cbRecs.length.toLocaleString()}})`;

  const curSelImgMB = estImgMB(curSelRecs);
  const curSelJsonBytes = new Blob([JSON.stringify(curSelRecs)]).size;
  const curSelDrugs = curSelRecs.reduce((s, r) => s + r.medications_count, 0);
  if ($('metaCurationDl')) {{
    $('metaCurationDl').innerHTML = `
      <span class="dl-chip"><i class="fa-regular fa-images"></i> ${{curSelRecs.length.toLocaleString()}} روشتة • ${{curSelDrugs.toLocaleString()}} صنف</span>
      <span class="dl-chip sz"><i class="fa-solid fa-hard-drive"></i> الصور: ~${{curSelImgMB.toFixed(1)}} MB | النص: ${{fmtBytes(curSelJsonBytes)}}</span>
      <span class="dl-chip fmt">✅ ${{curReadyRecs.length}} جاهزة • ⚠️ ${{curUnclearRecs.length}} غير واضحة • 📦 ${{curArchRecs.length}} مؤرشفة</span>`;
  }}
  if ($('btnZipCurFull')) $('btnZipCurFull').innerHTML = `<i class="fa-solid fa-box-open"></i> صور + Excel + DB (~${{(curSelImgMB + curSelJsonBytes/1048576).toFixed(1)}} MB)`;
  if ($('btnZipCurImg')) $('btnZipCurImg').innerHTML = `<i class="fa-regular fa-images"></i> صور فقط ZIP (~${{curSelImgMB.toFixed(1)}} MB)`;

  $('dlKpis').innerHTML = `
    <div class="dl-kpi" style="border-top-color:#0D9488;"><div class="lbl">صحة كوم + تليجرام</div><div class="val">${{scItems.length + ypItems.length}}</div><div class="sub">صحة كوم: ${{scItems.length}} | تليجرام: ${{ypItems.length}}</div></div>
    <div class="dl-kpi" style="border-top-color:#D97706;"><div class="lbl">روشتات Hugging Face</div><div class="val">${{hfItems.length.toLocaleString()}}</div><div class="sub">71.3 MB صور WebP • مُعدّلة: ${{hfEd}}</div></div>
    <div class="dl-kpi" style="border-top-color:#7C3AED;"><div class="lbl">إجمالي الداتا المجمّعة</div><div class="val">${{cbRecs.length.toLocaleString()}}</div><div class="sub">${{cbDrugs.toLocaleString()}} صنف • ~${{totalImgsMB.toFixed(1)}} MB صور</div></div>
    <div class="dl-kpi" style="border-top-color:#2563EB;"><div class="lbl">المزامنة والسجل</div><div class="val">${{auditLog.length}}</div><div class="sub">${{syncModeLabel}}</div></div>`;

  $('heroMetaChips').innerHTML = `
    <span class="dl-chip"><i class="fa-regular fa-images"></i> ${{cbRecs.length.toLocaleString()}} صورة (~${{totalImgsMB.toFixed(1)}} MB)</span>
    <span class="dl-chip"><i class="fa-solid fa-pills"></i> ${{cbDrugs.toLocaleString()}} صنف دوائي</span>
    <span class="dl-chip"><i class="fa-solid fa-database"></i> SQLite .sql + JSONL + JSON + CSV + Qwen-VL</span>
    <span class="dl-chip"><i class="fa-solid fa-user-check"></i> ${{scEd + ypEd + hfEd}} روشتة معدّلة مدمجة</span>`;

  const scJsonBytes = new Blob([JSON.stringify(scRecs)]).size;
  $('metaSehacom').innerHTML = `
    <span class="dl-chip"><i class="fa-regular fa-images"></i> ${{scRecs.length}} صورة • ${{scDrugs.toLocaleString()}} دواء</span>
    <span class="dl-chip sz"><i class="fa-solid fa-hard-drive"></i> الصور: 16.8 MB | النص: ${{fmtBytes(scJsonBytes)}}</span>
    <span class="dl-chip fmt">ZIP • JSONL • JSON • CSV • SQL</span>`;

  const ypImgEst = estImgMB(ypRecs);
  const ypJsonBytes = new Blob([JSON.stringify(ypRecs)]).size;
  $('metaYopharma').innerHTML = `
    <span class="dl-chip"><i class="fa-regular fa-images"></i> ${{ypRecs.length}} صورة • ${{ypDrugs.toLocaleString()}} دواء</span>
    <span class="dl-chip sz"><i class="fa-solid fa-hard-drive"></i> الصور: ~${{ypImgEst.toFixed(1)}} MB | النص: ${{fmtBytes(ypJsonBytes)}}</span>
    <span class="dl-chip fmt">ZIP • JSONL • JSON • CSV • SQL</span>`;
  $('btnZipYp').innerHTML = `<i class="fa-solid fa-box-open"></i> كامل (صور + Excel + DB • ~${{(ypImgEst + ypJsonBytes/1048576).toFixed(1)}} MB)`;
  if ($('btnZipYpImg')) $('btnZipYpImg').innerHTML = `<i class="fa-regular fa-images"></i> صور فقط ZIP (~${{ypImgEst.toFixed(1)}} MB)`;

  const hfJsonBytes = new Blob([JSON.stringify(hfRecs)]).size;
  $('metaHf').innerHTML = `
    <span class="dl-chip"><i class="fa-regular fa-images"></i> ${{hfRecs.length.toLocaleString()}} صورة • ${{hfDrugs.toLocaleString()}} دواء</span>
    <span class="dl-chip sz"><i class="fa-solid fa-hard-drive"></i> الصور: 71.3 MB | النص: ${{fmtBytes(hfJsonBytes)}}</span>
    <span class="dl-chip fmt">ZIP • JSONL • JSON • CSV • SQL</span>`;

  const cbJsonBytes = new Blob([JSON.stringify(cbRecs)]).size;
  $('metaCombined').innerHTML = `
    <span class="dl-chip"><i class="fa-solid fa-layer-group"></i> ${{cbRecs.length.toLocaleString()}} روشتة • ${{cbDrugs.toLocaleString()}} دواء</span>
    <span class="dl-chip sz"><i class="fa-solid fa-hard-drive"></i> حجم البيانات النصية: ${{fmtBytes(cbJsonBytes)}}</span>
    <span class="dl-chip fmt">Qwen-VL • JSONL • JSON • CSV • SQL</span>`;

  const edImgEst = estImgMB(edRecs);
  $('metaEdited').innerHTML = `
    <span class="dl-chip"><i class="fa-solid fa-user-check"></i> ${{edRecs.length}} روشتة مُعدّلة</span>
    <span class="dl-chip sz"><i class="fa-solid fa-hard-drive"></i> الحجم التقديري بالصور: ~${{edImgEst.toFixed(1)}} MB</span>
    <span class="dl-chip fmt">ZIP • JSONL • CSV • SQL</span>`;
  if ($('btnZipEdFull')) $('btnZipEdFull').innerHTML = `<i class="fa-solid fa-file-zipper"></i> صور + داتا ZIP (~${{edImgEst.toFixed(1)}} MB)`;
  if ($('btnZipEdImg')) $('btnZipEdImg').innerHTML = `<i class="fa-regular fa-images"></i> صور فقط ZIP (~${{edImgEst.toFixed(1)}} MB)`;

  const edaActiveCnt = edaRows.filter(r => r[7] !== 0).length;
  const edaHumanCnt = edaRows.filter(r => r[6] === 0 && r[7] === 1).length;
  const edaCntShow = dlEdaMode === 'all' ? edaRows.length : (dlEdaMode === 'active' ? edaActiveCnt : edaHumanCnt);
  const edaSz = dlEdaMode === 'all'
    ? {{ csv: '~14.5 MB', json: '~24 MB', sql: '~18 MB' }}
    : (dlEdaMode === 'active'
      ? {{ csv: '~4.5 MB', json: '~7.8 MB', sql: '~5.6 MB' }}
      : {{ csv: '~1.9 MB', json: '~3.1 MB', sql: '~2.4 MB' }});
  $('metaEda').innerHTML = `
    <span class="dl-chip"><i class="fa-solid fa-pills"></i> ${{edaCntShow.toLocaleString()}} مستحضر</span>
    <span class="dl-chip sz"><i class="fa-solid fa-hard-drive"></i> CSV ${{edaSz.csv}} • JSON ${{edaSz.json}} • SQL ${{edaSz.sql}}</span>`;
  if ($('btnEdaCsv')) $('btnEdaCsv').innerHTML = `<i class="fa-solid fa-file-excel"></i> Excel CSV (${{edaSz.csv}})`;
  if ($('btnEdaJson')) $('btnEdaJson').innerHTML = `<i class="fa-solid fa-code"></i> JSON (${{edaSz.json}})`;
  if ($('btnEdaSql')) $('btnEdaSql').innerHTML = `<i class="fa-solid fa-database"></i> SQLite .sql (${{edaSz.sql}})`;

  const auditBytes = new Blob([JSON.stringify({{ edits: editsStore, audit_log: auditLog }})]).size;
  $('metaAudit').innerHTML = `
    <span class="dl-chip"><i class="fa-solid fa-list-check"></i> ${{auditLog.length}} عملية مسجلة</span>
    <span class="dl-chip sz"><i class="fa-solid fa-hard-drive"></i> ${{fmtBytes(auditBytes)}}</span>`;

  const otcMetaEl = $('metaOtc');
  if (otcMetaEl) {{
    const oTot = (window.OTC_META && window.OTC_META.total) || 35607;
    const oImg = (window.OTC_META && window.OTC_META.with_images) || 30737;
    otcMetaEl.innerHTML = `
      <span class="dl-chip"><i class="fa-solid fa-store"></i> ${{oTot.toLocaleString()}} منتج نظيف • ${{oImg.toLocaleString()}} صورة (86.3%)</span>
      <span class="dl-chip sz"><i class="fa-solid fa-hard-drive"></i> CSV ~11 MB • JSON ~20 MB • SQL ~14 MB</span>`;
  }}
  const boxMetaEl = $('metaDrugBoxes');
  if (boxMetaEl) {{
    const bxCnt = collectUniqueLocalDrugBoxes().length;
    boxMetaEl.innerHTML = `
      <span class="dl-chip"><i class="fa-regular fa-images"></i> ${{bxCnt.toLocaleString()}} صورة محلية + 30,737 بالكتالوج</span>
      <span class="dl-chip sz"><i class="fa-solid fa-hard-drive"></i> ZIP المحلي: ~37.2 MB</span>`;
  }}

  $('auditLogWrap').innerHTML = auditLog.length
    ? auditLog.slice(0, 80).map(a => `
        <div style="display:flex;justify-content:space-between;gap:10px;padding:8px 10px;border-bottom:1px solid var(--border);font-size:13px;flex-wrap:wrap;">
          <div><span class="clbl clbl-edited">${{a.source === 'sehacom' ? 'صحة كوم' : (a.source === 'huggingface' ? 'Hugging Face' : 'تليجرام')}}</span> <b>${{esc(a.rx_id)}}</b> — ${{esc(a.summary)}}</div>
          <small style="color:var(--muted);direction:ltr;">${{esc((a.timestamp||'').replace('T',' '))}}</small>
        </div>`).join('')
    : '<div style="text-align:center;padding:24px;color:var(--muted);font-weight:700;">لا توجد تعديلات مسجلة بعد</div>';
}}

function triggerDownload(filename, content, mime) {{
  const blob = content instanceof Blob ? content : new Blob([content], {{ type: mime }});
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url; a.download = filename;
  document.body.appendChild(a); a.click(); a.remove();
  setTimeout(() => URL.revokeObjectURL(url), 2500);
  toast(`تم بدء تحميل: ${{filename}}`);
}}

function buildExportRecords(scope) {{
  const out = [];
  const pushSource = (srcName, list, statusFilter) => {{
    (list || []).forEach(it => {{
      if (statusFilter && it.st !== statusFilter) return;
      const ed = isItemEdited(srcName, it.id);
      const cur = getRxCuration(srcName, it.id);
      if (scope === 'edited_only' && !ed) return;
      if (scope === 'clean_final' && cur.status === 'archived') return;
      if (scope === 'curation_ready' && cur.status !== 'ready') return;
      if (scope === 'curation_unclear' && cur.status !== 'unclear') return;
      if (scope === 'curation_archived' && cur.status !== 'archived') return;
      if (scope === 'curation_pending' && cur.status !== 'pending') return;
      const meds = getEffectiveMeds(srcName, it);
      const fname = (it.img || '').split('/').pop();
      const unifiedRel = srcName === 'sehacom' ? `images/SehaCom/${{fname}}` : (srcName === 'huggingface' ? `images/HuggingFace/${{fname}}` : `images/YoPharma/${{fname}}`);
      const srcTag = srcName === 'sehacom' ? 'sehacom_ground_truth' : (srcName === 'huggingface' ? 'huggingface_rosheta' : 'telegram_yopharma');
      out.push({{
        source: srcTag,
        rx_id: it.id,
        status: it.st || 'GroundTruth',
        curation_status: cur.status,
        curation_note: cur.note || '',
        image_file: fname,
        image_rel_path: unifiedRel,
        web_img_url: it.img,
        specialty: it.sp || '',
        image_quality: it.q || '',
        confidence_pct: it.cf ?? null,
        edited_by_pharmacist: ed,
        edited_at: ed ? (editsStore[srcName][it.id].updated_at || '') : '',
        original_raw_untouched: it.raw || '',
        medications_count: meds.length,
        medications: meds.map(m => ({{
          name: m.n || '',
          strength: m.s || '',
          form: m.f || '',
          frequency_ar: m.fa || '',
          active_ingredient: m.ac || '',
          eda_status: m.st || '',
          eda_trade_name: m.tn || '',
          eda_price_egp: m.pr ?? null
        }}))
      }});
    }});
  }};
  const ALL_CUR_SCOPES = ['combined', 'edited_only', 'clean_final', 'curation_ready', 'curation_unclear', 'curation_archived', 'curation_pending'];
  if (scope === 'sehacom' || ALL_CUR_SCOPES.includes(scope)) pushSource('sehacom', window.SEHACOM_ITEMS, null);
  if (scope === 'yopharma' || ALL_CUR_SCOPES.includes(scope)) pushSource('yopharma', window.YOPHARMA_ITEMS, null);
  if (scope === 'huggingface' || ALL_CUR_SCOPES.includes(scope)) pushSource('huggingface', window.HF_ITEMS, null);
  if (scope === 'yopharma_done') pushSource('yopharma', window.YOPHARMA_ITEMS, 'Done');
  if (scope === 'yopharma_review') pushSource('yopharma', window.YOPHARMA_ITEMS, 'Review');
  return out;
}}

function csvCell(v) {{
  const s = String(v == null ? '' : v).replace(/"/g, '""');
  return `"${{s}}"`;
}}
function sqlStr(v) {{
  if (v == null) return 'NULL';
  return "'" + String(v).replace(/'/g, "''") + "'";
}}

function buildCsvText(recs) {{
  const header = ['Source','Rx_ID','Status','Curation_Status','Curation_Note','Image_Path','Specialty','Edited_By_Pharmacist','Meds_Count','Medications_Text','EDA_Matched_Names','Original_Raw'].join(',');
  const lines = recs.map(r => [
    r.source, r.rx_id, r.status, r.curation_status || 'pending', r.curation_note || '', r.image_rel_path, r.specialty, r.edited_by_pharmacist ? 'Yes' : 'No',
    r.medications_count,
    r.medications.map(m => `${{m.name}} ${{m.strength}} (${{m.form}})${{m.frequency_ar ? ' - ' + m.frequency_ar : ''}}`.trim()).join(' | '),
    r.medications.map(m => `${{m.eda_trade_name || m.name}} [${{m.eda_status || 'unmatched'}}]`).join(' | '),
    r.original_raw_untouched
  ].map(csvCell).join(','));
  return '\\uFEFF' + [header, ...lines].join('\\r\\n');
}}

function buildQwenJsonl(recs) {{
  return recs.map(r => JSON.stringify({{
    id: r.rx_id,
    source: r.source,
    images: [r.image_rel_path],
    messages: [
      {{ role: 'user', content: '<image>\\nاقرأ الروشتة الطبية المصرية واستخرج الأدوية والتركيزات والأشكال الدوائية والجرعات بدقة في صيغة JSON.' }},
      {{ role: 'assistant', content: JSON.stringify({{ specialty: r.specialty, medications: r.medications }}, null, 0) }}
    ]
  }})).join('\\n') + '\\n';
}}

function buildSqlDump(recs) {{
  const lines = [
    '-- MedLink AI Prescriptions SQLite Database Dump',
    `-- Generated: ${{new Date().toISOString()}} | Records: ${{recs.length}}`,
    'PRAGMA foreign_keys=OFF;',
    'BEGIN TRANSACTION;',
    'CREATE TABLE IF NOT EXISTS prescriptions (rx_id TEXT PRIMARY KEY, source TEXT, status TEXT, image_rel_path TEXT, specialty TEXT, image_quality TEXT, confidence_pct REAL, edited_by_pharmacist INTEGER, edited_at TEXT, medications_count INTEGER, original_raw_untouched TEXT, medications_json TEXT);',
    'CREATE TABLE IF NOT EXISTS medications (id INTEGER PRIMARY KEY AUTOINCREMENT, rx_id TEXT, name TEXT, strength TEXT, form TEXT, frequency_ar TEXT, active_ingredient TEXT, eda_status TEXT, eda_trade_name TEXT, eda_price_egp REAL);',
    'CREATE TABLE IF NOT EXISTS edit_audit_log (id INTEGER PRIMARY KEY AUTOINCREMENT, timestamp TEXT, source TEXT, rx_id TEXT, action TEXT, summary TEXT);',
  ];
  recs.forEach(r => {{
    lines.push(`INSERT OR REPLACE INTO prescriptions VALUES (${{sqlStr(r.rx_id)}},${{sqlStr(r.source)}},${{sqlStr(r.status)}},${{sqlStr(r.image_rel_path)}},${{sqlStr(r.specialty)}},${{sqlStr(r.image_quality)}},${{r.confidence_pct == null ? 'NULL' : Number(r.confidence_pct)}},${{r.edited_by_pharmacist ? 1 : 0}},${{sqlStr(r.edited_at)}},${{r.medications_count}},${{sqlStr(r.original_raw_untouched)}},${{sqlStr(JSON.stringify(r.medications))}});`);
    r.medications.forEach(m => {{
      lines.push(`INSERT INTO medications (rx_id,name,strength,form,frequency_ar,active_ingredient,eda_status,eda_trade_name,eda_price_egp) VALUES (${{sqlStr(r.rx_id)}},${{sqlStr(m.name)}},${{sqlStr(m.strength)}},${{sqlStr(m.form)}},${{sqlStr(m.frequency_ar)}},${{sqlStr(m.active_ingredient)}},${{sqlStr(m.eda_status)}},${{sqlStr(m.eda_trade_name)}},${{m.eda_price_egp == null ? 'NULL' : Number(m.eda_price_egp)}});`);
    }});
  }});
  (auditLog || []).forEach(a => {{
    lines.push(`INSERT INTO edit_audit_log (timestamp,source,rx_id,action,summary) VALUES (${{sqlStr(a.timestamp)}},${{sqlStr(a.source)}},${{sqlStr(a.rx_id)}},${{sqlStr(a.action)}},${{sqlStr(a.summary)}});`);
  }});
  lines.push('COMMIT;');
  return lines.join('\\n') + '\\n';
}}

function dlDataset(scope, fmt) {{
  const recs = buildExportRecords(scope);
  if (!recs.length) {{ toast('لا توجد بيانات متاحة لهذا الاختيار'); return; }}
  const stamp = new Date().toISOString().slice(0, 10);
  const cleanRecs = recs.map(({{ web_img_url, ...rest }}) => rest);
  if (fmt === 'jsonl') {{
    triggerDownload(`medlink_${{scope}}_${{stamp}}.jsonl`, cleanRecs.map(r => JSON.stringify(r)).join('\\n') + '\\n', 'application/x-ndjson;charset=utf-8');
  }} else if (fmt === 'json') {{
    triggerDownload(`medlink_${{scope}}_${{stamp}}.json`, JSON.stringify(cleanRecs, null, 2), 'application/json;charset=utf-8');
  }} else if (fmt === 'csv') {{
    triggerDownload(`medlink_${{scope}}_${{stamp}}.csv`, buildCsvText(cleanRecs), 'text/csv;charset=utf-8');
  }} else if (fmt === 'qwen') {{
    triggerDownload(`medlink_${{scope}}_qwen_vl_${{stamp}}.jsonl`, buildQwenJsonl(cleanRecs), 'application/x-ndjson;charset=utf-8');
  }} else if (fmt === 'sql') {{
    triggerDownload(`medlink_${{scope}}_sqlite_${{stamp}}.sql`, buildSqlDump(cleanRecs), 'application/sql;charset=utf-8');
  }}
}}

function cancelZipPack() {{
  zipCancelled = true;
  $('zipModal').classList.remove('open');
  toast('تم إلغاء تجهيز الـ ZIP');
}}

async function dlZipBundle(scope, imagesOnly) {{
  if (typeof JSZip === 'undefined') {{
    toast('مكتبة ضغط ZIP تحتاج اتصالاً بالإنترنت — يمكنك تحميل JSONL/CSV/SQL أوفلاين فورًا');
    return;
  }}
  const recs = buildExportRecords(scope);
  if (!recs.length) {{ toast('لا توجد روشتات متاحة لهذا الاختيار'); return; }}

  zipCancelled = false;
  $('zipModal').classList.add('open');
  $('zipBar').style.width = '2%';
  $('zipStatus').textContent = imagesOnly
    ? `جاري تجميع ${{recs.length.toLocaleString()}} صورة فقط (ZIP)...`
    : `جاري تجميع ${{recs.length.toLocaleString()}} صورة + ملفات Excel وقاعدة البيانات...`;
  $('zipSub').textContent = `0 / ${{recs.length}} images`;

  const zip = new JSZip();
  const cleanRecs = recs.map(({{ web_img_url, ...rest }}) => rest);
  const stamp = new Date().toISOString().slice(0, 10);

  if (!imagesOnly) {{
    zip.file(`annotations/medlink_${{scope}}.jsonl`, cleanRecs.map(r => JSON.stringify(r)).join('\\n') + '\\n');
    zip.file(`annotations/medlink_${{scope}}.json`, JSON.stringify(cleanRecs, null, 2));
    zip.file(`annotations/medlink_${{scope}}_excel.csv`, buildCsvText(cleanRecs));
    zip.file(`annotations/medlink_${{scope}}_qwen_vl.jsonl`, buildQwenJsonl(cleanRecs));
    zip.file(`database/medlink_${{scope}}_sqlite.sql`, buildSqlDump(cleanRecs));
    zip.file('README.txt',
      `MedLink AI Dataset Bundle (${{scope}})\\nGenerated: ${{new Date().toISOString()}}\\nTotal Prescriptions: ${{recs.length}}\\n\\nStructure:\\n- images/SehaCom/, images/YoPharma/, images/HuggingFace/\\n- annotations/ (JSONL, JSON, CSV Excel UTF-8, Qwen-VL Chat JSONL)\\n- database/medlink_${{scope}}_sqlite.sql (Import via: sqlite3 medlink.db < medlink_${{scope}}_sqlite.sql)\\n`
    );
  }}

  // Fetch images in fast parallel batches of 12
  let done = 0, failed = 0, bytesLoaded = 0;
  const CONC = 12;
  for (let i = 0; i < recs.length; i += CONC) {{
    if (zipCancelled) return;
    const chunk = recs.slice(i, i + CONC);
    await Promise.all(chunk.map(async r => {{
      try {{
        const resp = await fetch(r.web_img_url);
        if (!resp.ok) throw new Error('HTTP ' + resp.status);
        const buf = await resp.arrayBuffer();
        bytesLoaded += buf.byteLength;
        zip.file(r.image_rel_path, buf, {{ binary: true }});
      }} catch (e) {{
        failed++;
      }} finally {{
        done++;
      }}
    }}));
    const p = Math.round((done / recs.length) * 85);
    $('zipBar').style.width = p + '%';
    $('zipSub').textContent = `${{done}} / ${{recs.length}} images (${{fmtBytes(bytesLoaded)}}${{failed ? ' • failed: ' + failed : ''}})`;
  }}

  if (zipCancelled) return;
  $('zipStatus').textContent = 'جاري إنشاء ملف الـ ZIP النهائي...';
  const blob = await zip.generateAsync({{ type: 'blob', compression: 'STORE' }}, meta => {{
    $('zipBar').style.width = (85 + Math.round(meta.percent * 0.15)) + '%';
  }});

  if (zipCancelled) return;
  $('zipModal').classList.remove('open');
  const suffix = imagesOnly ? 'ImagesOnly' : 'FullBundle';
  triggerDownload(`MedLink_${{scope}}_${{suffix}}_${{recs.length}}Rx_${{stamp}}.zip`, blob, 'application/zip');
}}

function dlEda(fmt) {{
  const allRows = window.EDA_ROWS || [];
  const rows = dlEdaMode === 'human_mkt'
    ? allRows.filter(r => r[6] === 0 && r[7] === 1)
    : (dlEdaMode === 'active' ? allRows.filter(r => r[7] !== 0) : allRows);
  const cats = (window.EDA_META && window.EDA_META.categories) || [];
  const stamp = new Date().toISOString().slice(0, 10);
  const tag = dlEdaMode === 'human_mkt' ? 'human_marketed_8649' : (dlEdaMode === 'active' ? 'active_market_18655' : 'all_82795');
  if (fmt === 'json') {{
    const objs = rows.map(r => ({{
      trade_name: r[0], arabic_name: r[1], active_ingredients: r[2], dosage_form: r[3],
      strength: r[4], price_egp: r[5], category: cats[r[6]] ? cats[r[6]].ar : '', marketed: r[7] === 1, company: r[8]
    }}));
    triggerDownload(`eda_egypt_${{tag}}_${{stamp}}.json`, JSON.stringify(objs), 'application/json;charset=utf-8');
  }} else if (fmt === 'sql') {{
    const lines = [
      `-- Egyptian Drug Authority (EDA) SQLite Dump (${{rows.length}} products)`,
      'BEGIN TRANSACTION;',
      'CREATE TABLE IF NOT EXISTS eda_drugs (id INTEGER PRIMARY KEY AUTOINCREMENT, trade_name TEXT, arabic_name TEXT, active_ingredients TEXT, dosage_form TEXT, strength TEXT, price_egp REAL, category TEXT, marketed INTEGER, company TEXT);'
    ];
    for (let i = 0; i < rows.length; i++) {{
      const r = rows[i];
      lines.push(`INSERT INTO eda_drugs (trade_name,arabic_name,active_ingredients,dosage_form,strength,price_egp,category,marketed,company) VALUES (${{sqlStr(r[0])}},${{sqlStr(r[1])}},${{sqlStr(r[2])}},${{sqlStr(r[3])}},${{sqlStr(r[4])}},${{r[5] == null ? 'NULL' : Number(r[5])}},${{sqlStr(cats[r[6]] ? cats[r[6]].ar : '')}},${{r[7] === 1 ? 1 : 0}},${{sqlStr(r[8])}});`);
    }}
    lines.push('COMMIT;');
    triggerDownload(`eda_egypt_${{tag}}_sqlite_${{stamp}}.sql`, lines.join('\\n') + '\\n', 'application/sql;charset=utf-8');
  }} else {{
    const hdr = ['Trade_Name','Arabic_Name','Active_Ingredients','Dosage_Form','Strength','Price_EGP','Category','Marketed','Company'].join(',');
    const lines = rows.map(r => [r[0], r[1], r[2], r[3], r[4], r[5] ?? '', cats[r[6]] ? cats[r[6]].ar : '', r[7] === 1 ? 'Yes' : 'No', r[8]].map(csvCell).join(','));
    triggerDownload(`eda_egypt_${{tag}}_${{stamp}}.csv`, '\\uFEFF' + [hdr, ...lines].join('\\r\\n'), 'text/csv;charset=utf-8');
  }}
}}

function exportAuditBackup() {{
  const stamp = new Date().toISOString().slice(0, 10);
  const payload = {{ exported_at: new Date().toISOString(), edits: editsStore, curation: curationStore, audit_log: auditLog }};
  triggerDownload(`medlink_pharmacist_edits_and_curation_${{stamp}}.json`, JSON.stringify(payload, null, 2), 'application/json;charset=utf-8');
}}

function importAuditBackup(ev) {{
  const file = ev.target.files && ev.target.files[0];
  if (!file) return;
  const rd = new FileReader();
  rd.onload = () => {{
    try {{
      const data = JSON.parse(rd.result);
      if (data.edits) {{
        Object.assign(editsStore.sehacom, data.edits.sehacom || {{}});
        Object.assign(editsStore.yopharma, data.edits.yopharma || {{}});
        Object.assign(editsStore.huggingface, data.edits.huggingface || {{}});
      }}
      if (data.curation) {{
        Object.assign(curationStore.sehacom, data.curation.sehacom || {{}});
        Object.assign(curationStore.yopharma, data.curation.yopharma || {{}});
        Object.assign(curationStore.huggingface, data.curation.huggingface || {{}});
      }}
      if (Array.isArray(data.audit_log)) auditLog = [...data.audit_log, ...auditLog].slice(0, 500);
      persistLocal();
      filterRx();
      renderDownloadCenter();
      toast('تم استيراد التعديلات وحالات الفرز ودمجها بنجاح');
    }} catch (e) {{
      toast('ملف JSON غير صالح');
    }}
  }};
  rd.readAsText(file, 'utf-8');
}}

/* Keyboard + Touch Swipe */
document.addEventListener('keydown', e => {{
  if (['INPUT', 'TEXTAREA'].includes(document.activeElement.tagName)) return;
  if ($('editModal').classList.contains('open') || $('confirmModal').classList.contains('open')) {{
    if (e.key === 'Escape') {{ closeEditModal(); closeConfirmModal(); }}
    return;
  }}
  if (tab === 'eda' || tab === 'downloads' || tab === 'otc' || rxMode !== 'focus') return;
  if (e.key === 'ArrowLeft') {{ e.preventDefault(); step(1); }}
  else if (e.key === 'ArrowRight') {{ e.preventDefault(); step(-1); }}
  else if (e.key === ' ') {{ e.preventDefault(); if (!quiz) toggleQuiz(); else reveal(); }}
  else if (e.key === 'Escape') closeLb();
}});

(function bindViewerPanAndSwipe() {{
  const box = $('imgBox');
  if (!box) return;
  let dragging = false, moved = false;
  let startX = 0, startY = 0, baseX = 0, baseY = 0;
  let swipeX = 0, swipeY = 0;

  // Mouse Drag-to-Pan (works when Hand Mode is ON or image is zoomed in!)
  box.addEventListener('mousedown', e => {{
    if (e.button !== 0) return;
    if (!(panMode || sc > 1.01)) return;
    e.preventDefault();
    dragging = true; moved = false;
    startX = e.clientX; startY = e.clientY;
    baseX = panX; baseY = panY;
    box.classList.add('panning');
  }});
  window.addEventListener('mousemove', e => {{
    if (!dragging) return;
    const dx = e.clientX - startX, dy = e.clientY - startY;
    if (Math.abs(dx) > 4 || Math.abs(dy) > 4) moved = true;
    panX = baseX + dx;
    panY = baseY + dy;
    applyTf();
  }});
  window.addEventListener('mouseup', () => {{
    if (!dragging) return;
    dragging = false;
    box.classList.remove('panning');
  }});

  // Click on image -> open Fullscreen ONLY when not dragging and not in Hand Mode
  $('rxImg').addEventListener('click', () => {{
    if (moved) {{ moved = false; return; }}
    if (!panMode && sc <= 1.01) openLb();
  }});

  // Touch: 1-finger Pan when Hand Mode ON or Zoomed; Swipe left/right to change Rx otherwise
  box.addEventListener('touchstart', e => {{
    if (e.touches.length !== 1) return;
    const t = e.touches[0];
    if (panMode || sc > 1.01) {{
      dragging = true; moved = false;
      startX = t.clientX; startY = t.clientY;
      baseX = panX; baseY = panY;
      box.classList.add('panning');
    }} else {{
      swipeX = t.clientX; swipeY = t.clientY;
    }}
  }}, {{ passive: true }});

  box.addEventListener('touchmove', e => {{
    if (!dragging || e.touches.length !== 1) return;
    e.preventDefault();
    const t = e.touches[0];
    const dx = t.clientX - startX, dy = t.clientY - startY;
    if (Math.abs(dx) > 4 || Math.abs(dy) > 4) moved = true;
    panX = baseX + dx;
    panY = baseY + dy;
    applyTf();
  }}, {{ passive: false }});

  box.addEventListener('touchend', e => {{
    if (dragging) {{
      dragging = false;
      box.classList.remove('panning');
      return;
    }}
    if (!swipeX || sc > 1.05 || panMode) return;
    const t = e.changedTouches[0];
    const dx = t.clientX - swipeX, dy = t.clientY - swipeY; swipeX = 0;
    if (Math.abs(dx) > 55 && Math.abs(dx) > Math.abs(dy) * 1.4) step(dx < 0 ? 1 : -1);
  }}, {{ passive: true }});
}})();

if (localStorage.getItem(LS_DARK) === '1') toggleTheme();
updateEditCounters();
filterRx();
initServerSync();
</script>
</body>
</html>
"""


if __name__ == "__main__":
    import json, re
    _eda_js = (OUT_DIR / "data" / "eda_master_data.js").read_text(encoding="utf-8")
    _m1 = re.search(r"window\.EDA_META\s*=\s*(\{.*?\});", _eda_js)
    _eda_tot = json.loads(_m1.group(1))["total"] if _m1 else 82795
    _otc_js = (OUT_DIR / "data" / "otc_store_data.js").read_text(encoding="utf-8")
    _m2 = re.search(r"window\.OTC_META\s*=\s*(\{.*?\});", _otc_js)
    _otc_tot = json.loads(_m2.group(1))["total"] if _m2 else 35607
    html_out = render_luxury_atlas_html(541, 299, _eda_tot, 1988, _otc_tot)
    (OUT_DIR / "index.html").write_text(html_out, encoding="utf-8")
    print(f"LUXURY_ATLAS_READY | eda_total={_eda_tot:,} | otc_total={_otc_tot:,} | size={round((OUT_DIR/'index.html').stat().st_size/1024, 1)} KB")

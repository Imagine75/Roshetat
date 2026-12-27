# MedLink Atlas — الأطلس الصيدلي المصري

Interactive responsive Egyptian Pharmacy Prescription Atlas & Pharmacist Review Tool.

## Features
- **541 SehaCom Prescriptions** + **215 Telegram / YoPharma Prescriptions** with live pharmacist editing tools (**Edit / Add / Delete / Revert**) and confirmation diff modal.
- **82,795 Egyptian Drug Authority (EDA)** official products with instant offline search by brand name (EN/AR), active ingredient (المثائل), dosage form, price, and marketing status.
- **Live Cloud Persistence via Supabase Postgres** (`rx_edits` + `edit_audit_log` with Row Level Security) while preserving `original_raw` untouched.
- **Password-Protected Download Center** to export updated datasets (`JSONL`, `JSON`, `CSV` UTF-8) and audit backups.
- **Mobile-first responsive design** (`320px` to Desktop) with dark/light mode and touch swipe navigation.

## Files
- `index.html` — Main web application
- `data/supabase_config.js` — Supabase Project URL & Publishable Key
- `supabase_schema.sql` — Postgres schema + RLS policies
- `server.py` — Optional local SQLite sync server (`python server.py`)

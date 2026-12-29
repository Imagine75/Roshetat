-- ============================================================================
-- MedLink Atlas — Applied Supabase Postgres Migration (`medlink-atlas`)
-- ============================================================================
create table if not exists public.rx_edits (
  source text not null check (source in ('sehacom', 'yopharma', 'huggingface')),
  rx_id text not null check (length(trim(rx_id)) > 0),
  meds_json jsonb not null,
  original_raw text not null default '',
  updated_at timestamptz not null default now(),
  primary key (source, rx_id)
);

create table if not exists public.edit_audit_log (
  id bigint generated always as identity primary key,
  timestamp timestamptz not null default now(),
  source text not null check (source in ('sehacom', 'yopharma', 'huggingface')),
  rx_id text not null check (length(trim(rx_id)) > 0),
  action text not null check (action in ('edit_drug', 'add_drug', 'delete_drug', 'reset')),
  summary text not null default '',
  details_json jsonb
);

create index if not exists idx_edit_audit_log_id_desc on public.edit_audit_log (id desc);
create index if not exists idx_rx_edits_updated_at on public.rx_edits (updated_at desc);

grant usage on schema public to anon, authenticated;
grant select, insert, update, delete on public.rx_edits to anon, authenticated;
grant select, insert on public.edit_audit_log to anon, authenticated;

alter table public.rx_edits enable row level security;
alter table public.edit_audit_log enable row level security;

drop policy if exists "atlas_rx_edits_select" on public.rx_edits;
create policy "atlas_rx_edits_select"
  on public.rx_edits for select
  to anon, authenticated
  using (source in ('sehacom', 'yopharma', 'huggingface'));

drop policy if exists "atlas_rx_edits_insert" on public.rx_edits;
create policy "atlas_rx_edits_insert"
  on public.rx_edits for insert
  to anon, authenticated
  with check (source in ('sehacom', 'yopharma', 'huggingface') and length(trim(rx_id)) > 0);

drop policy if exists "atlas_rx_edits_update" on public.rx_edits;
create policy "atlas_rx_edits_update"
  on public.rx_edits for update
  to anon, authenticated
  using (source in ('sehacom', 'yopharma'))
  with check (source in ('sehacom', 'yopharma', 'huggingface') and length(trim(rx_id)) > 0);

drop policy if exists "atlas_rx_edits_delete" on public.rx_edits;
create policy "atlas_rx_edits_delete"
  on public.rx_edits for delete
  to anon, authenticated
  using (source in ('sehacom', 'yopharma', 'huggingface'));

drop policy if exists "atlas_audit_select" on public.edit_audit_log;
create policy "atlas_audit_select"
  on public.edit_audit_log for select
  to anon, authenticated
  using (source in ('sehacom', 'yopharma', 'huggingface'));

drop policy if exists "atlas_audit_insert" on public.edit_audit_log;
create policy "atlas_audit_insert"
  on public.edit_audit_log for insert
  to anon, authenticated
  with check (source in ('sehacom', 'yopharma', 'huggingface') and length(trim(rx_id)) > 0);

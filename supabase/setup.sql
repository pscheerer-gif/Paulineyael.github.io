-- STILLE POST // 0711 — einmal im Supabase SQL Editor ausführen
-- (Projekt > SQL Editor > New query > alles einfügen > Run)
--
-- Besucher dürfen:  neue Nachrichten einsenden + freigegebene Nachrichten lesen
-- Besucher dürfen nicht: ändern, löschen oder unfreigegebene Nachrichten sehen
-- Neue Nachrichten sind erst sichtbar, wenn du im Table Editor "approved" auf true setzt.

create table if not exists public.messages (
  id          bigint generated always as identity primary key,
  created_at  timestamptz not null default now(),
  recipient   text not null check (char_length(recipient) between 1 and 40),
  location    text not null check (char_length(location)  between 1 and 60),
  lat         double precision not null check (lat between 48.6 and 48.9),
  lng         double precision not null check (lng between 9.0  and 9.35),
  category    text not null check (category in ('UNGESAGT', 'VERPASST')),
  color       text not null check (color ~ '^#[0-9a-fA-F]{6}$'),
  text        text not null check (char_length(text) between 1 and 600),
  approved    boolean not null default false
);

create index if not exists messages_created_at_idx on public.messages (created_at desc);

alter table public.messages enable row level security;

drop policy if exists "Freigegebene Nachrichten lesen" on public.messages;
create policy "Freigegebene Nachrichten lesen"
  on public.messages for select
  to anon
  using (approved = true);

drop policy if exists "Neue Nachrichten einsenden" on public.messages;
create policy "Neue Nachrichten einsenden"
  on public.messages for insert
  to anon
  with check (approved = false);

-- Besucher dürfen "approved" nicht selbst mitschicken und nichts ändern/löschen
revoke all on public.messages from anon;
grant select on public.messages to anon;
grant insert (recipient, location, lat, lng, category, color, text) on public.messages to anon;

-- Möchtest du ohne Freigabe sofort veröffentlichen? Dann statt dessen:
--   alter table public.messages alter column approved set default true;
--   drop policy "Neue Nachrichten einsenden" on public.messages;
--   create policy "Neue Nachrichten einsenden" on public.messages for insert to anon with check (true);

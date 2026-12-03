-- Einmal im Supabase SQL Editor ausführen (Projekt > SQL Editor > New query > einfügen > Run).
-- Legt zwei Dinge an:
--   1. archive:       Texte, die jemand mit Häkchen freiwillig ins Archiv gibt
--   2. burn_counter:  eine einzige Zahl, wie oft insgesamt etwas verbrannt wurde (ohne Inhalt)
-- Besucher der Seite können nur SCHREIBEN, nie LESEN. Lesen kannst nur du im Supabase-Dashboard.

-- 1. Archiv ---------------------------------------------------------------
create table if not exists public.archive (
  id          bigint generated always as identity primary key,
  created_at  timestamptz not null default now(),
  text        text not null check (char_length(text) between 1 and 2000)
);

alter table public.archive enable row level security;

drop policy if exists "Besucher duerfen nur einfuegen" on public.archive;
create policy "Besucher duerfen nur einfuegen"
  on public.archive for insert
  to anon
  with check (true);
-- Absichtlich KEINE select-Policy: über die öffentliche Seite kann niemand etwas auslesen.

-- 2. Zähler ---------------------------------------------------------------
create table if not exists public.burn_counter (
  id     int primary key default 1 check (id = 1),
  total  bigint not null default 0
);
insert into public.burn_counter (id, total) values (1, 0) on conflict (id) do nothing;
alter table public.burn_counter enable row level security;
-- Keine Policies: an die Tabelle kommt niemand direkt, nur über die zwei Funktionen unten.

create or replace function public.increment_burns()
returns bigint
language sql
security definer
set search_path = ''
as $$
  update public.burn_counter set total = total + 1 where id = 1 returning total;
$$;

create or replace function public.get_burns()
returns bigint
language sql
stable
security definer
set search_path = ''
as $$
  select total from public.burn_counter where id = 1;
$$;

revoke all on function public.increment_burns() from public;
revoke all on function public.get_burns() from public;
grant execute on function public.increment_burns() to anon;
grant execute on function public.get_burns() to anon;

-- STILLE POST // 0711 — komplettes Setup, darf mehrfach ausgeführt werden
-- Supabase > SQL Editor > New query > alles einfügen > Run
--
-- Ablauf beim Absenden:
--   Die Seite ruft submit_message auf. Die Funktion prüft Empfänger, Ort und Text
--   auf Schimpfwörter, Telefonnummern, E-Mail-Adressen, Links und @-Namen.
--   Sauber  -> approved = true  -> sofort sichtbar
--   Treffer -> approved = false -> wartet auf deine Freigabe im Table Editor
-- Besucher können nicht direkt in die Tabelle schreiben, nichts ändern und nichts löschen.

create table if not exists public.messages (id bigint generated always as identity primary key, created_at timestamptz not null default now(), recipient text not null check (char_length(recipient) between 1 and 40), location text not null check (char_length(location) between 1 and 60), lat double precision not null check (lat between 48.6 and 48.9), lng double precision not null check (lng between 9.0 and 9.35), category text not null check (category in ('UNGESAGT', 'VERPASST')), color text not null check (color ~ '^#[0-9a-fA-F]{6}$'), text text not null check (char_length(text) between 1 and 600), approved boolean not null default false);
create index if not exists messages_created_at_idx on public.messages (created_at desc);
alter table public.messages enable row level security;

-- Lesen: nur freigegebene Nachrichten
drop policy if exists "Freigegebene Nachrichten lesen" on public.messages;
create policy "Freigegebene Nachrichten lesen" on public.messages for select to anon using (approved = true);

-- Schreiben nur noch über submit_message
drop policy if exists "Neue Nachrichten einsenden" on public.messages;
revoke all on public.messages from anon;
grant select on public.messages to anon;

-- Wortliste: anywhere = true heißt, das Wort zählt auch mitten in einem Wort (Vollidiot, Kinderficker)
-- anywhere = false heißt, nur am Wortanfang (damit z. B. Scunthorpe oder Churer nicht anschlagen)
-- Umlaute als ae/oe/ue, ß als ss schreiben. Eigene Wörter einfach in dieser Tabelle ergänzen.
create table if not exists public.blocked_words (word text primary key, anywhere boolean not null default false);
alter table public.blocked_words enable row level security;
revoke all on public.blocked_words from anon;

insert into public.blocked_words (word, anywhere) values
('arschloch', true), ('arschgeige', true), ('arsch', false), ('wichs', true), ('wixx', true), ('wixer', true),
('fick', true), ('fuck', true), ('fotze', true), ('votze', true), ('hurensohn', true), ('hure', false),
('nutte', true), ('schlampe', true), ('missgeburt', true), ('spast', true), ('spacko', true), ('mongoloid', true),
('behindi', true), ('bastard', true), ('drecks', false), ('dreckschwein', true), ('schweinehund', true),
('pisser', true), ('verpiss', true), ('penner', true), ('idiot', true), ('trottel', true), ('depp', false),
('vollpfosten', true), ('kotzbrocken', true), ('scheiss', true), ('scheis', false), ('kacke', false),
('fresse', false), ('titten', true), ('pimmel', true), ('schwuchtel', true), ('tunte', false), ('transe', false),
('kanake', true), ('kanacke', true), ('neger', false), ('nigger', true), ('nigga', true), ('zigeuner', true),
('kinderficker', true), ('vergewaltig', true), ('umbringen', true), ('abstechen', true), ('toeten', false),
('shit', true), ('bitch', true), ('cunt', false), ('asshole', true), ('whore', true), ('slut', true),
('retard', true), ('faggot', true), ('motherfucker', true)
on conflict (word) do nothing;

-- Text vereinheitlichen: klein, Zahlen-Tricks raus (f1ck), Umlaute, gedehnte Buchstaben (fiiiick)
create or replace function public.normalize_text(t text) returns text language sql immutable set search_path = '' as $$
  select regexp_replace(replace(replace(replace(replace(translate(lower(coalesce(t, '')), '0134@$!', 'oieaasi'), 'ß', 'ss'), 'ä', 'ae'), 'ö', 'oe'), 'ü', 'ue'), '(.)\1{2,}', '\1', 'g');
$$;

-- true = Nachricht muss vor dem Veröffentlichen geprüft werden
create or replace function public.is_flagged(t text) returns boolean language sql stable set search_path = '' as $$
  select exists (select 1 from public.blocked_words w where (w.anywhere and position(w.word in public.normalize_text(t)) > 0) or (not w.anywhere and public.normalize_text(t) ~ ('\m' || w.word)))
    or lower(t) ~ '(\+49|\m0)[0-9]{2,5}[ /-]?[0-9]{4,}'
    or lower(t) ~ '[[:alnum:]._%+-]+@[[:alnum:].-]+\.[[:alpha:]]{2,}'
    or lower(t) ~ '(https?://|www\.|\.de\M|\.com\M)'
    or t ~ '(^|[[:space:]])@[[:alnum:]_.]{3,}';
$$;

-- Einziger Weg, eine Nachricht einzusenden. Antwort: published oder review
create or replace function public.submit_message(p_recipient text, p_location text, p_lat double precision, p_lng double precision, p_category text, p_color text, p_text text) returns text language plpgsql security definer set search_path = '' as $$
declare
  v_flagged boolean;
begin
  if p_lat is null or p_lng is null or p_lat not between 48.69 and 48.87 or p_lng not between 9.03 and 9.32 then
    raise exception 'outside_stuttgart';
  end if;
  v_flagged := public.is_flagged(coalesce(p_recipient, '') || ' ' || coalesce(p_location, '') || ' ' || coalesce(p_text, ''));
  insert into public.messages (recipient, location, lat, lng, category, color, text, approved) values (trim(p_recipient), trim(p_location), p_lat, p_lng, p_category, p_color, trim(p_text), not v_flagged);
  return case when v_flagged then 'review' else 'published' end;
end;
$$;

revoke all on function public.normalize_text(text) from public, anon;
revoke all on function public.is_flagged(text) from public, anon;
revoke all on function public.submit_message(text, text, double precision, double precision, text, text, text) from public;
grant execute on function public.submit_message(text, text, double precision, double precision, text, text, text) to anon;

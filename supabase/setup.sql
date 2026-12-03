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

-- Spam-Schutz
--   pro Absender:  höchstens 3 Nachrichten in 10 Minuten und 10 pro Tag
--   insgesamt:     höchstens 100 Nachrichten pro Stunde
--   gleicher Text: wird innerhalb von 24 Stunden nur einmal angenommen
-- Der Absender wird über einen Fingerabdruck erkannt: SHA-256 aus IP-Adresse plus geheimem Salz.
-- Die IP selbst wird nie gespeichert, und jeder Eintrag in submit_log wird nach 24 Stunden gelöscht.
create table if not exists public.app_secrets (key text primary key, value text not null);
alter table public.app_secrets enable row level security;
revoke all on public.app_secrets from anon;
insert into public.app_secrets (key, value) values ('rate_salt', replace(gen_random_uuid()::text, '-', '') || replace(gen_random_uuid()::text, '-', '')) on conflict (key) do nothing;

create table if not exists public.submit_log (fingerprint text not null, text_hash text not null, created_at timestamptz not null default now());
create index if not exists submit_log_created_idx on public.submit_log (created_at);
create index if not exists submit_log_fp_idx on public.submit_log (fingerprint, created_at);
alter table public.submit_log enable row level security;
revoke all on public.submit_log from anon;

-- Einziger Weg, eine Nachricht einzusenden. Antwort: published oder review
-- Fehler: outside_stuttgart, rate_limited, duplicate, busy
create or replace function public.submit_message(p_recipient text, p_location text, p_lat double precision, p_lng double precision, p_category text, p_color text, p_text text) returns text language plpgsql security definer set search_path = '' as $$
declare
  v_flagged boolean;
  v_headers json;
  v_ip text;
  v_salt text;
  v_fp text;
  v_th text;
begin
  if (p_lat is null) <> (p_lng is null) or (p_lat is not null and (p_lat not between 48.69 and 48.87 or p_lng not between 9.03 and 9.32)) then
    raise exception 'outside_stuttgart';
  end if;
  delete from public.submit_log where created_at < now() - interval '1 day';
  v_headers := coalesce(nullif(current_setting('request.headers', true), ''), '{}')::json;
  v_ip := coalesce(v_headers ->> 'cf-connecting-ip', v_headers ->> 'x-real-ip', trim(split_part(coalesce(v_headers ->> 'x-forwarded-for', ''), ',', 1)));
  select value into v_salt from public.app_secrets where key = 'rate_salt';
  v_fp := case when coalesce(v_ip, '') = '' then 'unknown' else encode(sha256(convert_to(v_ip || v_salt, 'UTF8')), 'hex') end;
  v_th := encode(sha256(convert_to(public.normalize_text(p_text), 'UTF8')), 'hex');
  if (select count(*) from public.submit_log where created_at > now() - interval '1 hour') >= 100 then
    raise exception 'busy';
  end if;
  if v_fp <> 'unknown' and (select count(*) from public.submit_log where fingerprint = v_fp and created_at > now() - interval '10 minutes') >= 3 then
    raise exception 'rate_limited';
  end if;
  if v_fp <> 'unknown' and (select count(*) from public.submit_log where fingerprint = v_fp) >= 10 then
    raise exception 'rate_limited';
  end if;
  if exists (select 1 from public.submit_log where text_hash = v_th) then
    raise exception 'duplicate';
  end if;
  v_flagged := public.is_flagged(coalesce(p_recipient, '') || ' ' || coalesce(p_location, '') || ' ' || coalesce(p_text, ''));
  insert into public.messages (recipient, location, lat, lng, category, color, text, approved) values (trim(p_recipient), nullif(trim(coalesce(p_location, '')), ''), p_lat, p_lng, p_category, p_color, trim(p_text), not v_flagged);
  insert into public.submit_log (fingerprint, text_hash) values (v_fp, v_th);
  return case when v_flagged then 'review' else 'published' end;
end;
$$;

revoke all on function public.normalize_text(text) from public, anon;
revoke all on function public.is_flagged(text) from public, anon;
revoke all on function public.submit_message(text, text, double precision, double precision, text, text, text) from public;
grant execute on function public.submit_message(text, text, double precision, double precision, text, text, text) to anon;

-- Admin-Ansicht (admin.html)
--   Login über Supabase Auth. Nur das bestätigte Konto p_scheerer@icloud.com darf
--   alle Nachrichten sehen, freigeben (nur die Spalte approved) und löschen.
--   Das Konto legst du selbst an: Authentication > Users > Add user > Create new user.
create or replace function public.is_admin() returns boolean language sql stable security definer set search_path = '' as $$
  select exists (select 1 from auth.users u where u.id = auth.uid() and lower(u.email) = 'p_scheerer@icloud.com' and u.email_confirmed_at is not null);
$$;
revoke all on function public.is_admin() from public, anon;
grant execute on function public.is_admin() to authenticated;
revoke all on public.messages from authenticated;
grant select, delete on public.messages to authenticated;
grant update (approved) on public.messages to authenticated;
revoke all on public.blocked_words, public.app_secrets, public.submit_log from authenticated;
drop policy if exists "Admin liest alles" on public.messages;
create policy "Admin liest alles" on public.messages for select to authenticated using (public.is_admin());
drop policy if exists "Admin gibt frei" on public.messages;
create policy "Admin gibt frei" on public.messages for update to authenticated using (public.is_admin()) with check (public.is_admin());
drop policy if exists "Admin loescht" on public.messages;
create policy "Admin loescht" on public.messages for delete to authenticated using (public.is_admin());

-- Feedback an die Admin (Fenster "Feedback" unten auf der Seite)
--   Nur über submit_feedback, mit denselben Spam-Grenzen wie Nachrichten.
--   Lesen, als gelesen markieren und löschen darf nur das Admin-Konto.
create table if not exists public.feedback (id bigint generated always as identity primary key, created_at timestamptz not null default now(), text text not null check (char_length(text) between 1 and 1000), seen boolean not null default false);
create index if not exists feedback_created_idx on public.feedback (created_at desc);
alter table public.feedback enable row level security;
revoke all on public.feedback from anon, authenticated;
grant select, delete on public.feedback to authenticated;
grant update (seen) on public.feedback to authenticated;
drop policy if exists "Admin liest Feedback" on public.feedback;
create policy "Admin liest Feedback" on public.feedback for select to authenticated using (public.is_admin());
drop policy if exists "Admin markiert Feedback" on public.feedback;
create policy "Admin markiert Feedback" on public.feedback for update to authenticated using (public.is_admin()) with check (public.is_admin());
drop policy if exists "Admin loescht Feedback" on public.feedback;
create policy "Admin loescht Feedback" on public.feedback for delete to authenticated using (public.is_admin());
create or replace function public.submit_feedback(p_text text) returns text language plpgsql security definer set search_path = '' as $$
declare
v_headers json;
v_ip text;
v_salt text;
v_fp text;
v_th text;
begin
if p_text is null or char_length(trim(p_text)) not between 1 and 1000 then
raise exception 'invalid';
end if;
delete from public.submit_log where created_at < now() - interval '1 day';
v_headers := coalesce(nullif(current_setting('request.headers', true), ''), '{}')::json;
v_ip := coalesce(v_headers ->> 'cf-connecting-ip', v_headers ->> 'x-real-ip', trim(split_part(coalesce(v_headers ->> 'x-forwarded-for', ''), ',', 1)));
select value into v_salt from public.app_secrets where key = 'rate_salt';
v_fp := case when coalesce(v_ip, '') = '' then 'unknown' else encode(sha256(convert_to(v_ip || v_salt, 'UTF8')), 'hex') end;
v_th := 'fb:' || encode(sha256(convert_to(public.normalize_text(p_text), 'UTF8')), 'hex');
if (select count(*) from public.submit_log where created_at > now() - interval '1 hour') >= 100 then
raise exception 'busy';
end if;
if v_fp <> 'unknown' and (select count(*) from public.submit_log where fingerprint = v_fp and created_at > now() - interval '10 minutes') >= 3 then
raise exception 'rate_limited';
end if;
if v_fp <> 'unknown' and (select count(*) from public.submit_log where fingerprint = v_fp) >= 10 then
raise exception 'rate_limited';
end if;
if exists (select 1 from public.submit_log where text_hash = v_th) then
raise exception 'duplicate';
end if;
insert into public.feedback (text) values (trim(p_text));
insert into public.submit_log (fingerprint, text_hash) values (v_fp, v_th);
return 'ok';
end;
$$;
revoke all on function public.submit_feedback(text) from public;
grant execute on function public.submit_feedback(text) to anon;

-- Statistik: Seitenaufrufe der Startseite, nur eine Zahl pro Tag (keine IP, kein Cookie)
create table if not exists public.page_views (day date primary key, views integer not null default 0);
alter table public.page_views enable row level security;
revoke all on public.page_views from anon, authenticated;
grant select on public.page_views to authenticated;
drop policy if exists "Admin liest Aufrufe" on public.page_views;
create policy "Admin liest Aufrufe" on public.page_views for select to authenticated using (public.is_admin());
create or replace function public.count_view() returns void language sql security definer set search_path = '' as $$
insert into public.page_views (day, views) values ((now() at time zone 'Europe/Berlin')::date, 1) on conflict (day) do update set views = public.page_views.views + 1;
$$;
revoke all on function public.count_view() from public;
grant execute on function public.count_view() to anon;

-- Veröffentlichungszeit: setzt nur die Datenbank (beim sofortigen Veröffentlichen oder bei deiner Freigabe)
alter table public.messages add column if not exists published_at timestamptz;
update public.messages set published_at = created_at where approved and published_at is null;
create or replace function public.set_published_at() returns trigger language plpgsql set search_path = '' as $$
begin
if new.approved and (tg_op = 'INSERT' or not old.approved) then
new.published_at := now();
elsif tg_op = 'UPDATE' and new.approved then
new.published_at := old.published_at;
else
new.published_at := null;
end if;
return new;
end;
$$;
revoke all on function public.set_published_at() from public, anon, authenticated;
drop trigger if exists messages_published_at on public.messages;
create trigger messages_published_at before insert or update on public.messages for each row execute function public.set_published_at();

-- Ort ist freiwillig: Nachrichten ohne Ort haben keinen Punkt auf der Karte
alter table public.messages alter column location drop not null, alter column lat drop not null, alter column lng drop not null;

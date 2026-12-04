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

-- =====================================================================
-- "Das bin ich": Antworten auf eine Nachricht (Dezember 2026)
-- =====================================================================
-- Wer schreibt, kann Antworten erlauben und eine Kontrollfrage stellen.
-- Danach bekommt er einen privaten Schlüssel-Link (nur der Hash wird gespeichert).
-- Wer sich gemeint fühlt, drückt "Das bin ich", beantwortet die Frage und bekommt
-- einen eigenen Schlüssel-Link. Der Verfasser bestätigt oder lehnt ab.
-- Kontaktdaten sieht jede Seite erst, wenn beide ihren Kontakt freigegeben haben.
-- Antworten werden 60 Tage nach der letzten Änderung gelöscht.
alter table public.messages add column if not exists replies_open boolean not null default false;
alter table public.messages add column if not exists question text check (question is null or char_length(question) between 1 and 120);

create table if not exists public.message_keys (message_id bigint primary key references public.messages(id) on delete cascade, key_hash text not null unique);
alter table public.message_keys enable row level security;
revoke all on public.message_keys from anon, authenticated;

create table if not exists public.claims (
  id bigint generated always as identity primary key,
  message_id bigint not null references public.messages(id) on delete cascade,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  key_hash text not null unique,
  answer text check (answer is null or char_length(answer) between 1 and 120),
  note text not null check (char_length(note) between 1 and 300),
  status text not null default 'offen' check (status in ('offen', 'bestaetigt', 'abgelehnt')),
  owner_contact text check (owner_contact is null or char_length(owner_contact) between 1 and 100),
  finder_contact text check (finder_contact is null or char_length(finder_contact) between 1 and 100)
);
create index if not exists claims_message_idx on public.claims (message_id);
alter table public.claims enable row level security;
revoke all on public.claims from anon, authenticated;

create or replace function public.new_key() returns text language sql volatile set search_path = '' as $$
  select replace(gen_random_uuid()::text, '-', '') || replace(gen_random_uuid()::text, '-', '');
$$;
create or replace function public.key_hash(k text) returns text language sql immutable set search_path = '' as $$
  select encode(sha256(convert_to(coalesce(k, ''), 'UTF8')), 'hex');
$$;

-- Spam-Schutz wie bei submit_message, als eigene Funktion
create or replace function public.guard_rate(p_hash text) returns void language plpgsql security definer set search_path = '' as $$
declare
  v_headers json;
  v_ip text;
  v_salt text;
  v_fp text;
begin
  delete from public.submit_log where created_at < now() - interval '1 day';
  v_headers := coalesce(nullif(current_setting('request.headers', true), ''), '{}')::json;
  v_ip := coalesce(v_headers ->> 'cf-connecting-ip', v_headers ->> 'x-real-ip', trim(split_part(coalesce(v_headers ->> 'x-forwarded-for', ''), ',', 1)));
  select value into v_salt from public.app_secrets where key = 'rate_salt';
  v_fp := case when coalesce(v_ip, '') = '' then 'unknown' else encode(sha256(convert_to(v_ip || v_salt, 'UTF8')), 'hex') end;
  if (select count(*) from public.submit_log where created_at > now() - interval '1 hour') >= 100 then
    raise exception 'busy';
  end if;
  if v_fp <> 'unknown' and (select count(*) from public.submit_log where fingerprint = v_fp and created_at > now() - interval '10 minutes') >= 3 then
    raise exception 'rate_limited';
  end if;
  if v_fp <> 'unknown' and (select count(*) from public.submit_log where fingerprint = v_fp) >= 10 then
    raise exception 'rate_limited';
  end if;
  if exists (select 1 from public.submit_log where text_hash = p_hash) then
    raise exception 'duplicate';
  end if;
  insert into public.submit_log (fingerprint, text_hash) values (v_fp, p_hash);
end;
$$;

-- Neue Nachricht, mit Antworten. Antwort: {"status": "published" | "review", "key": "o..." | null}
create or replace function public.submit_message2(p_recipient text, p_location text, p_lat double precision, p_lng double precision, p_category text, p_color text, p_text text, p_replies boolean, p_question text) returns json language plpgsql security definer set search_path = '' as $$
declare
  v_q text := nullif(trim(coalesce(p_question, '')), '');
  v_replies boolean := coalesce(p_replies, false);
  v_flagged boolean;
  v_id bigint;
  v_key text;
begin
  if (p_lat is null) <> (p_lng is null) or (p_lat is not null and (p_lat not between 48.69 and 48.87 or p_lng not between 9.03 and 9.32)) then
    raise exception 'outside_stuttgart';
  end if;
  if not v_replies then v_q := null; end if;
  perform public.guard_rate(encode(sha256(convert_to(public.normalize_text(p_text), 'UTF8')), 'hex'));
  v_flagged := public.is_flagged(coalesce(p_recipient, '') || ' ' || coalesce(p_location, '') || ' ' || coalesce(p_text, '') || ' ' || coalesce(v_q, ''));
  insert into public.messages (recipient, location, lat, lng, category, color, text, approved, replies_open, question)
    values (trim(p_recipient), nullif(trim(coalesce(p_location, '')), ''), p_lat, p_lng, p_category, p_color, trim(p_text), not v_flagged, v_replies, v_q)
    returning id into v_id;
  if v_replies then
    v_key := 'o' || public.new_key();
    insert into public.message_keys (message_id, key_hash) values (v_id, public.key_hash(v_key));
  end if;
  return json_build_object('status', case when v_flagged then 'review' else 'published' end, 'key', v_key);
end;
$$;

-- "Das bin ich". Antwort: {"key": "f..."}
-- Fehler: not_found, answer_missing, invalid, flagged, full, rate_limited, duplicate, busy
create or replace function public.claim_message(p_message_id bigint, p_answer text, p_note text) returns json language plpgsql security definer set search_path = '' as $$
declare
  v_q text;
  v_ans text := nullif(trim(coalesce(p_answer, '')), '');
  v_note text := trim(coalesce(p_note, ''));
  v_key text;
begin
  delete from public.claims where updated_at < now() - interval '60 days';
  select question into v_q from public.messages where id = p_message_id and approved and replies_open;
  if not found then raise exception 'not_found'; end if;
  if v_q is not null and v_ans is null then raise exception 'answer_missing'; end if;
  if char_length(v_note) not between 1 and 300 or char_length(coalesce(v_ans, '')) > 120 then raise exception 'invalid'; end if;
  if public.is_flagged(coalesce(v_ans, '') || ' ' || v_note) then raise exception 'flagged'; end if;
  if (select count(*) from public.claims where message_id = p_message_id and status = 'offen') >= 20 then raise exception 'full'; end if;
  perform public.guard_rate('claim:' || encode(sha256(convert_to(p_message_id::text || ':' || public.normalize_text(v_note), 'UTF8')), 'hex'));
  v_key := 'f' || public.new_key();
  insert into public.claims (message_id, key_hash, answer, note) values (p_message_id, public.key_hash(v_key), v_ans, v_note);
  return json_build_object('key', v_key);
end;
$$;

-- Ansicht für den Verfasser
create or replace function public.owner_view(p_key text) returns json language plpgsql security definer set search_path = '' as $$
declare
  v_mid bigint;
begin
  select message_id into v_mid from public.message_keys where key_hash = public.key_hash(p_key);
  if not found then raise exception 'not_found'; end if;
  return json_build_object(
    'message', (select json_build_object('recipient', m.recipient, 'location', m.location, 'category', m.category, 'color', m.color, 'text', m.text,
                'question', m.question, 'approved', m.approved, 'created_at', m.created_at, 'published_at', m.published_at)
                from public.messages m where m.id = v_mid),
    'claims', coalesce((select json_agg(json_build_object('id', c.id, 'created_at', c.created_at, 'answer', c.answer, 'note', c.note, 'status', c.status,
                'my_contact', c.owner_contact, 'they_shared', c.finder_contact is not null,
                'their_contact', case when c.owner_contact is not null and c.finder_contact is not null then c.finder_contact end) order by c.created_at desc)
                from public.claims c where c.message_id = v_mid), '[]'::json));
end;
$$;

-- Verfasser: bestätigen oder ablehnen
create or replace function public.owner_decide(p_key text, p_claim_id bigint, p_status text) returns void language plpgsql security definer set search_path = '' as $$
begin
  if p_status not in ('bestaetigt', 'abgelehnt') then raise exception 'invalid'; end if;
  update public.claims c set status = p_status, updated_at = now(),
    owner_contact = case when p_status = 'abgelehnt' then null else c.owner_contact end,
    finder_contact = case when p_status = 'abgelehnt' then null else c.finder_contact end
  from public.message_keys k
  where k.key_hash = public.key_hash(p_key) and c.message_id = k.message_id and c.id = p_claim_id;
  if not found then raise exception 'not_found'; end if;
end;
$$;

-- Verfasser: eigenen Kontakt freigeben (leer = zurückziehen)
create or replace function public.owner_share(p_key text, p_claim_id bigint, p_contact text) returns void language plpgsql security definer set search_path = '' as $$
declare
  v_c text := nullif(trim(coalesce(p_contact, '')), '');
begin
  if char_length(coalesce(v_c, '')) > 100 then raise exception 'invalid'; end if;
  update public.claims c set owner_contact = v_c, updated_at = now()
  from public.message_keys k
  where k.key_hash = public.key_hash(p_key) and c.message_id = k.message_id and c.id = p_claim_id and c.status = 'bestaetigt';
  if not found then raise exception 'not_allowed'; end if;
end;
$$;

-- Ansicht für die Person, die "Das bin ich" gedrückt hat
create or replace function public.finder_view(p_key text) returns json language plpgsql security definer set search_path = '' as $$
declare
  v_c public.claims%rowtype;
begin
  select * into v_c from public.claims where key_hash = public.key_hash(p_key);
  if not found then raise exception 'not_found'; end if;
  return json_build_object(
    'message', (select json_build_object('recipient', m.recipient, 'location', m.location, 'category', m.category, 'color', m.color, 'text', m.text,
                'question', m.question, 'published_at', m.published_at, 'created_at', m.created_at) from public.messages m where m.id = v_c.message_id),
    'claim', json_build_object('created_at', v_c.created_at, 'answer', v_c.answer, 'note', v_c.note, 'status', v_c.status,
                'my_contact', v_c.finder_contact, 'they_shared', v_c.owner_contact is not null,
                'their_contact', case when v_c.owner_contact is not null and v_c.finder_contact is not null then v_c.owner_contact end));
end;
$$;

-- Person: eigenen Kontakt freigeben (leer = zurückziehen)
create or replace function public.finder_share(p_key text, p_contact text) returns void language plpgsql security definer set search_path = '' as $$
declare
  v_c text := nullif(trim(coalesce(p_contact, '')), '');
begin
  if char_length(coalesce(v_c, '')) > 100 then raise exception 'invalid'; end if;
  update public.claims set finder_contact = v_c, updated_at = now() where key_hash = public.key_hash(p_key) and status = 'bestaetigt';
  if not found then raise exception 'not_allowed'; end if;
end;
$$;

revoke all on function public.new_key() from public, anon, authenticated;
revoke all on function public.key_hash(text) from public, anon, authenticated;
revoke all on function public.guard_rate(text) from public, anon, authenticated;
revoke all on function public.submit_message2(text, text, double precision, double precision, text, text, text, boolean, text) from public;
revoke all on function public.claim_message(bigint, text, text) from public;
revoke all on function public.owner_view(text) from public;
revoke all on function public.owner_decide(text, bigint, text) from public;
revoke all on function public.owner_share(text, bigint, text) from public;
revoke all on function public.finder_view(text) from public;
revoke all on function public.finder_share(text, text) from public;
grant execute on function public.submit_message2(text, text, double precision, double precision, text, text, text, boolean, text) to anon;
grant execute on function public.claim_message(bigint, text, text) to anon;
grant execute on function public.owner_view(text) to anon;
grant execute on function public.owner_decide(text, bigint, text) to anon;
grant execute on function public.owner_share(text, bigint, text) to anon;
grant execute on function public.finder_view(text) to anon;
grant execute on function public.finder_share(text, text) to anon;

-- =====================================================================
-- Herkunft: Aufrufe pro Quelle und Kampagne (UTM), Dezember 2026
-- =====================================================================
-- Sticker-QR-Codes führen auf Kurzlinks (/S/A …), die mit utm_source, utm_medium und
-- utm_campaign auf die Startseite weiterleiten. Gezählt wird nur eine Zahl pro Tag und
-- Kampagne: keine IP, kein Cookie, nichts, was auf eine Person zurückführt.
create table if not exists public.page_sources (
  day date not null,
  source text not null check (source ~ '^[a-z0-9-]{1,40}$'),
  medium text not null check (medium ~ '^[a-z0-9-]{0,40}$'),
  campaign text not null check (campaign ~ '^[a-z0-9-]{0,40}$'),
  views integer not null default 0,
  primary key (day, source, medium, campaign)
);
alter table public.page_sources enable row level security;
revoke all on public.page_sources from anon, authenticated;
grant select on public.page_sources to authenticated;
drop policy if exists "Admin liest Herkunft" on public.page_sources;
create policy "Admin liest Herkunft" on public.page_sources for select to authenticated using (public.is_admin());
create or replace function public.count_source(p_source text, p_medium text default '', p_campaign text default '')
returns void language plpgsql security definer set search_path = '' as $$
declare s text := lower(left(coalesce(p_source, ''), 40));
        m text := lower(left(coalesce(p_medium, ''), 40));
        c text := lower(left(coalesce(p_campaign, ''), 40));
begin
  if s !~ '^[a-z0-9-]{1,40}$' or m !~ '^[a-z0-9-]{0,40}$' or c !~ '^[a-z0-9-]{0,40}$' then return; end if;
  insert into public.page_sources (day, source, medium, campaign, views)
  values ((now() at time zone 'Europe/Berlin')::date, s, m, c, 1)
  on conflict (day, source, medium, campaign) do update set views = public.page_sources.views + 1;
end;
$$;
revoke all on function public.count_source(text, text, text) from public;
grant execute on function public.count_source(text, text, text) to anon;

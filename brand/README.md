<!-- Wird von build_markenbuch.py erzeugt. Text in markenbuch.md ändern. -->
# Ungesagt 0711 · Markenbuch

<img src="logos/ungesagt-lockup-nacht.svg" alt="Ungesagt 0711" width="560">

**Ungesagt 0711** ist ein Archiv für Stuttgart: für die Nachricht, die du nie abgeschickt hast, und für die Person, nach der du dich nicht umgedreht hast. Die Marke sieht aus wie eine Nachricht, die nie zugestellt wurde. Sie ist dunkel und leise, und genau ein Punkt in ihr glimmt.

## Die Idee in drei Bildern

- **Das Wort läuft aus.** In der Wortmarke wird *ungesagt* zum Ende hin blasser, so wie ein Satz, den man nicht zu Ende spricht.
- **Der Punkt glimmt.** Hinter dem Wort steht ein bernsteinfarbener Punkt, der Schlusspunkt, den nie jemand gesetzt hat. Derselbe Punkt markiert die Orte auf der Karte und blinkt oben in der Kopfzeile.
- **Die Blase wurde nicht zugestellt.** Das Signet ist eine Sprechblase mit einem kursiven *u*. Rechts unten sitzt der glimmende Punkt dort, wo beim Handy „Nicht zugestellt“ stehen würde.

Dazu kommt eine Farbe pro Person: Wer schreibt, wählt für den Menschen eine Stimmungsfarbe. Das Archiv wird dadurch bunt, die Marke selbst bleibt bei Nacht und Bernstein.

## Name

- Schreib den Namen im Fließtext **Ungesagt 0711** (großes U, Leerzeichen, Vorwahl). In der Wortmarke steht er immer klein und kursiv: *ungesagt*.
- Kürz ihn nicht auf „U0711“ und schreib nicht „UNGESAGT0711“ zusammen.
- Die Adresse ist **ungesagt0711.de**, immer klein und ohne „www“.
- „0711“ ist die Vorwahl von Stuttgart. Sie steht hochgestellt neben dem Wort, in `vorwahl` und `nebel`.

## Logo

| Datei | Wofür |
| --- | --- |
| [`ungesagt-wortmarke-nacht.svg`](logos/ungesagt-wortmarke-nacht.svg) | Standard: Website-Kopf, Story, Plakat auf dunklem Grund |
| [`ungesagt-wortmarke-papier.svg`](logos/ungesagt-wortmarke-papier.svg) | Druck, helle Flächen |
| [`ungesagt-lockup-nacht.svg`](logos/ungesagt-lockup-nacht.svg) | Signet und Wortmarke zusammen, z. B. Instagram-Banner, Flyer-Fuß |
| [`ungesagt-signet-nacht.svg`](logos/ungesagt-signet-nacht.svg) / `-papier.svg` | Profilbild, App-Icon, kleine Flächen |
| [`ungesagt-stempel-nacht.svg`](logos/ungesagt-stempel-nacht.svg) / `-papier.svg` | Poststempel „Ungesagt · nicht zugestellt · Stuttgart 0711“ für Sticker, Story-Ecke, Merch |
| [`ungesagt-favicon.svg`](logos/ungesagt-favicon.svg) | Browser-Tab, ohne *u*, damit es bei 16px lesbar bleibt |
| `-einfarbig.svg` | Gravur, Stempelkissen, Siebdruck: eine Farbe, kein Schein, kein Auslaufen |

- Lass um das Logo herum mindestens die Höhe des *u* frei (bei 200px Breite: `abstand-6`).
- Setz die Wortmarke nie kleiner als 120px breit, darunter nimm das Signet.
- Stell das Logo nur auf `grund` oder auf ein ruhiges, dunkles Foto. Auf `flaeche` geht es auch, auf Stimmungsfarben nicht.
- Der Punkt ist immer `bernstein`, auch wenn eine Nachricht eine andere Stimmungsfarbe hat.
- Nicht erlaubt: das Auslaufen umkehren, den Punkt weglassen, das Wort gerade statt kursiv setzen, Schatten oder Verläufe hinzufügen, das Logo drehen.

## Farbe

- Baue jede Fläche aus `grund`, `flaeche` und `linie`. Der dunkle Grund ist die Marke. Papier ist die Ausnahme für Druck.
- Setz Text in `schrift`, Nebeninfos in `nebel`. `nebel-dunkel` ist nur für Feldnamen wie AN: und ORT: gedacht.
- `bernstein` kommt pro Ansicht an wenigen Stellen vor: am Punkt, am Schreiben-Knopf, an aktiven Filtern und Links. Mehr Bernstein macht die Seite laut.
- Die sechs `stimmung-*`-Farben gehören den Nachrichten, nicht der Marke. Sie färben den oberen Kartenrand, den Strich an der Blase, den Kategorie-Tag und den Kartenpunkt einer einzelnen Nachricht. Flächen füllen sie nie.
- Die Stimmungen heißen Honig, Koralle, Rosé, Flieder, Abendblau und Salbei. Sie leuchten wie Lichter in der Nacht und sind auf `grund` alle über 8:1 lesbar. Honig ist heller als `bernstein`, damit Marke und Nachricht nicht verschwimmen.
- Wer will, wählt statt einer der sechs Stimmungen eine eigene Farbe über das Farbfeld. Zu dunkle Farben hellt die Seite auf, damit sie auf `grund` noch leuchten.

## Schrift

- **Cormorant Garamond** ist die Stimme: alles, was ein Mensch sagt. Nachrichten in `nachricht`, eine einzelne Nachricht groß in `nachricht-gross`, Titel in `titel`. Sie steht immer gerade.
- **Ungesagt Brief** ist die Kursive: rau und dunkel wie Bleisatz auf einem alten Brief. Sie steht in der Wortmarke, im Signet und auf dem Wort oder der Zeile, auf die es ankommt. Die Datei beruht auf IM Fell Double Pica Italic. Vor dem 23.12.2026 war die Kursive Cormorant Garamond Italic; die im Dezember 2026 gedruckten Sticker und die Posts davor bleiben gültig.
- **Space Mono** ist der Apparat: alles, was das System sagt. Labels in `label`, immer in Großbuchstaben und weit gesperrt. Empfänger und Ort in `meta`, Erklärtext in `fliesstext`.
- Misch Serifenschrift und Space Mono nie in einer Zeile. Eine Nachricht steht nie in Mono, ein Knopf nie in der Serifenschrift.
- Fett gibt es nicht. Betonung entsteht durch Größe, Kursiv oder Bernstein.

## Formen und Licht

- Karten, Knöpfe, Felder und Dialoge haben gerade Kanten (`kante`). Rund sind nur die Sprechblase (`blase`) und der Punkt (`punkt`).
- Trenn Dinge mit 1px-Haarlinien in `linie`, nicht mit Schatten.
- Licht kommt als Schein von innen: `glimmen` beim Hover, `glimmen-punkt` am Punkt. Bewegung ist langsam, der Schreiben-Knopf atmet etwa alle 4 Sekunden. Wer „weniger Bewegung“ eingestellt hat, sieht keine Animation.
- Eine Nachrichtenkarte hat immer: Kategorie-Tag oben rechts, AN: (Pflicht), ORT: (nur wenn vorhanden), die Nachricht in einer Blase mit Stimmungsstrich links und den Monat „VERÖFFENTLICHT DEZEMBER 2026“.

## Sprache

- Duze alle. Schreib kurz, leise und konkret, wie eine Nachricht an eine Person. Beispiele von der Seite: „Such nach deinem Namen. Vielleicht wartet hier etwas auf dich.“ · „Hier ist es still.“ · „Was du nie gesagt hast …“
- Systemtexte in Mono und Großbuchstaben: „ZUGESTELLT // JETZT IM ARCHIV“, „WIRD ZUGESTELLT …“. Der doppelte Schrägstrich `//` trennt Teile.
- Kein Pathos, keine Ausrufezeichen, keine Emojis. Die Nachrichten der Menschen sind gefühlvoll genug.
- Die Kategorien heißen immer UNGESAGT und VERPASST.

## Story und Social

- Stories haben 1080 × 1920px auf `grund`. Oben steht der Kopf mit Punkt, in der Mitte die Nachrichtenkarte mit Schein in ihrer Stimmungsfarbe, darunter kursiv in `zitat` „Gesehen auf ungesagt“ und die Adresse in `bernstein`. Oben und unten bleiben je 250px frei für die Leisten von Instagram.
- Das Teilen-Bild der Website gibt es in drei Gestaltungen. **Blase:** die Nachricht als abgeschickte Sprechblase, darunter der glimmende Punkt und „NICHT ZUGESTELLT“. **Ort:** der Umriss von Stuttgart, alle Punkte leise, der eine in seiner Stimmungsfarbe. **Karte:** die Nachrichtenkarte von der Seite.
- Erlaubt eine Nachricht „Das bin ich“, steht statt „Gesehen auf ungesagt“ die Zeile „Bist du gemeint?“. Unter der Adresse bleibt Platz für den Link-Sticker.
- Der Stempel darf als Sticker in einer Ecke stehen, nie über einer Nachricht.
- Für Posts gilt dasselbe auf 1080 × 1350px.

## Werte

### Farben

| Token | Nacht | Papier | Wofür |
| --- | --- | --- | --- |
| `grund` | #080808 | #ece6dc | Hintergrund jeder Seite, jeder Story und jedes Logos. Nacht ist der Normalfall, Papier nur für Druck und helle Flächen. |
| `flaeche` | #0f0e0d | #e2dbcf | Nachrichtenkarten, Dialoge, Kacheln auf `grund`. |
| `linie` | #23211f | #c9c0b2 | Haarlinien und Kartenränder, immer 1px. Trennt, trägt keine Bedeutung. |
| `schrift` | #d4cfc7 | #16120f | Nachrichtentext, Überschriften und Wortmarke auf `grund` und `flaeche`. |
| `nebel` | #8a847c | #5f5850 | Labels, Metazeilen, Platzhalter und die 0711 der Wortmarke auf `grund` und `flaeche`. |
| `nebel-dunkel` | #5e5952 | #7a7268 | Leiseste Ebene: Feldbeschriftungen wie AN: und ORT:. Erreicht auf `grund` nur 2,9:1 (Nacht), deshalb nie für Text, den man lesen muss, und nie unter 11px. |
| `bernstein` | #c88a4b | #8a531f | Die Markenfarbe: der glimmende Punkt, der Schreiben-Knopf, aktive Filter, Links. Als Text auf `grund` und `flaeche` lesbar (6,9:1 Nacht, 5,1:1 Papier). |
| `on-bernstein` | #080808 | #ece6dc | Schrift auf einer voll bernsteinfarbenen Fläche, z. B. Knopf im Hover. |
| `stimmung-honig` | #e3a35f | #93591a | Stimmungsfarbe: warm, vertraut, Kerzenlicht. Rand oben an der Karte, Strich an der Blase, Kategorie-Tag, Schein in der Story. Lesbar auch als Text. |
| `stimmung-koralle` | #ef8a6f | #b0452b | Stimmungsfarbe: Sehnsucht, Herzklopfen, Hitze. Rand oben an der Karte, Strich an der Blase, Kategorie-Tag, Schein in der Story. Lesbar auch als Text. |
| `stimmung-rose` | #ec9bb0 | #a6405f | Stimmungsfarbe: Verliebtheit, Zärtlichkeit, rote Wangen. Rand oben an der Karte, Strich an der Blase, Kategorie-Tag, Schein in der Story. Lesbar auch als Text. |
| `stimmung-flieder` | #b39af0 | #6a4bb0 | Stimmungsfarbe: Nacht, Traum, das Ungewisse. Rand oben an der Karte, Strich an der Blase, Kategorie-Tag, Schein in der Story. Lesbar auch als Text. |
| `stimmung-abendblau` | #82aee8 | #2f62a6 | Stimmungsfarbe: Abstand, Ferne, Regen, blaue Stunde. Rand oben an der Karte, Strich an der Blase, Kategorie-Tag, Schein in der Story. Lesbar auch als Text. |
| `stimmung-salbei` | #8fc7a6 | #2f7550 | Stimmungsfarbe: Ruhe, Heimweh, ein Nachmittag im Park. Rand oben an der Karte, Strich an der Blase, Kategorie-Tag, Schein in der Story. Lesbar auch als Text. |

### Schrift

| Stil | Schrift | Größe | Wofür |
| --- | --- | --- | --- |
| `wortmarke` | Ungesagt Brief (kursiv) | 96px | Nur für den Namen selbst und große Plakatzeilen. Immer kursiv, immer klein geschrieben. |
| `titel` | Cormorant Garamond | 48px | Seitentitel und Dialogtitel. |
| `nachricht-gross` | Cormorant Garamond | 30px | Eine einzelne Nachricht im Fokus: Zufallsnachricht, Story, Plakat. |
| `nachricht` | Cormorant Garamond | 19px | Nachrichtentext in der Karte. |
| `zitat` | Ungesagt Brief (kursiv) | 22px | Kursive Zwischenzeilen, z. B. unter der Karte in der Story. |
| `label` | Space Mono | 11px | Feldnamen, Knöpfe, Filter, Fußzeilen. Immer in Großbuchstaben, weit gesperrt. |
| `meta` | Space Mono | 12px | Empfänger und Ort in der Karte. |
| `fliesstext` | Space Mono | 14px | Erklärtexte, Intro, Datenschutz. |
| `vorwahl` | Space Mono | 20px | Die Vorwahl neben der Wortmarke und als Stempelzahl. |

### Abstände und Ecken

| Token | Wert | Wofür |
| --- | --- | --- |
| `abstand-1` | 4px | Zwischen Label und Wert in einer Zeile. |
| `abstand-2` | 8px | Zwischen Chips, zwischen Zeilen im Kartenkopf. |
| `abstand-3` | 16px | Innenabstand von Karten und Abstand zwischen Karten. |
| `abstand-4` | 24px | Innenabstand von Dialogen. |
| `abstand-5` | 32px | Seitenränder. |
| `abstand-6` | 64px | Schutzraum um das Logo bei 200px Breite (siehe README). |
| `kante` | 0px | Karten, Knöpfe, Felder, Dialoge. Die Oberfläche hat Kanten, keine Rundungen. |
| `blase` | 24px | Nur für die Sprechblase (Signet, Story-Motiv). Nie für Karten oder Knöpfe. |
| `punkt` | 9999px | Der glimmende Punkt, Kartenmarker, Farbwähler. |
| `glimmen` | 0 0 22px rgba(200, 138, 75, 0.35) | Hover auf dem Schreiben-Knopf und auf Karten (dort in der Stimmungsfarbe). |
| `glimmen-punkt` | 0 0 10px 3px rgba(200, 138, 75, 0.9) | Der Punkt in Logo, Marker und Kopfzeile. |

Die Schriftdateien liegen im Ordner `fonts/` der Website. Alle drei Schriften stehen unter der SIL Open Font License.

## Logo-Dateien

**Wortmarke Nacht** · [ungesagt-wortmarke-nacht.svg](logos/ungesagt-wortmarke-nacht.svg)

<img src="logos/ungesagt-wortmarke-nacht.svg" alt="Wortmarke Nacht" height="120">

**Wortmarke Papier** · [ungesagt-wortmarke-papier.svg](logos/ungesagt-wortmarke-papier.svg)

<img src="logos/ungesagt-wortmarke-papier.svg" alt="Wortmarke Papier" height="120">

**Lockup** · [ungesagt-lockup-nacht.svg](logos/ungesagt-lockup-nacht.svg)

<img src="logos/ungesagt-lockup-nacht.svg" alt="Lockup" height="120">

**Signet Nacht** · [ungesagt-signet-nacht.svg](logos/ungesagt-signet-nacht.svg)

<img src="logos/ungesagt-signet-nacht.svg" alt="Signet Nacht" height="120">

**Signet Papier** · [ungesagt-signet-papier.svg](logos/ungesagt-signet-papier.svg)

<img src="logos/ungesagt-signet-papier.svg" alt="Signet Papier" height="120">

**Stempel Nacht** · [ungesagt-stempel-nacht.svg](logos/ungesagt-stempel-nacht.svg)

<img src="logos/ungesagt-stempel-nacht.svg" alt="Stempel Nacht" height="120">

**Stempel Papier** · [ungesagt-stempel-papier.svg](logos/ungesagt-stempel-papier.svg)

<img src="logos/ungesagt-stempel-papier.svg" alt="Stempel Papier" height="120">

**Stempel Adresse** · [ungesagt-stempel-adresse-nacht.svg](logos/ungesagt-stempel-adresse-nacht.svg)

<img src="logos/ungesagt-stempel-adresse-nacht.svg" alt="Stempel Adresse" height="120">

**Favicon** · [ungesagt-favicon.svg](logos/ungesagt-favicon.svg)

<img src="logos/ungesagt-favicon.svg" alt="Favicon" height="120">

**Wortmarke einfarbig** · [ungesagt-wortmarke-einfarbig.svg](logos/ungesagt-wortmarke-einfarbig.svg)

<img src="logos/ungesagt-wortmarke-einfarbig.svg" alt="Wortmarke einfarbig" height="120">

**Signet einfarbig** · [ungesagt-signet-einfarbig.svg](logos/ungesagt-signet-einfarbig.svg)

<img src="logos/ungesagt-signet-einfarbig.svg" alt="Signet einfarbig" height="120">


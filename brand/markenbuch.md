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
| `ungesagt-wortmarke-nacht.svg` | Standard: Website-Kopf, Story, Plakat auf dunklem Grund |
| `ungesagt-wortmarke-papier.svg` | Druck, helle Flächen |
| `ungesagt-lockup-nacht.svg` | Signet und Wortmarke zusammen, z. B. Instagram-Banner, Flyer-Fuß |
| `ungesagt-signet-nacht.svg` / `-papier.svg` | Profilbild, App-Icon, kleine Flächen |
| `ungesagt-stempel-nacht.svg` / `-papier.svg` | Poststempel „Ungesagt · nicht zugestellt · Stuttgart 0711“ für Sticker, Story-Ecke, Merch |
| `ungesagt-favicon.svg` | Browser-Tab, ohne *u*, damit es bei 16px lesbar bleibt |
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

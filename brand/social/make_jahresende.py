"""Jahresend-Kampagne „Was hast du 2026 nicht gesagt?“: drei Posts (4:5) und zwei Storys (9:16).
Nutzt Farben, Schriften und Bausteine aus make_instagram.py.

Aufruf:  python brand/social/make_jahresende.py <Zielordner>
"""
import sys
from make_instagram import (page, seal, glow, KOPF, FUSS, URL, NACHT, FLAECHE, LINIE, SCHRIFT, NEBEL, BERN,
                            TINTE, NEBEL_H, KORALLE, PAPIER, HONIG, render)

# ---------------------------------------------------------------- Post 1 · Die Frage (Koralle)
j1 = page(1080, 1350, KORALLE, f'''
{KOPF(TINTE)}
<p class="label" style="position:absolute;left:84px;top:250px;font-size:26px;color:{TINTE};letter-spacing:.3em">Bevor das Jahr vorbei ist</p>
<p class="serif" style="position:absolute;left:84px;right:60px;top:330px;font-size:168px;line-height:.9;color:{TINTE}">Was hast du 2026 <i>nicht gesagt?</i></p>
<p class="mono" style="position:absolute;left:84px;right:84px;top:1010px;font-size:32px;line-height:1.55;color:{TINTE}">Schreib es auf. Anonym, an jemanden aus Stuttgart.</p>
{FUSS(TINTE)}''')

# ---------------------------------------------------------------- Post 2 · Drei Fragen (Nacht)
def frage(nr, text):
    return (f'<div style="display:flex;gap:34px;align-items:baseline;border-top:2px solid {LINIE};padding:40px 0">'
            f'<span class="label" style="font-size:24px;color:{BERN};flex:none">{nr}</span>'
            f'<span class="serif" style="font-size:66px;line-height:1.05;color:{SCHRIFT}">{text}</span></div>')

j2 = page(1080, 1350, NACHT, f'''
{KOPF(NEBEL)}
<div style="position:absolute;left:84px;right:84px;top:230px">
  <p class="label" style="font-size:26px;color:{BERN};letter-spacing:.3em">Ungesagt 2026</p>
  <p class="serif" style="font-size:96px;line-height:1;color:{SCHRIFT};margin:34px 0 56px">Drei Fragen <i>vor Silvester.</i></p>
  {frage('01', 'Wem wolltest du <i>danke</i> sagen?')}
  {frage('02', 'Nach wem hättest du dich <i>umdrehen</i> sollen?')}
  {frage('03', 'Was tut dir <i>leid</i>, und du hast es nie gesagt?')}
</div>
{FUSS(NEBEL)}''')

# ---------------------------------------------------------------- Post 3 · Nimm es nicht mit (Papier + Siegel)
j3 = page(1080, 1350, PAPIER, f'''
{KOPF(TINTE)}
<div style="position:absolute;left:0;right:0;top:190px;display:flex;justify-content:center">{seal(560)}</div>
<p class="serif" style="position:absolute;left:84px;right:84px;top:820px;font-size:104px;line-height:.98;color:{TINTE};text-align:center">
Nimm es nicht mit<br><i>ins neue Jahr.</i></p>
<p class="mono" style="position:absolute;left:84px;right:84px;top:1080px;font-size:30px;line-height:1.5;color:{TINTE};text-align:center">
Lass es in Stuttgart. Auf der Karte.</p>
{FUSS(TINTE)}''')

# ---------------------------------------------------------------- Storys (Platz für Frage- bzw. Link-Sticker)
# Leerer Platz unter dem Text: dort kommt in der App der Frage- bzw. Link-Sticker hin.
PLATZ = lambda txt, col: '<div style="margin-top:80px;height:340px"></div>'

s1 = page(1080, 1920, KORALLE, f'''
<div class="label" style="position:absolute;left:96px;right:96px;top:210px;display:flex;justify-content:space-between;font-size:24px;color:{TINTE}">
  <span>Ungesagt // 0711</span><span>Bis Silvester</span></div>
<div style="position:absolute;left:96px;right:96px;top:470px">
  <p class="serif" style="font-size:150px;line-height:.92;color:{TINTE}">Was hast du 2026 <i>nicht gesagt?</i></p>
  <p class="mono" style="font-size:36px;line-height:1.6;color:{TINTE};margin-top:56px">Schick es mir hier. Anonym.</p>
  {PLATZ('Hier den Frage-Sticker hinsetzen', TINTE)}
</div>
<p class="mono" style="position:absolute;left:96px;right:96px;bottom:260px;font-size:30px;color:{TINTE}">{URL}</p>''')

s2 = page(1080, 1920, NACHT, f'''
<div class="label" style="position:absolute;left:96px;right:96px;top:210px;display:flex;justify-content:space-between;font-size:24px;color:{NEBEL}">
  <span>Ungesagt // 0711</span><span>Bis Silvester</span></div>
<div style="position:absolute;left:96px;right:96px;top:520px">
  <p class="serif" style="font-size:132px;line-height:.96;color:{SCHRIFT}">Nimm es nicht mit <i>ins neue Jahr.</i></p>
  <p class="mono" style="font-size:36px;line-height:1.6;color:{SCHRIFT};margin-top:56px">Schreib die Nachricht, die du nie abgeschickt hast. Sie bleibt in Stuttgart, auf der Karte.</p>
  {PLATZ('Hier den Link-Sticker hinsetzen', SCHRIFT)}
</div>
<p class="mono" style="position:absolute;left:96px;right:96px;bottom:260px;font-size:30px;color:{NEBEL}">{URL}</p>''')

JOBS = [('Jahresende_Post-1_Was-hast-du-nicht-gesagt', j1, 1080, 1350),
        ('Jahresende_Post-2_Drei-Fragen', j2, 1080, 1350),
        ('Jahresende_Post-3_Nimm-es-nicht-mit', j3, 1080, 1350),
        ('Jahresende_Story-1_Frage-Sticker', s1, 1080, 1920),
        ('Jahresende_Story-2_Link-Sticker', s2, 1080, 1920)]

if __name__ == '__main__':
    render(JOBS, sys.argv[1])

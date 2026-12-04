"""Instagram-Bilder für Ungesagt 0711: drei Start-Posts (4:5), Story-Bilder für die Highlights (9:16),
Highlight-Cover und Profilbild. Gleiche Farben und Schriften wie Website und Sticker.

Aufruf:  python brand/social/make_instagram.py <Zielordner>
(Andere Skripte importieren page(), seal(), glow(), render() usw. von hier.)
Braucht: Google Chrome (rendert die PNGs).
"""
import math, os, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
BRAND = os.path.dirname(HERE)
ROOT = os.path.dirname(BRAND)
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
F = 'file://' + os.path.join(ROOT, 'fonts') + '/'
L = 'file://' + os.path.join(BRAND, 'logos') + '/'
URL = 'ungesagt0711.de'

NACHT, FLAECHE, LINIE, SCHRIFT, NEBEL, BERN = '#080808', '#0f0e0d', '#23211f', '#d4cfc7', '#8a847c', '#c88a4b'
TINTE, NEBEL_H = '#16120f', '#5f5850'
KORALLE, ROSE, ABENDBLAU, PAPIER, HONIG = '#ef8a6f', '#ec9bb0', '#82aee8', '#ece6dc', '#e3a35f'

BASE = f'''
@font-face{{font-family:"Cormorant Garamond";src:url({F}cormorant-garamond-400-normal.woff2)}}
@font-face{{font-family:"Cormorant Garamond";font-style:italic;src:url({F}cormorant-garamond-400-italic.woff2)}}
@font-face{{font-family:"Space Mono";src:url({F}space-mono-400-normal.woff2)}}
*{{margin:0;padding:0;box-sizing:border-box}}
.serif{{font-family:"Cormorant Garamond",Georgia,serif;font-weight:400}}
.mono{{font-family:"Space Mono",monospace;font-weight:400}}
.label{{font-family:"Space Mono",monospace;text-transform:uppercase;letter-spacing:.22em}}
'''

def page(w, h, bg, body, css=''):
    return (f'<!doctype html><html lang="de"><head><meta charset="utf-8"><style>{BASE}'
            f'body{{width:{w}px;height:{h}px;overflow:hidden;background:{bg};position:relative}}{css}</style></head>'
            f'<body>{body}</body></html>')

def glow(d, rgb, halo, bg=(8, 8, 8), extra=''):
    """Leuchtpunkt aus deckenden Kreisen, wie auf den Stickern."""
    mix = lambda t: '#' + ''.join(f'{round(c * t + k * (1 - t)):02x}' for c, k in zip(rgb, bg))
    w = d + 2 * halo
    rings = ''.join(f'<circle cx="{w/2}" cy="{w/2}" r="{d/2 + halo * (1 - i / 24):.2f}" fill="{mix(.6 * (i / 24) ** 1.6)}"/>' for i in range(24))
    return (f'<svg viewBox="0 0 {w} {w}" style="width:{w}px;height:{w}px;display:inline-block;flex:none;{extra}">'
            f'{rings}<circle cx="{w/2}" cy="{w/2}" r="{d/2}" fill="{mix(1)}"/></svg>')

def seal(size, ink=TINTE):
    """Siegel „ungesagt ≠ ungefühlt“ wie Sticker C (gleiche Geometrie, Einheiten 0–46)."""
    c, mid_r, fs, ls = 23, 17.9, 3.1, .75
    r = mid_r - .35 * fs
    L_ = 2 * math.pi * r
    words = ('UNGESAGTO711.DE', 'STUTTGART', 'O711')
    adv = .612 * fs + ls
    w = [len(t) * adv - ls for t in words]
    g = (L_ - sum(w)) / len(words)
    pos, txt, dots = L_ / 4 - w[0] / 2, '', ''
    for t, wi in zip(words, w):
        txt += (f'<text font-family="Space Mono" font-size="{fs}" letter-spacing="{ls}" fill="{ink}">'
                f'<textPath href="#ring" startOffset="{pos:.3f}">{t}</textPath></text>')
        phi = math.pi + (pos + wi + g / 2) / r
        dots += f'<circle cx="{c + mid_r * math.cos(phi):.3f}" cy="{c + mid_r * math.sin(phi):.3f}" r=".24" fill="{ink}"/>'
        pos += wi + g
    path = f'<path id="ring" d="M{c},{c} m-{r:.3f},0 a{r:.3f},{r:.3f} 0 1,1 {2*r:.3f},0 a{r:.3f},{r:.3f} 0 1,1 -{2*r:.3f},0" fill="none"/>'
    return (f'<svg viewBox="0 0 46 46" style="width:{size}px;height:{size}px">'
            f'<circle cx="23" cy="23" r="21.6" fill="none" stroke="{ink}" stroke-width=".35"/>'
            f'<circle cx="23" cy="23" r="14.2" fill="none" stroke="{ink}" stroke-width=".35"/>{path}{txt}{dots}'
            f'<text x="23" y="18.1" text-anchor="middle" font-family="Cormorant Garamond" font-style="italic" font-size="6.2" fill="{ink}">ungesagt</text>'
            f'<text x="23" y="23.9" text-anchor="middle" font-family="Cormorant Garamond" font-size="6.4" fill="{ink}">≠</text>'
            f'<text x="23" y="29.1" text-anchor="middle" font-family="Cormorant Garamond" font-style="italic" font-size="6.2" fill="{ink}">ungefühlt</text></svg>')

KOPF = lambda col: (f'<div class="label" style="position:absolute;left:84px;right:84px;top:76px;display:flex;justify-content:space-between;'
                    f'font-size:22px;color:{col}"><span>Ungesagt // 0711</span><span>Stuttgart</span></div>')
FUSS = lambda col, txt='Link in Bio': (f'<div class="mono" style="position:absolute;left:84px;right:84px;bottom:72px;display:flex;justify-content:space-between;'
                                       f'font-size:24px;color:{col}"><span>{URL}</span><span>{txt}</span></div>')
GLOW_B = glow(22, (200, 138, 75), 16, extra='vertical-align:-10px;margin:-16px 0 -16px -6px')

# ---------------------------------------------------------------- Post 1 · Siegel (Rosé)
post1 = page(1080, 1350, ROSE, f'''
{KOPF(TINTE)}
<div style="position:absolute;left:0;right:0;top:170px;display:flex;justify-content:center">{seal(820)}</div>
<p class="serif" style="position:absolute;left:84px;right:84px;top:1040px;font-size:52px;line-height:1.1;color:{TINTE};text-align:center">
Nachrichten an Menschen aus Stuttgart,<br><i>die nie abgeschickt wurden.</i></p>
{FUSS(TINTE)}''')

# ---------------------------------------------------------------- Post 2 · Karussell „So funktioniert's“ (Nacht)
def slide(nr, kicker, head, body, extra=''):
    return page(1080, 1350, NACHT, f'''
{KOPF(NEBEL)}
<div style="position:absolute;left:84px;right:84px;top:250px">
  <p class="label" style="font-size:26px;color:{BERN};letter-spacing:.3em">{kicker}</p>
  <p class="serif" style="font-size:112px;line-height:.98;color:{SCHRIFT};margin-top:40px">{head}</p>
  <p class="mono" style="font-size:32px;line-height:1.6;color:{SCHRIFT};margin-top:56px;max-width:840px">{body}</p>
  {extra}
</div>
<div class="mono" style="position:absolute;left:84px;right:84px;bottom:72px;display:flex;justify-content:space-between;font-size:24px;color:{NEBEL}">
  <span>{URL}</span><span>{nr} / 4</span></div>''')

KARTE = (f'<div style="margin-top:64px;border:2px solid {LINIE};background:{FLAECHE};border-radius:18px;padding:34px 40px;max-width:840px">'
         f'<p class="label" style="font-size:20px;color:{NEBEL}">An: <span style="color:{SCHRIFT};letter-spacing:.14em">Die mit dem gelben Schal</span></p>'
         f'<p class="serif" style="font-size:44px;line-height:1.2;color:{SCHRIFT};margin-top:18px"><i>Was du nie gesagt hast …</i></p>'
         f'<p class="label" style="font-size:18px;color:{BERN};margin-top:22px;text-align:right">Nicht zugestellt {GLOW_B}</p></div>')
SUCHE = (f'<div style="margin-top:64px;display:flex;align-items:center;gap:22px;background:{SCHRIFT};border-radius:60px;padding:26px 40px;max-width:840px">'
         f'<svg viewBox="0 0 10 10" style="width:40px;height:40px"><circle cx="4.2" cy="4.2" r="3" fill="none" stroke="{TINTE}" stroke-width="1.2"/>'
         f'<line x1="6.4" y1="6.4" x2="9.2" y2="9.2" stroke="{TINTE}" stroke-width="1.4" stroke-linecap="round"/></svg>'
         f'<span class="mono" style="font-size:34px;color:{NEBEL_H}">Für wen ist es?</span>'
         f'<span style="display:inline-block;width:3px;height:44px;background:{TINTE}"></span></div>')
KNOPF = (f'<div style="margin-top:64px;display:inline-flex;align-items:center;gap:20px;border:2px solid {SCHRIFT};border-radius:60px;padding:22px 40px">'
         f'<span class="label" style="font-size:26px;color:{SCHRIFT}">Das bin ich</span>{glow(18, (239, 138, 111), 12)}</div>')

post2 = [
    slide(1, 'So funktioniert’s', '<i>Für die Nachricht, die du nie abgeschickt hast.</i>',
          'Und für die Person, nach der du dich nicht umgedreht hast.',
          f'<p class="label" style="font-size:24px;color:{NEBEL};margin-top:90px">Wischen →</p>'),
    slide(2, '01 · Schreiben', 'Schreib sie <i>trotzdem.</i>',
          'An wen, wo ihr euch begegnet seid, was du nie gesagt hast. Anonym, ohne Konto.', KARTE),
    slide(3, '02 · Finden', 'Such deinen <i>Namen.</i>',
          'Die Nachrichten liegen auf einer Karte von Stuttgart. Such nach deinem Namen oder einem Ort.', SUCHE),
    slide(4, '03 · Das bin ich', 'Du glaubst, du bist <i>gemeint?</i>',
          'Wenn Antworten erlaubt sind, drück „Das bin ich“. Kontakt gibt es erst, wenn ihr beide zustimmt.', KNOPF),
]

# ---------------------------------------------------------------- Post 3 · Such deinen Namen (Abendblau)
post3 = page(1080, 1350, ABENDBLAU, f'''
{KOPF(TINTE)}
<p class="serif" style="position:absolute;left:84px;top:230px;font-size:240px;line-height:.82;color:{TINTE};letter-spacing:-.01em">Such<br>deinen<br><i>Namen.</i></p>
<div style="position:absolute;left:84px;right:84px;top:930px;display:flex;align-items:center;gap:22px;background:#ffffff;border-radius:60px;padding:28px 40px">
  <svg viewBox="0 0 10 10" style="width:42px;height:42px"><circle cx="4.2" cy="4.2" r="3" fill="none" stroke="{TINTE}" stroke-width="1.2"/>
  <line x1="6.4" y1="6.4" x2="9.2" y2="9.2" stroke="{TINTE}" stroke-width="1.4" stroke-linecap="round"/></svg>
  <span class="mono" style="font-size:36px;color:{NEBEL_H}">Für wen ist es?</span>
  <span style="display:inline-block;width:3px;height:46px;background:{TINTE}"></span></div>
<p class="mono" style="position:absolute;left:84px;right:84px;top:1090px;font-size:30px;line-height:1.5;color:{TINTE}">Vielleicht hat dir jemand geschrieben.</p>
{FUSS(TINTE)}''')

# ---------------------------------------------------------------- Storys für die Highlights (9:16)
def story(bg, ink, sub, kicker, head, body, extra='', accent=BERN):
    return page(1080, 1920, bg, f'''
<div class="label" style="position:absolute;left:96px;right:96px;top:210px;display:flex;justify-content:space-between;font-size:24px;color:{sub}">
  <span>Ungesagt // 0711</span><span>{kicker}</span></div>
<div style="position:absolute;left:96px;right:96px;top:520px">
  <p class="serif" style="font-size:124px;line-height:.98;color:{ink}">{head}</p>
  <p class="mono" style="font-size:36px;line-height:1.6;color:{ink};margin-top:64px">{body}</p>
  {extra}
</div>
<p class="mono" style="position:absolute;left:96px;right:96px;bottom:260px;font-size:30px;color:{sub}">{URL}</p>''')

stories = {
    'So-gehts_1': story(NACHT, SCHRIFT, NEBEL, 'So geht’s', 'Schreib sie <i>trotzdem.</i>',
                        'Eine Nachricht an jemanden aus Stuttgart: an wen, wo, was du nie gesagt hast. Anonym, ohne Konto.', KARTE),
    'So-gehts_2': story(NACHT, SCHRIFT, NEBEL, 'So geht’s', 'Such deinen <i>Namen.</i>',
                        'Alle Nachrichten liegen auf einer Karte von Stuttgart. Such nach deinem Namen oder nach einem Ort.', SUCHE),
    'Das-bin-ich_1': story(NACHT, SCHRIFT, NEBEL, 'Das bin ich', 'Du glaubst, du bist <i>gemeint?</i>',
                           'Hat die Person Antworten erlaubt, steht unter der Nachricht „Das bin ich“. Drück drauf und zeig, dass du gemeint bist.', KNOPF),
    'Das-bin-ich_2': story(NACHT, SCHRIFT, NEBEL, 'Das bin ich', 'Erst wenn <i>ihr beide</i> wollt.',
                           'Die Person, die geschrieben hat, entscheidet, ob du gemeint bist. Kontaktdaten seht ihr erst, wenn ihr beide sie freigebt.'),
    'Ueber_1': story(ROSE, TINTE, TINTE, 'Über', 'Ungesagt <i>≠</i> ungefühlt.',
                     'Ungesagt 0711 ist ein anonymes Archiv für Stuttgart: für Sätze, die nie abgeschickt wurden, und Begegnungen, die zu kurz waren.<br><br>Inspiriert von The Unsent Project von Rora Blue.'),
}

# ---------------------------------------------------------------- Highlight-Cover (Instagram zeigt nur den Kreis in der Mitte)
def cover(icon, word):
    return page(1080, 1920, NACHT, f'''
<div style="position:absolute;left:0;right:0;top:0;bottom:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:40px">
  {icon}
  <p class="label" style="font-size:34px;color:{SCHRIFT};letter-spacing:.3em">{word}</p></div>''')

STIFT = (f'<svg viewBox="0 0 24 24" style="width:220px;height:220px"><path d="M4 20 L5.2 15.2 L15.6 4.8 A1.7 1.7 0 0 1 18 4.8 L19.2 6 A1.7 1.7 0 0 1 19.2 8.4 '
         f'L8.8 18.8 Z" fill="none" stroke="{SCHRIFT}" stroke-width="1.1" stroke-linejoin="round"/><line x1="13.8" y1="6.6" x2="17.4" y2="10.2" stroke="{SCHRIFT}" stroke-width="1.1"/></svg>')
covers = {
    'Cover_So-gehts': cover(STIFT, 'So geht’s'),
    'Cover_Das-bin-ich': cover(glow(110, (239, 138, 111), 70), 'Das bin ich'),
    'Cover_Ueber': cover(f'<span class="serif" style="font-size:200px;line-height:1;color:{SCHRIFT}">≠</span>', 'Über'),
}

# ---------------------------------------------------------------- Profilbild (Signet)
# Instagram schneidet rund zu: Signet auf 80 % verkleinert und auf die Mitte von Blase + Punkt gesetzt
profil = page(1080, 1080, NACHT, f'<img src="{L}ungesagt-signet-nacht.svg" style="position:absolute;left:80px;top:100px;width:860px;height:860px">')

JOBS = [('Post-1_Siegel', post1, 1080, 1350), ('Post-3_Such-deinen-Namen', post3, 1080, 1350), ('Profilbild', profil, 1080, 1080)]
JOBS += [(f'Post-2_So-funktionierts_{i + 1}', s, 1080, 1350) for i, s in enumerate(post2)]
JOBS += [(f'Story_{k}', v, 1080, 1920) for k, v in stories.items()]
JOBS += [(k, v, 1080, 1920) for k, v in covers.items()]

def render(jobs, dest):
    os.makedirs(dest, exist_ok=True)
    for name, html, w, h in jobs:
        _shot(name, html, w, h, dest)

def _shot(name, html, w, h, dest):
    with tempfile.NamedTemporaryFile('w', suffix='.html', delete=False, encoding='utf-8') as fh:
        fh.write(html); tmp = fh.name
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files',
                    '--virtual-time-budget=4000', '--force-device-scale-factor=1', f'--window-size={w},{h}',
                    '--screenshot=' + os.path.join(dest, name + '.png'), 'file://' + tmp],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    os.unlink(tmp)
    print('ok', name)

if __name__ == '__main__':
    render(JOBS, sys.argv[1])

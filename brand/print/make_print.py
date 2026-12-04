"""Druckvorlagen für Ungesagt 0711: drei A4-Plakate und fünf eckige Sticker (5 × 5 cm) mit QR-Code.

Aufruf:  python brand/print/make_print.py <Zielordner>
Braucht: segno (QR-Code) und Google Chrome (rendert PDF und PNG).
"""
import os, re, subprocess, sys, tempfile
import segno

HERE = os.path.dirname(os.path.abspath(__file__))
BRAND = os.path.dirname(HERE)
ROOT = os.path.dirname(BRAND)
DEST = sys.argv[1]
os.makedirs(os.path.join(DEST, 'Vorschau'), exist_ok=True)
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
URL = 'ungesagt0711.de'

F = 'file://' + os.path.join(ROOT, 'fonts') + '/'
L = 'file://' + os.path.join(BRAND, 'logos') + '/'

NACHT, FLAECHE, LINIE, SCHRIFT, NEBEL, BERN = '#080808', '#0f0e0d', '#23211f', '#d4cfc7', '#8a847c', '#c88a4b'
TINTE, NEBEL_H, BERN_T = '#16120f', '#5f5850', '#8a531f'

def qr(dark, light='transparent', scale=6):
    q = segno.make(f'https://{URL}/', error='m')
    return q.svg_inline(dark=dark, light=None if light == 'transparent' else light, scale=scale, border=0, omitsize=True)


def glow_dot(d, rgb, halo, extra='', bg=(8, 8, 8)):
    """Leuchtpunkt als reine Vektorgrafik: deckende Kreise in Abstufungen, ohne Transparenz
    und ohne Verlauf. So bleibt er im PDF/X-1a scharf und wird nicht gerastert."""
    mix = lambda t: '#' + ''.join(f'{round(c * t + k * (1 - t)):02x}' for c, k in zip(rgb, bg))
    w = d + 2 * halo
    r0, steps = d / 2, 24
    rings = ''.join(f'<circle cx="{w/2:.3f}" cy="{w/2:.3f}" r="{r0 + halo * (1 - i / steps):.3f}" fill="{mix(.6 * (i / steps) ** 1.6)}"/>'
                    for i in range(steps))
    return (f'<svg viewBox="0 0 {w:.3f} {w:.3f}" style="display:inline-block;width:{w}mm;height:{w}mm;margin:-{halo}mm;flex:none;{extra}">'
            f'{rings}<circle cx="{w/2:.3f}" cy="{w/2:.3f}" r="{r0:.3f}" fill="{mix(1)}"/></svg>')

BASE = f'''
@font-face{{font-family:"Cormorant Garamond";src:url({F}cormorant-garamond-400-normal.woff2)}}
@font-face{{font-family:"Cormorant Garamond";font-style:italic;src:url({F}cormorant-garamond-400-italic.woff2)}}
@font-face{{font-family:"Space Mono";src:url({F}space-mono-400-normal.woff2)}}
*{{box-sizing:border-box;margin:0;padding:0}}
html{{-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.serif{{font-family:"Cormorant Garamond",Georgia,serif;font-weight:400}}
.mono{{font-family:"Space Mono",monospace;font-weight:400}}
.label{{font-family:"Space Mono",monospace;text-transform:uppercase;letter-spacing:.22em}}
.qr svg{{width:100%;height:auto;display:block}}
'''

# ---------------------------------------------------------------- Plakate
def a4(css, body, bg):
    return f'''<!doctype html><html lang="de"><head><meta charset="utf-8"><style>{BASE}
@page{{size:210mm 297mm;margin:0}}
body{{width:210mm;height:297mm;overflow:hidden;background:{bg};position:relative}}
{css}</style></head><body>{body}</body></html>'''

# 1 · GESUCHT – Abreißzettel (hell, druckt auf jedem Drucker)
strips = ''.join(f'<div class="strip"><span class="mono u">{URL}</span><span class="label s">Nachricht abholen</span></div>' for _ in range(8))
gesucht = a4(f'''
.page{{position:absolute;inset:0;padding:16mm 16mm 0;color:{TINTE}}}
.top{{display:flex;align-items:center;gap:3mm;font-size:8pt;color:{NEBEL_H}}}
.top img{{width:9mm}}
.kicker{{margin-top:22mm;font-size:13pt;color:{BERN_T};letter-spacing:.5em}}
h1{{margin-top:6mm;font-size:50pt;line-height:1.02;font-style:italic;max-width:170mm}}
.body{{margin-top:10mm;display:flex;gap:10mm;align-items:flex-start}}
.body p{{font-size:10.5pt;line-height:1.75;max-width:112mm;color:{TINTE}}}
.body p + p{{margin-top:4mm}}
.qrbox{{width:40mm;flex:none;text-align:center}}
.qrbox .label{{display:block;margin-top:3mm;font-size:6.5pt;color:{NEBEL_H}}}
.dot{{display:inline-block;width:2.2mm;height:2.2mm;border-radius:50%;background:{BERN_T};margin-left:1.5mm;vertical-align:.4mm}}
.strips{{position:absolute;left:0;right:0;bottom:0;height:62mm;display:flex;border-top:.3mm dashed {TINTE}}}
.strip{{flex:1;border-left:.3mm dashed {TINTE};display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2mm;writing-mode:vertical-rl;transform:rotate(180deg)}}
.strip:first-child{{border-left:none}}
.strip .u{{font-size:10pt}} .strip .s{{font-size:6pt;color:{NEBEL_H};letter-spacing:.18em}}
.scissors{{position:absolute;bottom:62mm;left:6mm;transform:translateY(50%);background:#fff;padding:0 1.5mm;font-size:12pt}}
.ex{{margin-top:16mm;border-top:.3mm solid #d8d2c8;padding-top:7mm}}
.ex .to{{font-size:7.5pt;color:{NEBEL_H}}} .ex .to b{{font-weight:400;color:{TINTE};letter-spacing:.14em}}
.ex .b{{margin-top:3mm;border:.35mm solid {TINTE};border-left:1mm solid {BERN_T};border-radius:5mm;padding:5mm 7mm;max-width:150mm}}
.ex .b p{{font-size:19pt;line-height:1.2}}
.ex .st{{margin-top:2mm;max-width:150mm;text-align:right;font-size:6.5pt;color:{BERN_T}}}
''', f'''<div class="page">
<div class="top label"><img src="{L}ungesagt-signet-papier-transparent.svg">Ungesagt // 0711</div>
<div class="label kicker">Gesucht</div>
<h1 class="serif">Die Person, nach der du dich nicht umgedreht hast.</h1>
<div class="body">
 <div>
  <p class="mono">Vielleicht hat sie dir etwas hinterlassen. Auf {URL} stehen Nachrichten an Menschen aus Stuttgart, die nie abgeschickt wurden. Anonym, ohne Konto.</p>
  <p class="mono">Such nach deinem Namen. Oder schreib selbst eine. An die aus der U14, an deinen Ex, an die Person aus der Bib.<span class="dot"></span></p>
 </div>
 <div class="qrbox"><div class="qr">{qr(TINTE)}</div><span class="label">Scannen &amp; lesen</span></div>
</div>
<div class="ex"><div class="label to">Zum Beispiel · An: <b>Die mit dem Glühweinfleck</b></div><div class="b"><p class="serif">Falls du das liest: Der nächste Glühwein geht auf mich.</p></div><div class="label st">Nicht zugestellt ●</div></div>
</div>
<span class="scissors mono">✂</span>
<div class="strips">{strips}</div>''', '#ffffff')

# 2 · NICHT ZUGESTELLT (dunkel, Statement)
zugestellt = a4(f'''
.page{{position:absolute;inset:0;padding:18mm;color:{SCHRIFT}}}
.top{{display:flex;justify-content:space-between;align-items:center;font-size:8pt;color:{NEBEL}}}
.top img{{width:11mm}}
.chat{{margin-top:34mm;margin-left:10mm}}
.to{{font-size:9pt;color:{NEBEL}}} .to b{{font-weight:400;color:{SCHRIFT};letter-spacing:.14em}}
.bubble{{margin-top:5mm;background:{FLAECHE};border:.3mm solid {LINIE};border-radius:7mm;padding:10mm 12mm;width:150mm;position:relative;border-left:1mm solid {BERN}}}
.bubble p{{font-size:34pt;line-height:1.18}}
.state{{margin-top:4mm;width:150mm;text-align:right;font-size:8.5pt;color:{BERN}}}
.state i{{display:inline-block;width:7.6mm;height:7.6mm;border-radius:50%;background:radial-gradient(circle closest-side,{BERN} 34%,rgba(200,138,75,.55) 35.5%,rgba(200,138,75,0) 100%);margin:-2.5mm -2.5mm -2.5mm 0;vertical-align:-2.3mm}}
h2{{margin-top:30mm;font-size:46pt;line-height:1.02;font-style:italic;max-width:170mm}}
h2 span{{color:{NEBEL}}}
.foot{{position:absolute;left:18mm;right:18mm;bottom:18mm;display:flex;justify-content:space-between;align-items:flex-end;border-top:.3mm solid {LINIE};padding-top:7mm}}
.foot .w img{{height:20mm;margin-left:-3mm}}
.foot .w .label{{display:block;font-size:7.5pt;color:{NEBEL};margin-top:2mm}}
.foot .q{{width:34mm;flex:none;display:flex;flex-direction:column;align-items:flex-end}}
.foot .q .qr{{width:30mm}}
.foot .q .label{{display:block;margin-top:2.5mm;font-size:7pt;color:{BERN};letter-spacing:.06em;text-transform:none;white-space:nowrap}}
''', f'''<div class="page">
<div class="top label"><img src="{L}ungesagt-signet-nacht-transparent.svg"><span>Stuttgart · Archiv</span></div>
<div class="chat">
 <div class="label to">An: <b>Typ mit dem Plattenrucksack</b></div>
 <div class="bubble"><p class="serif">Du bist zwei Stationen später ausgestiegen. Ich hätte auch aussteigen sollen.</p></div>
 <div class="label state">Nicht zugestellt<i></i></div>
</div>
<h2 class="serif">Jeder hat so eine Nachricht. <span>Hier darf sie hin.</span></h2>
<div class="foot">
 <div class="w"><img src="{L}ungesagt-wortmarke-nacht-transparent.svg"><span class="label">Anonym · ohne Konto · für Stuttgart</span></div>
 <div class="q"><div class="qr">{qr(SCHRIFT)}</div><span class="label mono">{URL}</span></div>
</div></div>''', NACHT)

# 3 · ZUM AUSFÜLLEN (hell, Leute schreiben direkt aufs Plakat)
lines = ''.join('<div class="ln"></div>' for _ in range(8))
ausfuellen = a4(f'''
.page{{position:absolute;inset:0;padding:16mm;color:{TINTE}}}
.top{{display:flex;align-items:center;gap:3mm;font-size:8pt;color:{NEBEL_H}}}
.top img{{width:9mm}}
h1{{margin-top:14mm;font-size:40pt;line-height:1.05;font-style:italic}}
.to{{margin-top:12mm;display:flex;align-items:flex-end;gap:4mm;font-size:11pt}}
.to .ln{{flex:1;border-bottom:.35mm solid {TINTE};height:9mm}}
.bubble{{margin-top:7mm;border:.6mm solid {TINTE};border-radius:9mm;padding:6mm 10mm 10mm;position:relative}}
.bubble .ln{{border-bottom:.25mm solid #b9b2a7;height:13mm}}
.tail{{position:absolute;left:20mm;bottom:-12.4mm;width:16mm;height:13mm;overflow:visible}}
.state{{margin-top:5mm;text-align:right;font-size:8pt;color:{BERN_T}}}
.state i{{display:inline-block;width:2.4mm;height:2.4mm;border-radius:50%;background:{BERN_T};margin-left:2mm;vertical-align:.2mm}}
.foot{{position:absolute;left:16mm;right:16mm;bottom:16mm;display:flex;gap:9mm;align-items:center;border-top:.3mm solid #cfc8bd;padding-top:7mm}}
.foot p{{font-size:10pt;line-height:1.7;flex:1}}
.foot b{{font-weight:400;color:{BERN_T}}}
.foot .q{{width:30mm;flex:none}}
''', f'''<div class="page">
<div class="top label"><img src="{L}ungesagt-signet-papier-transparent.svg">Ungesagt // 0711</div>
<h1 class="serif">Was wolltest du schon lange jemandem sagen?</h1>
<div class="to label">An:<div class="ln"></div></div>
<div class="bubble">{lines}<svg class="tail" viewBox="0 0 16 13"><polygon points="0.6,0 3,12.4 14.4,0" fill="#fff"/><polyline points="0.6,0.3 3,12.4 14.4,0.3" fill="none" stroke="{TINTE}" stroke-width="0.6" stroke-linejoin="round"/></svg></div>
<div class="label state">Nicht zugestellt<i></i></div>
<div class="foot">
 <p class="mono">Zu persönlich für die Wand? Dann schreib es anonym auf <b>{URL}</b>. Vielleicht liest es die richtige Person.</p>
 <div class="q qr">{qr(TINTE)}</div>
</div></div>''', '#ffffff')

# ---------------------------------------------------------------- Sticker (rund 50 mm + 2 mm Beschnitt)
# Sticker: Endformat 50 × 50 mm plus 2,4 mm Beschnitt ringsum = 54,8 × 54,8 mm (Vorgabe von Bizay).
# Die Gestaltung sitzt in einem 54-mm-Rahmen in der Mitte; .c liegt 2 mm innerhalb der Schnittkante.
S_BLEED = 2.4
S_PAGE = 50 + 2 * S_BLEED
def sticker(inner, bg, css=''):
    off = S_BLEED - 2
    return f'''<!doctype html><html lang="de"><head><meta charset="utf-8"><style>{BASE}
@page{{size:{S_PAGE}mm {S_PAGE}mm;margin:0}}
body{{width:{S_PAGE}mm;height:{S_PAGE}mm;overflow:hidden;background:{bg};position:relative}}
.w{{position:absolute;left:{off}mm;top:{off}mm;width:54mm;height:54mm}}
.c{{position:absolute;left:4mm;top:4mm;width:46mm;height:46mm;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}}
{css}</style></head><body><div class="w"><div class="c">{inner}</div></div></body></html>'''

# ---------------------------------------------------------------- Sticker 5 × 5 cm, eckig, mit großem QR-Code
# Druckformat 54 × 54 mm = 50 × 50 mm Endformat plus 2 mm Beschnitt. Alles Wichtige bleibt 4 mm vom Rand weg.
# Der QR-Code steht in Großbuchstaben (alphanumerischer Modus): weniger Module, also größere Punkte,
# und er lässt sich auch klein und schräg noch lesen. Bei Domain und https ist die Schreibweise egal.
# Kurzlinks pro Sticker (Ordner S/A, S/B im Repo): leiten mit UTM weiter, damit das Admin zählt, welcher Sticker wirkt.
# Großbuchstaben, Ziffern, / und : bleiben im alphanumerischen Modus: gleich große QR-Codes wie ohne Pfad.
QR_A = 'HTTPS://UNGESAGT0711.DE/S/A'   # Such deinen Namen
QR_B = 'HTTPS://UNGESAGT0711.DE/S/B'   # Hier hat jemand jemanden verpasst
def qr_big(dark=TINTE, url='HTTPS://UNGESAGT0711.DE'):
    q = segno.make(url, error='m')
    return q.svg_inline(dark=dark, light=None, scale=10, border=0, omitsize=True)

def qr_tile(size, bg='#ece6dc', pad=2.2, radius=2, url='HTTPS://UNGESAGT0711.DE'):
    return (f'<div style="width:{size}mm;height:{size}mm;padding:{pad}mm;background:{bg};border-radius:{radius}mm;flex:none">'
            f'<div class="qr">{qr_big(url=url)}</div></div>')

GLOW = glow_dot(1.7, (200, 138, 75), 1.2, 'vertical-align:-.6mm;')
PAPIER = '#ece6dc'
HONIG = '#e3a35f'

# 1 · Verpasst?
s1 = sticker(f'''
<p class="serif" style="font-style:italic;font-size:17pt;line-height:1;color:{SCHRIFT};margin-bottom:2.2mm">Verpasst?</p>
{qr_tile(29)}
<p class="mono" style="font-size:5.6pt;line-height:1.35;color:{SCHRIFT};margin-top:2.2mm">Schreib der Person. Anonym.</p>
<p class="label" style="font-size:4.4pt;color:{NEBEL};margin-top:.5mm">Nachrichten in Stuttgart</p>''', NACHT)

# 2 · 1 neue Nachricht
s2 = sticker(f'''
<div class="label" style="font-size:5.4pt;color:{SCHRIFT};border:.25mm solid {LINIE};background:{FLAECHE};border-radius:4mm;padding:1.1mm 2.6mm;margin-bottom:2.4mm">{GLOW}&nbsp; 1 neue Nachricht</div>
{qr_tile(29)}
<p class="serif" style="font-style:italic;font-size:10.5pt;line-height:1.05;color:{SCHRIFT};margin-top:2mm">Vielleicht ist sie für dich.</p>
<p class="label" style="font-size:4.4pt;color:{NEBEL};margin-top:.8mm">Anonym · Stuttgart</p>''', NACHT)

# 3 · Such deinen Namen (Papier)
s3 = sticker(f'''
<p class="serif" style="font-size:15pt;line-height:1;color:{TINTE};margin-bottom:2.2mm">Such deinen <i>Namen.</i></p>
{qr_tile(29, bg='#ffffff', pad=1.6)}
<p class="mono" style="font-size:5.2pt;line-height:1.4;color:{TINTE};margin-top:2mm">Nachrichten an Menschen aus Stuttgart,<br>die nie abgeschickt wurden.</p>''', PAPIER)

# 4 · Nicht zugestellt (Sprechblase um den QR-Code)
bubble_svg = (f'<svg viewBox="0 0 40 40" style="position:absolute;left:0;top:0;width:40mm;height:40mm;overflow:visible">'
              f'<path d="M6,1 H34 A5,5 0 0 1 39,6 V30 A5,5 0 0 1 34,35 H14 L7.5,39.4 L9,35 H6 A5,5 0 0 1 1,30 V6 A5,5 0 0 1 6,1 Z" '
              f'fill="{PAPIER}" stroke="none"/></svg>')
s4 = sticker(f'''
<p class="label" style="font-size:5pt;color:{NEBEL};margin-bottom:1.6mm">Was du nie gesagt hast</p>
<div style="position:relative;width:40mm;height:40mm">{bubble_svg}
  <div class="qr" style="position:absolute;left:5.5mm;top:4.5mm;width:29mm">{qr_big()}</div>
  <div class="label" style="position:absolute;right:1.6mm;bottom:-.2mm;font-size:4.6pt;color:{BERN};letter-spacing:.14em">nicht zugestellt {GLOW}</div>
</div>''', NACHT, '.c{justify-content:flex-start;padding-top:.6mm}')

# 5 · Hier hat jemand jemanden verpasst (Honig)
s5 = sticker(f'''
<p class="serif" style="font-size:11.5pt;line-height:1.02;color:{TINTE};margin-bottom:1.8mm">Hier hat jemand<br>jemanden <i>verpasst.</i></p>
{qr_tile(26.5, bg='#ffffff', pad=1.5)}
<p class="mono" style="font-size:5.4pt;line-height:1.35;color:{TINTE};margin-top:2mm">Vielleicht dich. Lies nach.</p>
<p class="label" style="font-size:4.4pt;color:#5a3a16;margin-top:.4mm">Anonym · Stuttgart</p>''', HONIG)


# ---------------------------------------------------------------- Varianten der zwei stärksten Hooks
KORALLE, ROSE, FLIEDER, ABENDBLAU, SALBEI = '#ef8a6f', '#ec9bb0', '#b39af0', '#82aee8', '#8fc7a6'
SUCH_TEXT = 'Nachrichten an Menschen aus Stuttgart, die nie abgeschickt wurden.'
LUPE = (f'<svg viewBox="0 0 10 10" style="width:2.6mm;height:2.6mm;flex:none"><circle cx="4.2" cy="4.2" r="3" fill="none" stroke="{NEBEL}" stroke-width="1.2"/>'
        f'<line x1="6.4" y1="6.4" x2="9.2" y2="9.2" stroke="{NEBEL}" stroke-width="1.3" stroke-linecap="round"/></svg>')

# A · Suchfeld (Nacht)
a1 = sticker(f'''
<div style="display:flex;align-items:center;gap:1.6mm;width:42mm;border:.3mm solid {SCHRIFT};border-radius:5mm;padding:1.7mm 2.6mm;margin-bottom:2.4mm;background:{FLAECHE}">
  {LUPE}<span class="mono" style="font-size:7pt;color:{SCHRIFT};white-space:nowrap">Such deinen Namen</span>
  <span style="display:inline-block;width:.45mm;height:3.4mm;background:{BERN}"></span>
</div>
{qr_tile(26.5)}
<p class="mono" style="font-size:4.9pt;line-height:1.4;color:{NEBEL};margin-top:2mm">{SUCH_TEXT}</p>''', NACHT)

# B · Namensschild (Koralle)
a2 = sticker(f'''
<p class="label" style="font-size:5.4pt;color:{TINTE};letter-spacing:.3em">Hallo,</p>
<p class="serif" style="font-size:15pt;line-height:1;color:{TINTE};margin:.6mm 0 2mm"><i>such deinen Namen.</i></p>
<div style="width:44mm;background:#ffffff;border-radius:2.4mm;padding:2.2mm;display:flex;gap:2.4mm;align-items:center;text-align:left">
  <div class="qr" style="width:24mm;flex:none">{qr_big()}</div>
  <p class="mono" style="font-size:5.2pt;line-height:1.45;color:{TINTE}">{SUCH_TEXT}</p>
</div>''', KORALLE, '.c{left:4mm;width:46mm}')

# C · Namensliste (Papier)
a3 = sticker(f'''
<p class="mono" style="font-size:4.8pt;line-height:1.5;color:#a59d92;letter-spacing:.06em">JONAS · LEA · SAMI · DIE MIT DEM GELBEN SCHAL · <span style="color:{TINTE};background:{HONIG};padding:0 .6mm">DU?</span></p>
<p class="serif" style="font-size:14pt;line-height:1;color:{TINTE};margin:1.8mm 0 2mm">Such deinen <i>Namen.</i></p>
{qr_tile(23, bg='#ffffff', pad=1.4)}
<p class="mono" style="font-size:4.8pt;line-height:1.4;color:{TINTE};margin-top:1.8mm">{SUCH_TEXT}</p>''', PAPIER)

# D · Große Schrift (Abendblau)
a4 = sticker(f'''
<p class="serif" style="font-size:22pt;line-height:.88;color:{TINTE};text-align:left;width:46mm;margin-bottom:2.4mm">Such<br>deinen <i>Namen.</i></p>
<div style="display:flex;gap:2.4mm;align-items:flex-end;width:46mm;text-align:left">
  {qr_tile(24, bg='#ffffff', pad=1.4)}
  <p class="mono" style="font-size:5.2pt;line-height:1.45;color:{TINTE}">{SUCH_TEXT}</p>
</div>''', ABENDBLAU, '.c{left:4mm;width:46mm;align-items:flex-start}')

# E · Abfahrtstafel (Nacht, Leuchtschrift)
b1 = sticker(f'''
<div style="width:46mm;background:#141210;border:.3mm solid {LINIE};border-radius:1.6mm;padding:2mm 2.4mm;text-align:left;margin-bottom:2.4mm">
  <p class="label" style="font-size:4.4pt;color:{NEBEL};letter-spacing:.2em;display:flex;justify-content:space-between"><span>Hinweis</span><span>{GLOW}</span></p>
  <p class="mono" style="font-size:7.4pt;line-height:1.25;color:{HONIG};text-transform:uppercase;letter-spacing:.04em;margin-top:1mm;text-shadow:0 0 1.4mm rgba(227,163,95,.75)">Hier hat jemand<br>jemanden verpasst.</p>
</div>
{qr_tile(24.5)}
<p class="mono" style="font-size:5.4pt;color:{SCHRIFT};margin-top:1.8mm">Vielleicht dich. Lies nach.</p>''', NACHT)

# F · Kartenpunkt „Hier“ (Nacht)
b2 = sticker(f'''
<div style="display:flex;align-items:center;gap:2.4mm;width:46mm;text-align:left;margin-bottom:2.2mm">
  <p class="serif" style="font-size:27pt;line-height:.8;color:{SCHRIFT};font-style:italic">Hier</p>
  {glow_dot(3.2, (239, 138, 111), 2, 'margin-top:1mm;')}
  <p class="serif" style="font-size:10pt;line-height:1.05;color:{SCHRIFT}">hat jemand<br>jemanden verpasst.</p>
</div>
{qr_tile(26)}
<p class="mono" style="font-size:5.4pt;color:{SCHRIFT};margin-top:1.8mm">Vielleicht dich. Lies nach.</p>''', NACHT)

# G · Chatblase (Rosé)
b3 = sticker(f'''
<div style="align-self:flex-start;max-width:36mm;background:#ffffff;border-radius:3.4mm 3.4mm 3.4mm .8mm;padding:1.8mm 2.6mm;text-align:left">
  <p class="serif" style="font-size:11pt;line-height:1.05;color:{TINTE}">Hier hat jemand jemanden verpasst.</p>
</div>
<p class="label" style="align-self:flex-start;font-size:4.2pt;color:#6b2c3c;margin:.8mm 0 2mm .8mm;letter-spacing:.14em">Nicht zugestellt ●</p>
{qr_tile(24, bg='#ffffff', pad=1.4)}
<p class="mono" style="font-size:5.4pt;color:{TINTE};margin-top:1.8mm">Vielleicht dich. Lies nach.</p>''', ROSE, '.c{left:4mm;width:46mm}')

# H · Pfeil nach unten (Flieder)
PFEIL = (f'<svg viewBox="0 0 10 14" style="width:8mm;height:11mm;flex:none"><path d="M3.2,0 H6.8 V8 H10 L5,14 L0,8 H3.2 Z" fill="{TINTE}"/></svg>')
b4 = sticker(f'''
<div style="display:flex;align-items:center;gap:2.6mm;width:46mm;text-align:left;margin-bottom:2.4mm">
  {PFEIL}
  <p class="serif" style="font-size:13pt;line-height:1;color:{TINTE}">Hier hat jemand jemanden <i>verpasst.</i></p>
</div>
{qr_tile(25, bg='#ffffff', pad=1.5)}
<p class="mono" style="font-size:5.4pt;color:{TINTE};margin-top:1.8mm">Vielleicht dich. Lies nach.</p>''', FLIEDER, '.c{left:4mm;width:46mm}')



# ---------------------------------------------------------------- Fernwirkung: Hook groß, QR für die Nähe
# Gedanke: Aus 2–3 m Entfernung liest man nur die Headline. Sie nimmt deshalb fast die halbe Fläche ein.
# Der QR-Code bleibt mit gut 21 mm groß genug zum Scannen, sobald jemand näher kommt.
LUPE_T = (f'<svg viewBox="0 0 10 10" style="width:4.2mm;height:4.2mm;flex:none"><circle cx="4.2" cy="4.2" r="3" fill="none" stroke="{TINTE}" stroke-width="1.3"/>'
          f'<line x1="6.4" y1="6.4" x2="9.2" y2="9.2" stroke="{TINTE}" stroke-width="1.5" stroke-linecap="round"/></svg>')

# F1 · Suchfeld XL (Abendblau)
f1 = sticker(f'''
<div style="display:flex;align-items:center;gap:2mm;width:46mm;background:#ffffff;border-radius:4.5mm;padding:2.4mm 3mm;text-align:left;box-shadow:0 .6mm 0 rgba(22,18,15,.25)">
  {LUPE_T}
  <p class="serif" style="font-size:17pt;line-height:.95;color:{TINTE}">Such deinen <i>Namen</i><span style="display:inline-block;width:.6mm;height:5mm;background:{TINTE};margin-left:.8mm;vertical-align:-.6mm"></span></p>
</div>
<div style="display:flex;gap:2.4mm;align-items:center;width:46mm;margin-top:2.6mm;text-align:left">
  {qr_tile(21.5, bg='#ffffff', pad=1.3)}
  <p class="mono" style="font-size:5.4pt;line-height:1.45;color:{TINTE}">{SUCH_TEXT}</p>
</div>''', ABENDBLAU, '.c{left:4mm;width:46mm}')

# F2 · Große Schrift XL (Abendblau)
f2 = sticker(f'''
<p class="serif" style="font-size:27pt;line-height:.82;color:{TINTE};width:46mm;text-align:left;letter-spacing:-.01em">Such<br>deinen<br><i>Namen.</i></p>
<div style="display:flex;gap:2.4mm;align-items:flex-end;width:46mm;margin-top:2.4mm;text-align:left">
  <p class="mono" style="font-size:5.2pt;line-height:1.45;color:{TINTE};flex:1">{SUCH_TEXT}</p>
  {qr_tile(21, bg='#ffffff', pad=1.3, url=QR_A)}
</div>''', ABENDBLAU, '.c{left:4mm;width:46mm;align-items:flex-start}')

# F3 · Abfahrtstafel XL (Nacht, Leuchtschrift)
f3 = sticker(f'''
<div style="width:46mm;background:#141210;border:.3mm solid {LINIE};border-radius:1.8mm;padding:2.2mm 2.6mm;text-align:left">
  <p class="mono" style="font-size:11.5pt;line-height:1.08;color:{HONIG};text-transform:uppercase;letter-spacing:.02em;text-shadow:0 0 1.8mm rgba(227,163,95,.8)">Hier hat jemand<br>jemanden<br>verpasst.</p>
</div>
<div style="display:flex;gap:2.4mm;align-items:center;width:46mm;margin-top:2.4mm;text-align:left">
  {qr_tile(21.5)}
  <p class="mono" style="font-size:6pt;line-height:1.4;color:{SCHRIFT}">Vielleicht dich.<br>Lies nach. {GLOW}</p>
</div>''', NACHT, '.c{left:4mm;width:46mm}')

# F4 · Hier-Punkt XL (Nacht)
f4 = sticker(f'''
<div style="display:flex;align-items:flex-end;gap:2.2mm;width:46mm">
  <p class="serif" style="font-size:46pt;line-height:.74;color:{SCHRIFT};font-style:italic;letter-spacing:-.02em">Hier</p>
  {glow_dot(5, (239, 138, 111), 2.6, 'margin-bottom:-1.4mm;')}
</div>
<div style="display:flex;gap:2.6mm;align-items:center;width:46mm;margin-top:3mm;text-align:left">
  {qr_tile(21.5, url=QR_B)}
  <div>
    <p class="serif" style="font-size:12.5pt;line-height:1;color:{SCHRIFT}">hat jemand jemanden verpasst.</p>
    <p class="mono" style="font-size:5.2pt;line-height:1.4;color:{NEBEL};margin-top:1.6mm">Vielleicht dich. Lies nach.</p>
  </div>
</div>''', NACHT, '.c{left:4mm;width:46mm;align-items:flex-start}')


# ---------------------------------------------------------------- Behalte-Sticker: für Laptop und Trinkflasche
# Gedanke: Der Spruch ist das Motiv, nicht der QR-Code. Er soll auch ohne die Website etwas bedeuten.
# Der Absender bleibt klein (QR-Code ca. 12 mm oder nur die Adresse), damit der Sticker nicht nach Werbung aussieht.

# K1 · Entwurf (Papier)
k1 = sticker(f'''
<div style="width:46mm;display:flex;justify-content:space-between;align-items:center;border-bottom:.25mm solid {TINTE};padding-bottom:1.2mm">
  <span class="label" style="font-size:4.8pt;color:{TINTE};letter-spacing:.2em">Entwürfe (1)</span>
  <span class="label" style="font-size:4.4pt;color:{BERN_T};letter-spacing:.14em">nicht gesendet</span>
</div>
<p class="serif" style="font-size:19pt;line-height:.98;color:{TINTE};width:46mm;text-align:left;margin-top:3mm">Manche Sätze bleiben für immer im <i>Entwurf.</i><span style="display:inline-block;width:.5mm;height:5.2mm;background:{TINTE};margin-left:.8mm;vertical-align:-.8mm"></span></p>
<div style="width:46mm;display:flex;justify-content:space-between;align-items:flex-end;margin-top:3.4mm">
  <span class="mono" style="font-size:5pt;color:{NEBEL_H}">{URL}</span>
  {qr_tile(11.5, bg='#ffffff', pad=1, radius=1)}
</div>''', PAPIER)

# K2 · Briefmarke (Koralle auf weißem Zackenrand)
perf = ''.join(f'<circle cx="{x}" cy="{y}" r="1.25" fill="#ffffff"/>'
               for i in range(13) for x, y in [(2 + i * 3.833, 0), (2 + i * 3.833, 50), (0, 2 + i * 3.833), (50, 2 + i * 3.833)])
k2 = sticker(f'''
<svg viewBox="0 0 50 50" style="position:absolute;left:-2mm;top:-2mm;width:50mm;height:50mm">
  <rect x="0" y="0" width="50" height="50" fill="{KORALLE}"/>{perf}
  <rect x="5" y="5" width="40" height="40" fill="none" stroke="{TINTE}" stroke-width=".25"/>
</svg>
<div style="position:relative;width:38mm;height:38mm;text-align:left">
  <div style="display:flex;justify-content:space-between;align-items:flex-start">
    <span class="label" style="font-size:4.6pt;color:{TINTE};letter-spacing:.2em">Stuttgart</span>
    <span class="serif" style="font-size:15pt;line-height:.8;color:{TINTE}">0711</span>
  </div>
  <p class="serif" style="font-size:25pt;line-height:.86;color:{TINTE};font-style:italic;margin-top:5mm">Nie<br>abge&shy;schickt.</p>
  <p class="label" style="font-size:4.4pt;line-height:1.7;color:{TINTE};letter-spacing:.18em;margin-top:3mm">Porto:<br>ein bisschen Mut</p>
  <svg viewBox="0 0 20 20" style="position:absolute;right:-4mm;bottom:-4.5mm;width:16mm;height:16mm;transform:rotate(-14deg)">
    <circle cx="10" cy="10" r="9.2" fill="none" stroke="{TINTE}" stroke-width=".45"/>
    <circle cx="10" cy="10" r="6.4" fill="none" stroke="{TINTE}" stroke-width=".3"/>
    <path id="pm" d="M10,10 m-7.8,0 a7.8,7.8 0 1,1 15.6,0 a7.8,7.8 0 1,1 -15.6,0" fill="none"/>
    <text font-family="Space Mono" font-size="1.55" letter-spacing=".25" fill="{TINTE}"><textPath href="#pm" textLength="47.5" lengthAdjust="spacing">UNGESAGT0711.DE · STUTTGART · </textPath></text>
    <text x="10" y="9.6" text-anchor="middle" font-family="Space Mono" font-size="1.7" fill="{TINTE}">NICHT</text>
    <text x="10" y="12.4" text-anchor="middle" font-family="Space Mono" font-size="1.7" fill="{TINTE}">ZUGESTELLT</text>
  </svg>
</div>''', '#ffffff')

# K3 · Nicht zugestellt (Nacht, Chatblase)
k3 = sticker(f'''
<div style="width:46mm;display:flex;flex-direction:column;align-items:flex-end">
  <div style="max-width:40mm;background:{SCHRIFT};border-radius:4.5mm 4.5mm 1mm 4.5mm;padding:2.6mm 3.4mm;text-align:left">
    <p class="serif" style="font-size:17pt;line-height:1;color:{TINTE}">Ich hätte Hallo sagen sollen.</p>
  </div>
  <p class="mono" style="font-size:5.2pt;color:{KORALLE};margin-top:1.4mm;display:flex;align-items:center;gap:1.2mm">
    Nicht zugestellt <span style="display:inline-flex;width:3mm;height:3mm;border-radius:50%;background:{KORALLE};color:{NACHT};font-size:5pt;align-items:center;justify-content:center">!</span></p>
</div>
<div style="width:46mm;display:flex;justify-content:space-between;align-items:flex-end;margin-top:5mm">
  <span class="label" style="font-size:4.4pt;color:{NEBEL};letter-spacing:.2em;line-height:1.6;text-align:left">Ungesagt // 0711<br><span style="text-transform:none;letter-spacing:0">{URL}</span></span>
  {qr_tile(11.5, pad=1, radius=1)}
</div>''', NACHT)

# K4 · Ungesagt heißt nicht ungefühlt (Flieder, reine Typo)
k4 = sticker(f'''
<p class="serif" style="font-size:30pt;line-height:.8;color:{TINTE};width:46mm;text-align:left;letter-spacing:-.01em">Unge&shy;sagt<br><span style="font-size:15pt;line-height:1.4">heißt nicht</span><br><i>unge&shy;fühlt.</i></p>
<div style="width:46mm;display:flex;justify-content:space-between;align-items:center;margin-top:3mm;border-top:.25mm solid {TINTE};padding-top:1.4mm">
  <span class="label" style="font-size:4.4pt;color:{TINTE};letter-spacing:.2em">Stuttgart · 0711</span>
  <span class="mono" style="font-size:4.8pt;color:{TINTE}">{URL}</span>
</div>''', FLIEDER)


# ---------------------------------------------------------------- Vier Varianten: „Ungesagt heißt nicht ungefühlt.“
SPRUCH_FUSS = (lambda col, line: f'<div style="width:46mm;display:flex;justify-content:space-between;align-items:center;margin-top:3mm;border-top:.25mm solid {line};padding-top:1.4mm">'
               f'<span class="label" style="font-size:4.4pt;color:{col};letter-spacing:.2em">Stuttgart · 0711</span>'
               f'<span class="mono" style="font-size:4.8pt;color:{col}">{URL}</span></div>')

# U1 · Durchgestrichen (Nacht): aus „ungefühlt“ wird „gefühlt“
u1 = sticker(f'''
<p class="serif" style="font-size:30pt;line-height:.85;color:{SCHRIFT};width:46mm;text-align:left">Ungesagt</p>
<p class="label" style="font-size:6pt;color:{NEBEL};width:46mm;text-align:left;letter-spacing:.3em;margin:2.6mm 0 1.4mm">heißt nicht</p>
<p class="serif" style="font-size:30pt;line-height:.9;width:46mm;text-align:left;font-style:italic;white-space:nowrap">
  <span style="color:{NEBEL_H};position:relative">un<span style="position:absolute;left:-.6mm;right:-.6mm;top:55%;height:.7mm;background:{KORALLE}"></span></span><span style="color:{SCHRIFT}">gefühlt.</span></p>
{SPRUCH_FUSS(NEBEL, LINIE)}''', NACHT)

def seal_ring(words=('UNGESAGTO711.DE', 'STUTTGART', 'O711'), mid_r=17.9, c=23, size=3.1, ls=.75):
    """Ringschrift mit gezeichneten Trennpunkten: Wörter und Punkte exakt gleich verteilt.
    Der Pfad startet links und läuft im Uhrzeigersinn; das erste Wort steht mittig oben.
    Die Schrift sitzt mittig im Band zwischen den Kreisen: Grundlinie = Bandmitte minus halbe Versalhöhe.
    Space Mono hat eine Null mit Punkt, deshalb steht in der Ringschrift das große O."""
    import math
    r = mid_r - .35 * size                                   # Versalhöhe Space Mono: 700/1000 em
    L = 2 * math.pi * r
    adv = .612 * size + ls                                   # Space Mono: 612/1000 em je Zeichen
    w = [len(t) * adv - ls for t in words]
    g = (L - sum(w)) / len(words)
    pos, out, dots = L / 4 - w[0] / 2, '', ''
    for t, wi in zip(words, w):
        out += (f'<text font-family="Space Mono" font-size="{size}" letter-spacing="{ls}" fill="{TINTE}">'
                f'<textPath href="#ring" startOffset="{pos:.3f}">{t}</textPath></text>')
        mid = pos + wi + g / 2
        phi = math.pi + mid / r
        rr = mid_r
        dots += f'<circle cx="{c + rr * math.cos(phi):.3f}" cy="{c + rr * math.sin(phi):.3f}" r=".24" fill="{TINTE}"/>'
        pos += wi + g
    path = f'<path id="ring" d="M{c},{c} m-{r:.3f},0 a{r:.3f},{r:.3f} 0 1,1 {2*r:.3f},0 a{r:.3f},{r:.3f} 0 1,1 -{2*r:.3f},0" fill="none"/>'
    return path + out + dots

SEAL_Y = (18.1, 23.9, 29.1)   # Grundlinien der Mitte, auf optische Mitte des Kreises ausgemessen
# U2 · Siegel (Rosé): Spruch im Ring, Herzschlag-Punkt in der Mitte
u2 = sticker(f'''
<svg viewBox="0 0 46 46" style="width:44mm;height:44mm">
  <circle cx="23" cy="23" r="21.6" fill="none" stroke="{TINTE}" stroke-width=".35"/>
  <circle cx="23" cy="23" r="14.2" fill="none" stroke="{TINTE}" stroke-width=".35"/>
{seal_ring()}
  <text x="23" y="{SEAL_Y[0]}" text-anchor="middle" font-family="Cormorant Garamond" font-style="italic" font-size="6.2" fill="{TINTE}">ungesagt</text>
  <text x="23" y="{SEAL_Y[1]}" text-anchor="middle" font-family="Cormorant Garamond" font-size="6.4" fill="{TINTE}">≠</text>
  <text x="23" y="{SEAL_Y[2]}" text-anchor="middle" font-family="Cormorant Garamond" font-style="italic" font-size="6.2" fill="{TINTE}">ungefühlt</text>
</svg>''', ROSE)

# U3 · Zettel (Abendblau): getippter Zettel mit Klebestreifen, leicht schief
u3 = sticker(f'''
<div style="position:relative;transform:rotate(-3deg);width:40mm;background:#fbf8f2;padding:6mm 4mm 4mm;text-align:left;box-shadow:.6mm .8mm 0 #5f86bd">
  <div style="position:absolute;left:13mm;top:-2.2mm;width:14mm;height:4.6mm;background:#e8dcc4;transform:rotate(4deg)"></div>
  <p class="mono" style="font-size:10.5pt;line-height:1.35;color:{TINTE}">ungesagt<br>heißt nicht<br>ungefühlt.<span style="display:inline-block;width:2.4mm;height:3.6mm;background:{KORALLE};margin-left:.6mm;vertical-align:-.4mm"></span></p>
  <p class="label" style="font-size:4.2pt;color:{NEBEL_H};letter-spacing:.18em;margin-top:3.4mm">Stuttgart · 0711</p>
</div>
<p class="mono" style="font-size:4.8pt;color:{TINTE};margin-top:4mm">{URL}</p>''', ABENDBLAU)

# U4 · Zwei Hälften (Nacht oben, Koralle unten): die Kante ist das „heißt nicht“
u4 = sticker(f'''
<div style="position:absolute;left:-4.4mm;top:23mm;width:55mm;height:32mm;background:{KORALLE}"></div>
<div style="position:relative;width:46mm;height:46mm;text-align:left">
  <p class="serif" style="position:absolute;left:0;top:3mm;font-size:31pt;line-height:1;color:{SCHRIFT}">Ungesagt</p>
  <span class="label" style="position:absolute;left:0;top:17mm;font-size:5.6pt;color:{SCHRIFT};background:{NACHT};border:.3mm solid {SCHRIFT};border-radius:3mm;padding:1mm 2.4mm;letter-spacing:.24em">heißt nicht</span>
  <p class="serif" style="position:absolute;left:0;top:24.5mm;font-size:31pt;line-height:1;color:{TINTE};font-style:italic">ungefühlt.</p>
  <div style="position:absolute;left:0;right:0;bottom:0;display:flex;justify-content:space-between">
    <span class="label" style="font-size:4.4pt;color:{TINTE};letter-spacing:.2em">Stuttgart · 0711</span>
    <span class="mono" style="font-size:4.8pt;color:{TINTE}">{URL}</span>
  </div>
</div>''', NACHT)


JOBS = [
    ('Plakat-1_Gesucht_Abreisszettel', gesucht, '210mm', (794, 1123)),
    ('Plakat-2_Nicht-zugestellt_dunkel', zugestellt, '210mm', (794, 1123)),
    ('Plakat-3_Zum-Ausfuellen', ausfuellen, '210mm', (794, 1123)),
    ('Sticker-1_Verpasst', s1, '54.8mm', (207, 207)),
    ('Sticker-2_Neue-Nachricht', s2, '54.8mm', (207, 207)),
    ('Sticker-3_Such-deinen-Namen', s3, '54.8mm', (207, 207)),
    ('Sticker-4_Nicht-zugestellt', s4, '54.8mm', (207, 207)),
    ('Sticker-5_Hier-verpasst', s5, '54.8mm', (207, 207)),
    ('Such-A_Suchfeld', a1, '54.8mm', (207, 207)),
    ('Such-B_Namensschild', a2, '54.8mm', (207, 207)),
    ('Such-C_Namensliste', a3, '54.8mm', (207, 207)),
    ('Such-D_Grosse-Schrift', a4, '54.8mm', (207, 207)),
    ('Verpasst-A_Abfahrtstafel', b1, '54.8mm', (207, 207)),
    ('Verpasst-B_Hier-Punkt', b2, '54.8mm', (207, 207)),
    ('Verpasst-C_Chatblase', b3, '54.8mm', (207, 207)),
    ('Verpasst-D_Pfeil', b4, '54.8mm', (207, 207)),
    ('XL-1_Suchfeld', f1, '54.8mm', (207, 207)),
    ('XL-2_Such-deinen-Namen', f2, '54.8mm', (207, 207)),
    ('XL-3_Abfahrtstafel', f3, '54.8mm', (207, 207)),
    ('XL-4_Hier-Punkt', f4, '54.8mm', (207, 207)),
    ('Behalten-1_Entwurf', k1, '54.8mm', (207, 207)),
    ('Behalten-2_Briefmarke', k2, '54.8mm', (207, 207)),
    ('Behalten-3_Hallo-sagen', k3, '54.8mm', (207, 207)),
    ('Behalten-4_Ungefuehlt', k4, '54.8mm', (207, 207)),
    ('Ungefuehlt-1_Durchgestrichen', u1, '54.8mm', (207, 207)),
    ('Ungefuehlt-2_Siegel', u2, '54.8mm', (207, 207)),
    ('Ungefuehlt-3_Zettel', u3, '54.8mm', (207, 207)),
    ('Ungefuehlt-4_Zwei-Haelften', u4, '54.8mm', (207, 207)),
]
# Ausgewählt für den Druck (Dezember 2026)
ORDER = {'XL-2_Such-deinen-Namen': 'Sticker-A_Such-deinen-Namen', 'XL-4_Hier-Punkt': 'Sticker-B_Hier-verpasst',
         'Ungefuehlt-2_Siegel': 'Sticker-C_Ungefuehlt-Siegel'}
GS = '/opt/homebrew/bin/gs'
ICC = '/opt/homebrew/opt/ghostscript/share/ghostscript/iccprofiles/default_cmyk.icc'
def to_pdfx1a(src, dst, title, bleed=S_BLEED, page=S_PAGE):
    """Wandelt ein Chrome-PDF mit Ghostscript in PDF/X-1a:2001 um (CMYK, Schriften eingebettet,
    keine Transparenz, OutputIntent, Trim- und BleedBox). Braucht: brew install ghostscript"""
    pt = bleed / 25.4 * 72
    side = page / 25.4 * 72
    defs = os.path.join(tempfile.gettempdir(), 'ungesagt_pdfx_def.ps')
    with open(defs, 'w') as fh:
        fh.write(f"""%!
[ /GTS_PDFXVersion (PDF/X-1a:2001) /Title ({title}) /Trapped /False /DOCINFO pdfmark
[/_objdef {{icc_PDFX}} /type /stream /OBJ pdfmark
[{{icc_PDFX}} << /N 4 >> /PUT pdfmark
[{{icc_PDFX}} ({ICC}) (r) file /PUT pdfmark
[/_objdef {{OutputIntent_PDFX}} /type /dict /OBJ pdfmark
[{{OutputIntent_PDFX}} << /Type /OutputIntent /S /GTS_PDFX /OutputCondition (Commercial and specialty printing)
  /Info (Ghostscript Standard-CMYK) /OutputConditionIdentifier (Custom) /DestOutputProfile {{icc_PDFX}} >> /PUT pdfmark
[{{Catalog}} << /OutputIntents [ {{OutputIntent_PDFX}} ] >> /PUT pdfmark
[/TrimBox [{pt:.2f} {pt:.2f} {side - pt:.2f} {side - pt:.2f}] /BleedBox [0 0 {side:.2f} {side:.2f}] /PAGES pdfmark
""")
    subprocess.run([GS, '-q', '-dNOPAUSE', '-dBATCH', '-dNOSAFER', '-sDEVICE=pdfwrite', '-dPDFX=1', '-dCompatibilityLevel=1.3',
                    '-sColorConversionStrategy=CMYK', '-sProcessColorModel=DeviceCMYK', f'-sOutputICCProfile={ICC}',
                    '-dEmbedAllFonts=true', '-dSubsetFonts=true', '-dPDFSETTINGS=/prepress',
                    # Chrome rundet die Seite auf 155,04 pt; Bizay will exakt 54,8 mm = 155,34 pt
                    '-dFIXEDMEDIA', '-dPDFFitPage', f'-dDEVICEWIDTHPOINTS={side:.2f}', f'-dDEVICEHEIGHTPOINTS={side:.2f}',
                    '-sOutputFile=' + dst,
                    defs, src], check=True)
    # Chrome schreibt eine ArtBox über die ganze Seite; PDF/X will TrimBox oder ArtBox, nicht beide.
    # Gleich lang mit Leerzeichen überschreiben, damit die Byte-Offsets der xref-Tabelle stimmen.
    raw = open(dst, 'rb').read()
    raw = re.sub(rb'/ArtBox ?\[[^\]]*\]', lambda m: b' ' * len(m.group(0)), raw)
    open(dst, 'wb').write(raw)

WMD_TRIM, WMD_BLEED = 52, 3
ROUND = {'Ungefuehlt-2_Siegel'}   # bei WIRmachenDRUCK als runder Outdoor-Aufkleber, Ø 50 mm
WMD_PAGE = WMD_TRIM + 2 * WMD_BLEED
def wmd_html(html, trim=WMD_TRIM, page=WMD_PAGE):
    """Gleiches Motiv für WIRmachenDRUCK: Seite = Endformat + 2 × 3 mm, Gestaltung auf das Endformat skaliert, mittig."""
    k = trim / 50
    off = (page - 54 * k) / 2 / k      # CSS-zoom skaliert auch left/top des Elements
    html = html.replace(f'@page{{size:{S_PAGE}mm {S_PAGE}mm', f'@page{{size:{page}mm {page}mm')
    html = html.replace(f'body{{width:{S_PAGE}mm;height:{S_PAGE}mm', f'body{{width:{page}mm;height:{page}mm')
    old = f'.w{{position:absolute;left:{S_BLEED - 2}mm;top:{S_BLEED - 2}mm;width:54mm;height:54mm}}'
    assert old in html, 'Sticker-Rahmen nicht gefunden'
    return html.replace(old, f'.w{{position:absolute;left:{off:.3f}mm;top:{off:.3f}mm;width:54mm;height:54mm;zoom:{k}}}')

for name, html, _, (w, h) in JOBS:
    with tempfile.NamedTemporaryFile('w', suffix='.html', delete=False, encoding='utf-8') as fh:
        fh.write(html); tmp = fh.name
    common = [CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files', '--virtual-time-budget=4000']
    subprocess.run(common + ['--no-pdf-header-footer', '--print-to-pdf=' + os.path.join(DEST, name + '.pdf'), 'file://' + tmp],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    scale = 3 if w < 300 else 1.5
    subprocess.run(common + [f'--force-device-scale-factor={scale}', f'--window-size={w},{h}',
                             '--screenshot=' + os.path.join(DEST, 'Vorschau', name + '.png'), 'file://' + tmp],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if name in ORDER:
        # Bestellfertig: PDF/X-1a in CMYK, 54,8 × 54,8 mm, TrimBox 50 × 50 mm, BleedBox = ganze Seite
        out = os.path.join(DEST, 'Bestellung')
        os.makedirs(out, exist_ok=True)
        to_pdfx1a(os.path.join(DEST, name + '.pdf'), os.path.join(out, ORDER[name] + '_54,8mm_PDF-X-1a.pdf'), ORDER[name])
        # WIRmachenDRUCK: Endformat 52 × 52 mm, Datenformat 58 × 58 mm (3 mm Beschnitt). Motiv um 4 % vergrößert.
        # Siegel (C) als runder Sticker: 50 mm Durchmesser, Datenformat 56 × 56 mm, 3 mm Sicherheitsabstand zur Kreiskante
        rund = name in ROUND
        trim = 50 if rund else WMD_TRIM
        page = trim + 2 * WMD_BLEED
        wmd = wmd_html(html, trim, page)
        with tempfile.NamedTemporaryFile('w', suffix='.html', delete=False, encoding='utf-8') as fh:
            fh.write(wmd); tmp2 = fh.name
        raw = os.path.join(tempfile.gettempdir(), name + '_wmd.pdf')
        subprocess.run(common + ['--no-pdf-header-footer', '--print-to-pdf=' + raw, 'file://' + tmp2],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        wout = os.path.join(DEST, 'Bestellung', 'WIRmachenDRUCK')
        os.makedirs(wout, exist_ok=True)
        fname = ORDER[name] + (f'_rund-{trim}mm_Datenformat-{page}mm_PDF-X-1a.pdf' if rund else f'_{trim}mm_Datenformat-{page}mm_PDF-X-1a.pdf')
        to_pdfx1a(raw, os.path.join(wout, fname), ORDER[name], WMD_BLEED, page)
        os.unlink(tmp2); os.unlink(raw)
    os.unlink(tmp)
    print('ok', name)

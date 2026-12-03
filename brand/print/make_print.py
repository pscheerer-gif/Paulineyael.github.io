"""Druckvorlagen für Ungesagt 0711: drei A4-Plakate und vier runde Sticker (5 cm).

Aufruf:  python brand/print/make_print.py <Zielordner>
Braucht: segno (QR-Code) und Google Chrome (rendert PDF und PNG).
"""
import os, subprocess, sys, tempfile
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
.state i{{display:inline-block;width:2.6mm;height:2.6mm;border-radius:50%;background:{BERN};box-shadow:0 0 3mm 1mm rgba(200,138,75,.7);margin-left:2.5mm;vertical-align:.2mm}}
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
def sticker(inner, bg, css=''):
    return f'''<!doctype html><html lang="de"><head><meta charset="utf-8"><style>{BASE}
@page{{size:54mm 54mm;margin:0}}
body{{width:54mm;height:54mm;overflow:hidden;background:{bg};position:relative}}
.c{{position:absolute;left:4mm;top:4mm;width:46mm;height:46mm;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}}
{css}</style></head><body><div class="c">{inner}</div></body></html>'''

s_neu = sticker(f'''
<div class="label" style="font-size:5.2pt;color:{BERN};letter-spacing:.2em"><span style="display:inline-block;width:1.6mm;height:1.6mm;border-radius:50%;background:{BERN};box-shadow:0 0 1.6mm .5mm rgba(200,138,75,.8);margin-right:1.2mm;vertical-align:.1mm"></span>1 neue Nachricht</div>
<p class="serif" style="font-style:italic;font-size:15pt;line-height:1.05;color:{SCHRIFT};margin:2.5mm 0 3mm">Vielleicht<br>ist sie für dich.</p>
<div class="mono" style="font-size:6.2pt;color:{SCHRIFT};letter-spacing:.06em">{URL}</div>''', NACHT)

s_hier = sticker(f'''
<img src="{L}ungesagt-signet-nacht-transparent.svg" style="width:11mm;margin-bottom:1.5mm">
<p class="serif" style="font-size:12.5pt;line-height:1.08;color:{SCHRIFT}">Hier ist etwas<br><i>ungesagt</i> geblieben.</p>
<div class="mono" style="font-size:5.8pt;color:{NEBEL};margin-top:2.5mm;letter-spacing:.06em">{URL}</div>''', NACHT)

s_papier = sticker(f'''
<div class="label" style="font-size:5pt;color:{NEBEL_H}">An:</div>
<div class="mono" style="font-size:7.2pt;letter-spacing:.12em;color:{TINTE};margin-top:.6mm">DICH.</div>
<div style="margin:2.5mm 0;max-width:33mm;border:.35mm solid {TINTE};border-radius:3.5mm;padding:2mm 3mm;border-left:.8mm solid {BERN_T}"><p class="serif" style="font-size:10.5pt;line-height:1.1;color:{TINTE}">Ich hab mich nicht getraut.</p></div>
<div class="mono" style="font-size:5.8pt;color:{BERN_T};letter-spacing:.06em">{URL}</div>''', '#ece6dc')

s_stempel = sticker(f'<img src="{L}ungesagt-stempel-adresse-nacht.svg" style="width:47mm;height:47mm">', NACHT,
                    '.c{left:3.5mm;top:3.5mm;width:47mm;height:47mm}')

JOBS = [
    ('Plakat-1_Gesucht_Abreisszettel', gesucht, '210mm', (794, 1123)),
    ('Plakat-2_Nicht-zugestellt_dunkel', zugestellt, '210mm', (794, 1123)),
    ('Plakat-3_Zum-Ausfuellen', ausfuellen, '210mm', (794, 1123)),
    ('Sticker-1_Neue-Nachricht', s_neu, '54mm', (204, 204)),
    ('Sticker-2_Hier-ungesagt', s_hier, '54mm', (204, 204)),
    ('Sticker-3_An-dich_hell', s_papier, '54mm', (204, 204)),
    ('Sticker-4_Stempel', s_stempel, '54mm', (204, 204)),
]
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
    os.unlink(tmp)
    print('ok', name)

"""Baut das Markenbuch von Ungesagt 0711.

Quelle: brand/markenbuch.md (Text) und brand/tokens.json (Farben, Schrift, Abstände).
Ergebnis:
  brand/README.md            – Markenbuch für GitHub
  <ziel>/Markenbuch.pdf      – wenn ein Zielordner angegeben ist, dazu Logos und Tokens

Aufruf:  python3 brand/build_markenbuch.py [Zielordner]
"""
import html, json, os, re, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
text = open(os.path.join(HERE, 'markenbuch.md'), encoding='utf-8').read()
tokens = json.load(open(os.path.join(HERE, 'tokens.json'), encoding='utf-8'))

LOGOS = [
    ('Wortmarke Nacht', 'ungesagt-wortmarke-nacht.svg'),
    ('Wortmarke Papier', 'ungesagt-wortmarke-papier.svg'),
    ('Lockup', 'ungesagt-lockup-nacht.svg'),
    ('Signet Nacht', 'ungesagt-signet-nacht.svg'),
    ('Signet Papier', 'ungesagt-signet-papier.svg'),
    ('Stempel Nacht', 'ungesagt-stempel-nacht.svg'),
    ('Stempel Papier', 'ungesagt-stempel-papier.svg'),
    ('Stempel Adresse', 'ungesagt-stempel-adresse-nacht.svg'),
    ('Favicon', 'ungesagt-favicon.svg'),
    ('Wortmarke einfarbig', 'ungesagt-wortmarke-einfarbig.svg'),
    ('Signet einfarbig', 'ungesagt-signet-einfarbig.svg'),
]

def tables():
    out = ['## Werte', '', '### Farben', '', '| Token | Nacht | Papier | Wofür |', '| --- | --- | --- | --- |']
    for t in tokens['color']['tokens']:
        v = t['value']
        out.append(f"| `{t['name']}` | {v['nacht']} | {v['papier']} | {t['usage']} |")
    out += ['', '### Schrift', '', '| Stil | Schrift | Größe | Wofür |', '| --- | --- | --- | --- |']
    for g in tokens['type']['groups']:
        fam = 'Cormorant Garamond' if g['family'] == 'serif' else 'Space Mono'
        for st in g['styles']:
            it = ' kursiv' if st.get('fontStyle') == 'italic' else ''
            out.append(f"| `{st['name']}` | {fam}{it} | {st['fontSize']} | {st['usage']} |")
    out += ['', '### Abstände und Ecken', '', '| Token | Wert | Wofür |', '| --- | --- | --- |']
    for fam in ('spacing', 'radius', 'shadow'):
        for t in tokens[fam]['tokens']:
            out.append(f"| `{t['name']}` | {t['value']} | {t['usage']} |")
    out += ['', 'Die Schriftdateien liegen im Ordner `fonts/` der Website. Beide Schriften stehen unter der SIL Open Font License.']
    return '\n'.join(out)

def logo_gallery(prefix):
    rows = ['## Logo-Dateien', '']
    for name, f in LOGOS:
        rows.append(f'**{name}** · [{f}]({prefix}{f})')
        rows.append('')
        rows.append(f'<img src="{prefix}{f}" alt="{name}" height="120">')
        rows.append('')
    return '\n'.join(rows)

def assemble(prefix):
    head = f'# Ungesagt 0711 · Markenbuch\n\n<img src="{prefix}ungesagt-lockup-nacht.svg" alt="Ungesagt 0711" width="560">\n\n'
    body = re.sub(r'`(ungesagt-[a-z-]+\.svg)`', lambda m: f'[`{m.group(1)}`]({prefix}{m.group(1)})', text)
    return head + body.strip() + '\n\n' + tables() + '\n\n' + logo_gallery(prefix) + '\n'

open(os.path.join(HERE, 'README.md'), 'w', encoding='utf-8').write(
    '<!-- Wird von build_markenbuch.py erzeugt. Text in markenbuch.md ändern. -->\n' + assemble('logos/'))

# ---------- PDF + Ordner ----------
if len(sys.argv) < 2:
    sys.exit(0)
dest = sys.argv[1]
os.makedirs(os.path.join(dest, 'Logos'), exist_ok=True)
for _, f in LOGOS + [('', 'ungesagt-wortmarke-nacht-transparent.svg'), ('', 'ungesagt-wortmarke-papier-transparent.svg')]:
    shutil.copy2(os.path.join(HERE, 'logos', f), os.path.join(dest, 'Logos', f))
shutil.copy2(os.path.join(HERE, 'tokens.json'), os.path.join(dest, 'tokens.json'))
shutil.copy2(os.path.join(HERE, 'markenbuch.md'), os.path.join(dest, 'Markenbuch.md'))

def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r'\[`([^`]+)`\]\([^)]+\)', r'<code>\1</code>', s)
    s = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', s)
    s = re.sub(r'`([^`]+)`', r'<code>\1</code>', s)
    s = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(r'\*([^*]+)\*', r'<em>\1</em>', s)
    return s

def md_to_html(md):
    out, lines, i = [], md.split('\n'), 0
    while i < len(lines):
        l = lines[i]
        if l.startswith('<img') or l.startswith('<!--'):
            out.append(l if l.startswith('<img') else ''); i += 1
        elif l.startswith('#'):
            n = len(l) - len(l.lstrip('#')); out.append(f'<h{n}>{inline(l[n:].strip())}</h{n}>'); i += 1
        elif l.startswith('|'):
            rows = []
            while i < len(lines) and lines[i].startswith('|'):
                rows.append([c.strip() for c in lines[i].strip('|').split('|')]); i += 1
            t = '<table><tr>' + ''.join(f'<th>{inline(c)}</th>' for c in rows[0]) + '</tr>'
            for r in rows[2:]:
                cells = []
                for c in r:
                    sw = f'<span class="sw" style="background:{c}"></span>' if re.fullmatch(r'#[0-9a-f]{6}', c) else ''
                    cells.append(f'<td>{sw}{inline(c)}</td>')
                t += '<tr>' + ''.join(cells) + '</tr>'
            out.append(t + '</table>')
        elif l.startswith('- '):
            items = []
            while i < len(lines) and lines[i].startswith('- '):
                items.append(f'<li>{inline(lines[i][2:])}</li>'); i += 1
            out.append('<ul>' + ''.join(items) + '</ul>')
        elif l.strip():
            out.append(f'<p>{inline(l)}</p>'); i += 1
        else:
            i += 1
    return '\n'.join(out)

fonts = 'file://' + os.path.join(ROOT, 'fonts') + '/'
doc = f'''<!doctype html><html lang="de"><head><meta charset="utf-8"><style>
@font-face{{font-family:"Cormorant Garamond";src:url({fonts}cormorant-garamond-400-normal.woff2)}}
@font-face{{font-family:"Cormorant Garamond";font-style:italic;src:url({fonts}cormorant-garamond-400-italic.woff2)}}
@font-face{{font-family:"Space Mono";src:url({fonts}space-mono-400-normal.woff2)}}
@page{{size:A4;margin:0}}
html{{background:#080808;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
body{{margin:0;padding:22mm 20mm;background:#080808;color:#d4cfc7;font-family:"Space Mono",monospace;font-size:9.5pt;line-height:1.7}}
h1{{font-family:"Cormorant Garamond",serif;font-style:italic;font-weight:400;font-size:34pt;margin:0 0 8mm;color:#d4cfc7}}
h2{{font-family:"Cormorant Garamond",serif;font-weight:400;font-size:22pt;margin:12mm 0 4mm;color:#d4cfc7;break-after:avoid;border-top:1px solid #23211f;padding-top:6mm}}
h3{{font-size:8.5pt;letter-spacing:.2em;text-transform:uppercase;color:#c88a4b;font-weight:400;margin:7mm 0 3mm}}
p,li{{color:#b9b3aa}} strong{{color:#d4cfc7;font-weight:400}} em{{font-family:"Cormorant Garamond",serif;font-size:1.25em;color:#d4cfc7}}
code{{color:#e3a35f;font-family:"Space Mono",monospace;font-size:.92em}}
ul{{padding-left:5mm}} li{{margin:1.5mm 0}}
table{{width:100%;border-collapse:collapse;margin:3mm 0;font-size:8pt;break-inside:auto}} tr{{break-inside:avoid}}
th{{text-align:left;font-weight:400;color:#8a847c;letter-spacing:.12em;text-transform:uppercase;font-size:7pt;border-bottom:1px solid #23211f;padding:2mm 2mm 2mm 0}}
td{{border-bottom:1px solid #1a1816;padding:2mm 2mm 2mm 0;vertical-align:top;color:#b9b3aa}}
.sw{{display:inline-block;width:9px;height:9px;border-radius:50%;margin-right:5px;vertical-align:-1px;box-shadow:0 0 0 1px #23211f}}
img{{max-width:100%;break-inside:avoid}} p:has(img){{margin:2mm 0 6mm}}
</style></head><body>{md_to_html(assemble('file://' + os.path.join(HERE, 'logos') + '/'))}</body></html>'''
with tempfile.NamedTemporaryFile('w', suffix='.html', delete=False, encoding='utf-8') as fh:
    fh.write(doc); tmp = fh.name
chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
subprocess.run([chrome, '--headless=new', '--disable-gpu', '--allow-file-access-from-files', '--no-pdf-header-footer',
                '--virtual-time-budget=4000', '--print-to-pdf=' + os.path.join(dest, 'Markenbuch.pdf'), 'file://' + tmp],
               check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
os.unlink(tmp)
print('ok', dest)

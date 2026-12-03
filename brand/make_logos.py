"""Erzeugt die Logo-Dateien von Ungesagt 0711 als SVG (Schrift in Pfade umgewandelt)."""
import math, os, sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

FONTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'fonts') + '/'
OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

class Face:
    def __init__(self, file):
        self.f = TTFont(FONTS + file)
        self.gs = self.f.getGlyphSet()
        self.cmap = self.f.getBestCmap()
        self.upm = self.f['head'].unitsPerEm
        self.hmtx = self.f['hmtx']
        os2 = self.f['OS/2']
        self.cap = getattr(os2, 'sCapHeight', 0) or 700
        self.xh = getattr(os2, 'sxHeight', 0) or 450

    def glyph(self, ch, size, x, y):
        """Pfad eines Zeichens, Grundlinie bei y, links bei x. Gibt (d, advance) zurück."""
        name = self.cmap[ord(ch)]
        s = size / self.upm
        pen = SVGPathPen(self.gs)
        tp = TransformPen(pen, (s, 0, 0, -s, x, y))
        self.gs[name].draw(tp)
        return pen.getCommands(), self.hmtx[name][0] * s

    def width(self, text, size, track=0):
        s = size / self.upm
        return sum(self.hmtx[self.cmap[ord(c)]][0] * s for c in text) + track * (len(text) - 1)

    def run(self, text, size, x, y, track=0):
        out = []
        for c in text:
            if c != ' ':
                d, adv = self.glyph(c, size, x, y)
                out.append(d)
            else:
                adv = self.hmtx[self.cmap[32]][0] * size / self.upm
            x += adv + track
        return out, x

serif_i = Face('cormorant-garamond-400-italic.woff2')
mono = Face('space-mono-400-normal.woff2')

# Farben
NACHT, PAPIER, NEBEL, BERNSTEIN = '#080808', '#d4cfc7', '#8a847c', '#c88a4b'
TINTE, PAPIER_HELL, NEBEL_HELL, BERNSTEIN_TIEF = '#16120f', '#ece6dc', '#6b645c', '#9a5f27'

FADE = [1, 1, 1, 0.9, 0.78, 0.62, 0.46, 0.32]   # das Wort läuft aus

def svg(w, h, body, bg=None, title='Ungesagt 0711'):
    bgr = f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" width="{w:.0f}" height="{h:.0f}" '
            f'role="img" aria-label="{title}"><title>{title}</title>{bgr}{body}</svg>\n')

def glow_filter(fid, r):
    return (f'<filter id="{fid}" x="-200%" y="-200%" width="500%" height="500%">'
            f'<feGaussianBlur stdDeviation="{r}" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="b"/>'
            f'<feMergeNode in="SourceGraphic"/></feMerge></filter>')

def dot(cx, cy, r, color, glow=True, fid='g'):
    halo = f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r*2.6:.1f}" fill="{color}" opacity=".16"/>' if glow else ''
    filt = f' filter="url(#{fid})"' if glow else ''
    return halo + f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{color}"{filt}/>'

# ---------------- Wortmarke ----------------
def wordmark(ink, sub, amber, glow=True, fade=True):
    size = 200
    x0, base = 20, 190
    parts, x = [], x0
    for i, c in enumerate('ungesagt'):
        d, adv = serif_i.glyph(c, size, x, base)
        op = FADE[i] if fade else 1
        parts.append(f'<path d="{d}" fill="{ink}"' + (f' fill-opacity="{op}"' if op < 1 else '') + '/>')
        x += adv
    # der Punkt, der nie gesetzt wurde: glimmt
    r = 13
    dx = x + 22 + r
    body = ''.join(parts) + dot(dx, base - r, r, amber, glow)
    # 0711 als Vorwahl, hochgestellt wie eine Postleitzahl
    mx = dx + r + 46
    msize = 44
    digits, mend = mono.run('0711', msize, mx, base - 96, track=10)
    body += f'<path d="{" ".join(digits)}" fill="{sub}"/>'
    # Haarlinie unter der 0711
    body += f'<rect x="{mx:.1f}" y="{base - 80:.1f}" width="{mend - 10 - mx:.1f}" height="2" fill="{sub}" opacity=".55"/>'
    w = mend + 10
    return w, 262, ('<defs>' + glow_filter('g', 7) + '</defs>' if glow else '') + body

# ---------------- Signet: nie zugestellte Sprechblase ----------------
def signet(ink, amber, glow=True, size=512, with_dot=True):
    s = size / 512
    # Sprechblase mit Zipfel unten links, als Kontur
    bx, by, bw, bh, rr = 52*s, 84*s, 330*s, 250*s, 84*s
    sw = 11*s
    bubble = (f'<path d="M{bx+rr:.1f},{by:.1f} H{bx+bw-rr:.1f} A{rr:.1f},{rr:.1f} 0 0 1 {bx+bw:.1f},{by+rr:.1f} '
              f'V{by+bh-rr:.1f} A{rr:.1f},{rr:.1f} 0 0 1 {bx+bw-rr:.1f},{by+bh:.1f} H{bx+150*s:.1f} '
              f'L{bx+70*s:.1f},{by+bh+70*s:.1f} L{bx+rr+12*s:.1f},{by+bh:.1f} H{bx+rr:.1f} '
              f'A{rr:.1f},{rr:.1f} 0 0 1 {bx:.1f},{by+bh-rr:.1f} V{by+rr:.1f} A{rr:.1f},{rr:.1f} 0 0 1 {bx+rr:.1f},{by:.1f} Z" '
              f'fill="none" stroke="{ink}" stroke-width="{sw:.1f}" stroke-linejoin="round"/>')
    # kursives u in der Blase
    usize = 250*s
    uw = serif_i.width('u', usize)
    d, _ = serif_i.glyph('u', usize, bx + bw/2 - uw/2 + 6*s, by + bh/2 + 62*s)
    u = f'<path d="{d}" fill="{ink}"/>'
    # der glimmende Punkt rechts unten: "nicht zugestellt"
    r = 30*s
    pt = dot(bx + bw + 40*s, by + bh + 34*s, r, amber, glow, 'gs') if with_dot else ''
    defs = '<defs>' + glow_filter('gs', 14*s) + '</defs>' if (glow and with_dot) else ''
    return size, size, defs + bubble + u + pt

# ---------------- Stempel: Poststempel zum Teilen ----------------
def stamp(ink, amber, glow=True, size=600, text='UNGESAGT · NICHT ZUGESTELLT · STUTTGART 0711 · '):
    cx = cy = size / 2
    R1, R2 = size*0.47, size*0.455
    R3 = size*0.315
    body = (f'<circle cx="{cx}" cy="{cy}" r="{R1:.1f}" fill="none" stroke="{ink}" stroke-width="2.5"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{R3:.1f}" fill="none" stroke="{ink}" stroke-width="1.5" opacity=".6"/>')
    tsize = size * 0.05
    rad = (R2 + R3) / 2 - tsize * 0.32
    total = mono.width(text, tsize, track=0)
    # Laufweite so wählen, dass der Text genau einmal herum passt
    track = (2 * math.pi * rad - total) / len(text)
    ang = -math.pi / 2
    paths = []
    for c in text:
        adv = mono.hmtx[mono.cmap[ord(c)]][0] * tsize / mono.upm
        step = (adv + track) / rad
        if c != ' ':
            mid = ang + (adv / 2) / rad
            d, _ = mono.glyph(c, tsize, -adv / 2, tsize * 0.35)
            deg = math.degrees(mid) + 90
            px, py = cx + rad * math.cos(mid), cy + rad * math.sin(mid)
            paths.append(f'<path d="{d}" fill="{ink}" transform="translate({px:.2f},{py:.2f}) rotate({deg:.2f})"/>')
        ang += step
    body += ''.join(paths)
    # Mitte: Sprechblase klein + Punkt
    sw_, sh_, sig = signet(ink, amber, glow, size=int(size*0.5))
    body += f'<g transform="translate({cx - size*0.25:.1f},{cy - size*0.25:.1f})">{sig}</g>'
    return size, size, body

def write(name, w, h, body, bg=None):
    with open(os.path.join(OUT, name), 'w') as fh:
        fh.write(svg(w, h, body, bg))

# Varianten
for tag, ink, sub, amber, bg in [('nacht', PAPIER, NEBEL, BERNSTEIN, NACHT), ('papier', TINTE, NEBEL_HELL, BERNSTEIN_TIEF, PAPIER_HELL)]:
    w, h, b = wordmark(ink, sub, amber, glow=(tag == 'nacht'))
    write(f'ungesagt-wortmarke-{tag}.svg', w, h, b, bg)
    write(f'ungesagt-wortmarke-{tag}-transparent.svg', w, h, b)
    w, h, b = signet(ink, amber, glow=(tag == 'nacht'))
    write(f'ungesagt-signet-{tag}.svg', w, h, b, bg)
    write(f'ungesagt-signet-{tag}-transparent.svg', w, h, b)
    w, h, b = stamp(ink, amber, glow=(tag == 'nacht'))
    write(f'ungesagt-stempel-{tag}.svg', w, h, b, bg)

# Sticker-Stempel mit Adresse im Ring
w, h, b = stamp(PAPIER, BERNSTEIN, True, text='UNGESAGT0711.DE · NICHT ZUGESTELLT · STUTTGART · ')
write('ungesagt-stempel-adresse-nacht.svg', w, h, b, NACHT)

# Einfarbig (z. B. für Stempel, Gravur, Sticker)
w, h, b = wordmark(TINTE, TINTE, TINTE, glow=False, fade=False)
write('ungesagt-wortmarke-einfarbig.svg', w, h, b)
w, h, b = signet(TINTE, TINTE, glow=False)
write('ungesagt-signet-einfarbig.svg', w, h, b)

# Lockup: Signet + Wortmarke
sw_, sh_, sig = signet(PAPIER, BERNSTEIN, True, size=230, with_dot=False)  # nur ein Punkt: der der Wortmarke
ww, wh, wb = wordmark(PAPIER, NEBEL, BERNSTEIN, True)
sig_off = 34  # Blase sitzt auf Höhe der Kleinbuchstaben
wb2 = wb.replace('id="g"', 'id="g2"').replace('url(#g)', 'url(#g2)')
lock = '<g transform="translate(0,' + str(sig_off) + ')">' + sig + '</g><g transform="translate(196,0)">' + wb2 + '</g>'
write('ungesagt-lockup-nacht.svg', 196 + ww, wh, lock, NACHT)

# Favicon (klein, ohne u, damit es bei 16px lesbar bleibt)
def favicon():
    s = 64
    body = (f'<rect width="64" height="64" rx="14" fill="{NACHT}"/>'
            f'<path d="M16,12 H40 A12,12 0 0 1 52,24 V36 A12,12 0 0 1 40,48 H24 L14,57 L16,48 A10,10 0 0 1 8,38 V22 A10,10 0 0 1 16,12 Z" '
            f'fill="none" stroke="{PAPIER}" stroke-width="4" stroke-linejoin="round"/>'
            f'<circle cx="52" cy="52" r="7" fill="{BERNSTEIN}"/>')
    return s, s, body
w, h, b = favicon()
write('ungesagt-favicon.svg', w, h, b)
print('ok', sorted(os.listdir(OUT)))

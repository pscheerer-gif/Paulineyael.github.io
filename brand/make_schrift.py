"""Kursive „Ungesagt Brief“: IM Fell Double Pica Italic (SIL OFL), Größe an Cormorant Garamond angeglichen, ergänzt um ≠.

Aufruf: python brand/make_schrift.py IMFELLDoublePica-Italic.ttf fonts/ungesagt-brief-400-italic CormorantGaramond-Italic.ttf
Quellen: github.com/google/fonts (ofl/imfelldoublepica, ofl/cormorantgaramond)
"""
import sys
from fontTools.ttLib import TTFont
from fontTools.ttLib.scaleUpem import scale_upem
from fontTools import subset
src,out=sys.argv[1:3]
f=TTFont(src); scale_upem(f,893); f['head'].unitsPerEm=1000
from fontTools.pens.ttGlyphPen import TTGlyphPen
# Das Ungleich-Zeichen fehlt in Fell: aus der kursiven Cormorant (ebenfalls OFL) uebernommen
k=TTFont(sys.argv[3]); kg=k.getBestCmap()[0x2260]; pen=TTGlyphPen(None)
from fontTools.pens.recordingPen import DecomposingRecordingPen
r=DecomposingRecordingPen(k.getGlyphSet()); k.getGlyphSet()[kg].draw(r); r.replay(pen)
f.setGlyphOrder(f.getGlyphOrder()+['notequal'] if 'notequal' not in f.getGlyphOrder() else f.getGlyphOrder())
f['glyf']['notequal']=pen.glyph(); f['hmtx']['notequal']=k['hmtx'][kg]
for t in f['cmap'].tables:
    if t.isUnicode(): t.cmap[0x2260]='notequal'
o=subset.Options(); o.layout_features=['*']; o.name_IDs=['*']; o.notdef_outline=True
s=subset.Subsetter(o); s.populate(unicodes=[*range(0x20,0x180),0x1e9e,*range(0x2010,0x2040),0x20ac,0x2190,0x2192,0x2260,0x2212]); s.subset(f)
for n in f['name'].names:
    if n.nameID in(1,3,4,6,16): n.string='UngesagtBriefItalic' if n.nameID==6 else 'Ungesagt Brief Italic'
f['OS/2'].sxHeight=386
f.save(out+'.ttf'); f.flavor='woff2'; f.save(out+'.woff2')
c=f.getBestCmap(); print([x for x in 'äöüÄÖÜß„“‚‘’…–—≠·?!éè' if ord(x) not in c], f['hhea'].ascent,f['hhea'].descent)

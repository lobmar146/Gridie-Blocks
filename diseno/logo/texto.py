from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
_f = {}
def fuente(peso='ExtraBold'):
    if peso not in _f: _f[peso] = TTFont(f'/usr/share/fonts/opentype/inter/Inter-{peso}.otf')
    return _f[peso]
def ancho(texto, size, ls=0, peso='ExtraBold'):
    f = fuente(peso); upm = f['head'].unitsPerEm; cmap = f.getBestCmap(); hm = f['hmtx']
    return sum(hm[cmap[ord(c)]][0] for c in texto) * size / upm + ls * (len(texto) - 1)
def camino(texto, size, x, y, ls=0, peso='ExtraBold', anchor='start'):
    f = fuente(peso); upm = f['head'].unitsPerEm; cmap = f.getBestCmap(); gs = f.getGlyphSet(); hm = f['hmtx']
    s = size / upm
    if anchor == 'middle': x -= ancho(texto, size, ls, peso) / 2
    pen = SVGPathPen(gs); cx = x
    for c in texto:
        g = cmap[ord(c)]
        gs[g].draw(TransformPen(pen, (s, 0, 0, -s, cx, y)))
        cx += hm[g][0] * s + ls
    return pen.getCommands()

import sys; sys.path.insert(0, '.')
from texto import camino, ancho
VERDE, ROJO, FONDO, BLANCO = '#26472d', '#db2c23', '#202020', '#ffffff'

def bloque(x, y, w, h, color, r=10, n=1, arriba=True, abajo=True, extra=''):
    a, b, c = max(14*n, r + 4), 8*n, 18*n
    top = f'H {x+a} l {b} {b} h {c} l {-b} {-b}' if arriba else ''
    bot = f'H {x+a+2*b+c} l {-b} {b} h {-c} l {-b} {-b}' if abajo else ''
    return (f'<path fill="{color}" {extra} d="M {x+r} {y} {top} H {x+w-r} A {r} {r} 0 0 1 {x+w} {y+r} '
            f'V {y+h-r} A {r} {r} 0 0 1 {x+w-r} {y+h} {bot} H {x+r} A {r} {r} 0 0 1 {x} {y+h-r} V {y+r} A {r} {r} 0 0 1 {x+r} {y} Z"/>')

def defs(p=''):
    return f'''<defs>
  <radialGradient id="{p}brillo"><stop offset="0" stop-color="#ff5a4f" stop-opacity=".6"/><stop offset="1" stop-color="#ff5a4f" stop-opacity="0"/></radialGradient>
  <radialGradient id="{p}led" cx=".38" cy=".35" r=".7"><stop offset="0" stop-color="#ff8a80"/><stop offset=".55" stop-color="#ef3b30"/><stop offset="1" stop-color="#b3261e"/></radialGradient>
  <pattern id="{p}grilla" width="32" height="32" patternUnits="userSpaceOnUse"><circle cx="16" cy="16" r="1.6" fill="#fff" opacity=".07"/></pattern>
</defs>'''

def luz(cx, cy, r, p=''):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r*2}" fill="url(#{p}brillo)"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#{p}led)"/>'
            f'<circle cx="{cx - r*.32}" cy="{cy - r*.34}" r="{r*.24}" fill="#fff" opacity=".55"/>')

# ---------- Ícono 512 ----------
def icono(fondo=True, grilla=True):
    s = ''
    if fondo:
        s += f'<rect width="512" height="512" rx="112" fill="{FONDO}"/>'
        if grilla: s += '<rect width="512" height="512" rx="112" fill="url(#grilla)"/>'
    s += bloque(52, 156, 408, 224, BLANCO, r=46, n=4)
    s += f'<path fill="{VERDE}" d="{camino("Gr", 196, 250, 342, ls=-5, anchor="middle")}"/>'
    s += luz(420, 132, 46)
    return s

import re
def redondear(t): return re.sub(r'(\d+\.\d)\d+', r'\1', t)
def svg(w, h, cuerpo, p=''):
    return redondear(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="Inter, sans-serif">{defs(p)}{cuerpo}</svg>')

open('icono.svg', 'w').write(svg(512, 512, icono()))
open('icono-sin-grilla.svg', 'w').write(svg(512, 512, icono(grilla=False)))

# ---------- Miniatura para WhatsApp / redes 1200x630 ----------
def palabra(cx, y, fs, blocks=True, color_blocks=None):
    ls = -fs*0.015; pad = fs*0.2; h = fs*1.24
    wG, wI, wB = ancho('GrID', fs, ls), ancho('IE', fs, ls), ancho('Blocks', fs, ls)
    gap1, gap2 = fs*0.06, fs*0.26
    if not blocks: wB = gap2 = 0
    total = wG + 2*pad + gap1 + wI + gap2 + wB
    x = cx - total/2
    s = bloque(x, y - fs*0.98, wG + 2*pad, h, BLANCO, r=h*0.22, n=fs/62)
    s += f'<path fill="{VERDE}" d="{camino("GrID", fs, x+pad, y, ls)}"/>'
    xi = x + wG + 2*pad + gap1
    s += f'<path fill="{ROJO}" d="{camino("IE", fs, xi, y, ls)}"/>'
    if blocks: s += f'<path fill="{color_blocks or BLANCO}" d="{camino("Blocks", fs, xi + wI + gap2, y, ls)}"/>'
    return s

def bloque_c(x, y, w, titulo, hijos, color='#00796B', n=1.2):
    h1, arm, h2, r = 54, 20, 30, 10
    a, b, c = 14*n, 8*n, 18*n
    hin = sum(hh for _, _, hh in hijos)
    yb = y + h1 + hin
    d = (f'M {x+r} {y} H {x+w-r} A {r} {r} 0 0 1 {x+w} {y+r} V {y+h1-r} A {r} {r} 0 0 1 {x+w-r} {y+h1} '
         f'H {x+arm+a+2*b+c} l {-b} {b} h {-c} l {-b} {-b} H {x+arm} V {yb} H {x+w-r} '
         f'A {r} {r} 0 0 1 {x+w} {yb+r} V {yb+h2-r} A {r} {r} 0 0 1 {x+w-r} {yb+h2} H {x+r} '
         f'A {r} {r} 0 0 1 {x} {yb+h2-r} V {y+r} A {r} {r} 0 0 1 {x+r} {y} Z')
    s = f'<path fill="{color}" d="{d}"/>'
    # ícono de repetir + título
    s += (f'<g transform="translate({x+18} {y+15})" fill="none" stroke="#fff" stroke-width="3.2" stroke-linecap="round">'
          f'<path d="M 4 12 A 9 9 0 0 1 20 6"/><path d="M 20 1 V 7 H 14"/><path d="M 20 14 A 9 9 0 0 1 4 20"/><path d="M 4 25 V 19 H 10"/></g>')
    s += f'<text x="{x+52}" y="{y+35}" font-size="21" font-weight="700" fill="#fff">{titulo}</text>'
    yy = y + h1
    for texto, col, hh in hijos:
        s += bloque(x+arm, yy, w - arm - 18, hh, col, r=8, n=n)
        s += f'<text x="{x+arm+16}" y="{yy+hh/2+7}" font-size="19" font-weight="700" fill="#fff">{texto}</text>'
        yy += hh
    return s

def placa(x, y):
    w, h = 330, 210
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="#00878F"/>'
    s += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="none" stroke="#006b72" stroke-width="3"/>'
    for hx, hy in [(x+14, y+h-14), (x+w-14, y+14), (x+w-14, y+h-14)]:
        s += f'<circle cx="{hx}" cy="{hy}" r="6" fill="{FONDO}"/>'
    # USB y alimentación
    s += f'<rect x="{x-14}" y="{y+40}" width="54" height="46" rx="4" fill="#b8c0c8"/><rect x="{x-14}" y="{y+124}" width="44" height="40" rx="5" fill="#1a1a1a"/>'
    # tira de pines digital
    s += f'<rect x="{x+110}" y="{y+14}" width="200" height="20" rx="3" fill="#111"/>'
    pins = []
    for i in range(10):
        px = x + 118 + i*19
        s += f'<rect x="{px}" y="{y+19}" width="9" height="10" fill="#5a5a5a"/>'
        pins.append(px + 4.5)
    s += f'<text x="{pins[1]}" y="{y+52}" text-anchor="middle" font-size="13" font-weight="700" fill="#d8f1f2">GND</text>'
    s += f'<text x="{pins[3]}" y="{y+52}" text-anchor="middle" font-size="13" font-weight="700" fill="#d8f1f2">13</text>'
    # chip
    s += f'<rect x="{x+150}" y="{y+120}" width="150" height="40" rx="4" fill="#161616"/>'
    for i in range(12):
        s += f'<rect x="{x+156+i*12}" y="{y+114}" width="5" height="6" fill="#aaa"/><rect x="{x+156+i*12}" y="{y+160}" width="5" height="6" fill="#aaa"/>'
    s += f'<text x="{x+70}" y="{y+112}" font-size="34" font-weight="800" fill="#fff" opacity=".92">UNO</text>'
    s += f'<circle cx="{x+80}" cy="{y+150}" r="5" fill="#ffd54f"/><text x="{x+92}" y="{y+155}" font-size="13" font-weight="600" fill="#d8f1f2">ON</text>'
    return s, pins[1], pins[3], y+24

def led(cx, ytop, s=1.0):
    w, h = 40*s, 50*s
    o = f'<circle cx="{cx}" cy="{ytop+h*.45}" r="{60*s}" fill="url(#brillo)"/>'
    o += f'<path fill="url(#led)" d="M {cx-w/2} {ytop+h} V {ytop+w/2} A {w/2} {w/2} 0 0 1 {cx+w/2} {ytop+w/2} V {ytop+h} Z"/>'
    o += f'<path fill="#fff" opacity=".4" d="M {cx-w/2+6*s} {ytop+h-6*s} V {ytop+w/2} A {w/2-6*s} {w/2-6*s} 0 0 1 {cx-3*s} {ytop+7*s} V {ytop+h-6*s} Z"/>'
    o += f'<rect x="{cx-w/2-5*s}" y="{ytop+h}" width="{w+10*s}" height="{9*s}" rx="{3*s}" fill="#9f1d17"/>'
    return o, cx-9*s, cx+9*s, ytop+h+9*s

def chip(cx, cy, num, texto, color):
    w = 210
    s = f'<rect x="{cx-w/2}" y="{cy-24}" width="{w}" height="48" rx="24" fill="#2b2b2b" stroke="#3d3d3d" stroke-width="2"/>'
    s += f'<circle cx="{cx-w/2+24}" cy="{cy}" r="16" fill="{color}"/>'
    s += f'<text x="{cx-w/2+24}" y="{cy+6}" text-anchor="middle" font-size="17" font-weight="800" fill="#fff">{num}</text>'
    s += f'<text x="{cx-w/2+52}" y="{cy+7}" font-size="20" font-weight="700" fill="#eee">{texto}</text>'
    return s

def miniatura():
    s = f'<rect width="1200" height="630" fill="{FONDO}"/>'
    s += '<radialGradient id="halo" cx=".5" cy="0" r=".75"><stop offset="0" stop-color="#2f5a39" stop-opacity=".55"/><stop offset="1" stop-color="#202020" stop-opacity="0"/></radialGradient>'
    s += '<rect width="1200" height="630" fill="url(#halo)"/><rect width="1200" height="630" fill="url(#grilla)"/>'
    s += palabra(600, 148, 86)
    tag = 'Programá Arduino con bloques, conectá el circuito y probalo en el simulador'
    s += f'<text x="600" y="210" text-anchor="middle" font-size="26" font-weight="500" fill="#cfcfcf">{tag}</text>'
    # programa
    s += bloque_c(70, 286, 330, 'Ejecutar por siempre', [
        ('Encender Led en Pin 13', '#0D47A1', 46), ('Esperar 1 segundo', '#84651d', 46),
        ('Apagar Led en Pin 13', '#0D47A1', 46), ('Esperar 1 segundo', '#84651d', 46)])
    # pasos
    for i, (t, c) in enumerate([('Programá', '#0D47A1'), ('Conectá', ROJO), ('Probá', '#1B8A3A')]):
        s += chip(600, 340 + i*78, i+1, t, c)
        if i < 2: s += f'<path d="M 600 {366+i*78} v 26" stroke="#4a4a4a" stroke-width="3" stroke-dasharray="5 5"/>'
    s += '<path d="M 420 418 H 484" stroke="#4a4a4a" stroke-width="3" stroke-dasharray="6 7"/><path d="M 716 418 H 790" stroke="#4a4a4a" stroke-width="3" stroke-dasharray="6 7"/><path d="M 780 410 l 10 8 l -10 8" stroke="#4a4a4a" stroke-width="3" fill="none"/>'
    # placa + LED
    p, xg, x13, yp = placa(820, 330)
    l, pa, pc, yl = led(1040, 232, 1.0)
    s += p
    s += f'<path d="M {x13} {yp} C {x13} {yp-50} {pc} {yl+40} {pc} {yl}" stroke="{ROJO}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    s += f'<path d="M {xg} {yp} C {xg} {yp-50} {pa} {yl+40} {pa} {yl}" stroke="#0e0e0e" stroke-width="5" fill="none" stroke-linecap="round"/>'
    s += l
    s += '<text x="600" y="600" text-anchor="middle" font-size="19" font-weight="500" fill="#8a8a8a">gridie-blocks.vercel.app  ·  UNLPam  ·  UPA</text>'
    return s

open('miniatura.svg', 'w').write(svg(1200, 630, miniatura()))

# ---------- Palabra suelta (para el inicio y el encabezado) ----------
def palabra_svg(nombre, blocks):
    fs = 100; ls = -fs*0.015; pad = fs*0.2; h = fs*1.24; b = 8*fs/62
    wG, wI, wB = ancho('GrID', fs, ls), ancho('IE', fs, ls), ancho('Blocks', fs, ls)
    total = wG + 2*pad + fs*0.06 + wI + (fs*0.26 + wB if blocks else 0)
    W, H = round(total + 4), round(h + b + 4)
    y = 2 + fs*0.98
    cuerpo = palabra(W/2, y, fs, blocks=blocks)
    open(nombre, 'w').write(redondear(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{cuerpo}</svg>'))
palabra_svg('logo-gridie-blocks.svg', True)
palabra_svg('logo-gridie.svg', False)

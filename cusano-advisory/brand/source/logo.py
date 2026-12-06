"""Cusano Building Advisory logo, generated as code.
Text is converted to outlines from the brand fonts (Newsreader for CUSANO, IBM Plex Sans
for the descriptor), so the SVGs need no fonts installed. The brand device is the
architect's dimension line: a fine rule with 45-degree ticks at each end.
Run: python3 brand/source/logo.py   (needs fontTools + brotli)
"""
import os, io
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.varLib import instancer

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
FONTS = os.path.join(ROOT, 'site', 'assets', 'fonts')
OUT_BRAND = os.path.join(ROOT, 'brand', 'logo')
OUT_SITE = os.path.join(ROOT, 'site', 'assets', 'brand')
os.makedirs(OUT_BRAND, exist_ok=True); os.makedirs(OUT_SITE, exist_ok=True)

INK, PLASTER, BRASS, BRASS_LIGHT = '#1B2226', '#F6F2EB', '#A9772E', '#D2A65E'

def load(name, wght=None):
    t = TTFont(os.path.join(FONTS, name))
    if wght and 'fvar' in t:
        t = instancer.instantiateVariableFont(t, {'wght': wght})
    return t

SERIF = load('newsreader-display.woff2', 560)
SANS = load('plex-sans-600.woff2')

def text_path(font, text, size, x, y, tracking=0.0):
    """Return (svg path d, advance width) for text set at baseline y."""
    upm = font['head'].unitsPerEm; scale = size / upm
    gs = font.getGlyphSet(); cmap = font.getBestCmap(); hmtx = font['hmtx']
    d = []; cx = x
    for i, ch in enumerate(text):
        g = cmap[ord(ch)]
        pen = SVGPathPen(gs)
        gs[g].draw(TransformPen(pen, (scale, 0, 0, -scale, cx, y)))
        d.append(pen.getCommands())
        cx += hmtx[g][0] * scale + (tracking * size if i < len(text) - 1 else 0)
    return ' '.join(d), cx - x

def bbox_width(font, text, size, tracking):
    return text_path(font, text, size, 0, 0, tracking)[1]

def dim_line(x1, x2, y, color, sw=2.2, tick=7):
    """Architect's dimension line with 45-degree ticks and short extension marks."""
    return (f'<g stroke="{color}" stroke-width="{sw}" stroke-linecap="square" fill="none">'
            f'<path d="M{x1:.1f} {y}H{x2:.1f}"/>'
            f'<path d="M{x1 - tick:.1f} {y + tick}L{x1 + tick:.1f} {y - tick}M{x2 - tick:.1f} {y + tick}L{x2 + tick:.1f} {y - tick}"/>'
            f'<path d="M{x1:.1f} {y - tick * 1.6:.1f}V{y + tick * 1.6:.1f}M{x2:.1f} {y - tick * 1.6:.1f}V{y + tick * 1.6:.1f}" stroke-width="{sw * 0.6:.2f}"/></g>')

def svg(w, h, body, title, bg=None):
    rect = f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" width="{w:.0f}" height="{h:.0f}" role="img" aria-labelledby="t">'
            f'<title id="t">{title}</title>{rect}{body}</svg>\n')

NAME = 'Cusano Building Advisory'

def stacked(fg, accent, bg=None):
    """Primary lockup: CUSANO / dimension line / BUILDING ADVISORY."""
    S1, T1 = 120, 0.075
    S2, T2 = 25, 0.34
    w1 = bbox_width(SERIF, 'CUSANO', S1, T1)
    w2 = bbox_width(SANS, 'BUILDING ADVISORY', S2, T2)
    pad = 40; W = max(w1, w2) + pad * 2 + 20; H = 262
    x1 = (W - w1) / 2; base1 = 40 + S1 * 0.74
    p1, _ = text_path(SERIF, 'CUSANO', S1, x1, base1, T1)
    yl = base1 + 34
    x2 = (W - w2) / 2; base2 = yl + 52
    p2, _ = text_path(SANS, 'BUILDING ADVISORY', S2, x2, base2, T2)
    body = (f'<path d="{p1}" fill="{fg}"/>' + dim_line(x1 + 6, x1 + w1 - 6, yl, accent)
            + f'<path d="{p2}" fill="{fg}"/>')
    return svg(W, H, body, NAME, bg)

def mark(fg, accent, tile):
    """Square mark: serif C over a dimension line, on a tile."""
    W = H = 512
    pc, wc = text_path(SERIF, 'C', 330, 0, 0, 0)
    x = (W - wc) / 2 + 4; base = 318
    pc, _ = text_path(SERIF, 'C', 330, x, base, 0)
    body = (f'<rect width="{W}" height="{H}" rx="0" fill="{tile}"/>' + f'<path d="{pc}" fill="{fg}"/>'
            + dim_line(150, 362, 392, accent, sw=9, tick=20))
    return svg(W, H, body, NAME)

def horizontal(fg, accent, sub, bg=None):
    """Header lockup: CUSANO with the descriptor and dimension line beside it."""
    S1, T1 = 64, 0.06
    S2, T2 = 13.5, 0.30
    p1, w1 = text_path(SERIF, 'CUSANO', S1, 0, S1 * 0.74, T1)
    base1 = S1 * 0.74 + 6
    p1, w1 = text_path(SERIF, 'CUSANO', S1, 6, base1, T1)
    gap = 26; xr = 6 + w1 + gap
    w2 = bbox_width(SANS, 'BUILDING', S2, T2); w3 = bbox_width(SANS, 'ADVISORY', S2, T2); wr = max(w2, w3)
    pb, _ = text_path(SANS, 'BUILDING', S2, xr, base1 - 27, T2)
    pa, _ = text_path(SANS, 'ADVISORY', S2, xr, base1, T2)
    W = xr + wr + 8; H = base1 + 22
    body = (f'<path d="{p1}" fill="{fg}"/>'
            f'<path d="M{xr - gap / 2:.1f} 10V{base1 + 4:.1f}" stroke="{accent}" stroke-width="2"/>'
            f'<path d="{pb} {pa}" fill="{sub}"/>' + dim_line(10, 6 + w1 - 4, base1 + 13, accent, sw=1.8, tick=4.5))
    return svg(W, H, body, NAME, bg)

def wordmark(fg, accent):
    """Compact lockup for small screens: CUSANO over the dimension line."""
    S1, T1 = 64, 0.06
    base1 = S1 * 0.74 + 6
    p1, w1 = text_path(SERIF, 'CUSANO', S1, 6, base1, T1)
    W = w1 + 14; H = base1 + 22
    return svg(W, H, f'<path d="{p1}" fill="{fg}"/>' + dim_line(10, 6 + w1 - 4, base1 + 13, accent, sw=1.8, tick=4.5), NAME)

files = {
    'cusano-wordmark.svg': wordmark(INK, BRASS),
    'cusano-logo-primary.svg': stacked(INK, BRASS),
    'cusano-logo-primary-reverse.svg': stacked(PLASTER, BRASS_LIGHT, INK),
    'cusano-logo-primary-white.svg': stacked('#FFFFFF', BRASS_LIGHT),
    'cusano-logo-horizontal.svg': horizontal(INK, BRASS, INK),
    'cusano-logo-horizontal-white.svg': horizontal(PLASTER, BRASS_LIGHT, PLASTER),
    'cusano-mark.svg': mark(PLASTER, BRASS_LIGHT, INK),
    'cusano-mark-light.svg': mark(INK, BRASS, PLASTER),
}
for name, data in files.items():
    open(os.path.join(OUT_BRAND, name), 'w').write(data)
    if name in ('cusano-wordmark.svg', 'cusano-logo-horizontal.svg', 'cusano-logo-horizontal-white.svg', 'cusano-mark.svg'):
        open(os.path.join(OUT_SITE, name), 'w').write(data)
open(os.path.join(ROOT, 'site', 'favicon.svg'), 'w').write(files['cusano-mark.svg'])
print('wrote', len(files), 'logo files')

import sys, os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
OUT = sys.argv[1]
FD = "/usr/share/fonts/opentype/inter/"
INK, RED, WHITE, SOFT_L, SOFT_D = "#16191c", "#e8251a", "#ffffff", "#4a535b", "#c3cbd2"

def text_path(txt, font, size, x, y, tracking=0.0):
    f = TTFont(FD + font); gs = f.getGlyphSet(); cmap = f.getBestCmap(); upm = f["head"].unitsPerEm
    s = size / upm; pen = SVGPathPen(gs); cx = 0; hm = f["hmtx"]
    for ch in txt:
        g = cmap[ord(ch)]
        tp = TransformPen(pen, (s, 0, 0, -s, x + cx, y)); gs[g].draw(tp)
        cx += hm[g][0] * s + tracking * size
    return pen.getCommands(), cx

def symbol(bg, fg, x=0, y=0, size=64):
    k = size / 64
    return (f'<g transform="translate({x} {y}) scale({k})"><rect width="64" height="64" rx="12" fill="{bg}"/>'
            f'<rect x="15" y="16" width="30" height="6" rx="1" fill="{fg}"/><rect x="15" y="29" width="21" height="6" rx="1" fill="{fg}"/>'
            f'<rect x="15" y="42" width="30" height="6" rx="1" fill="{fg}"/><circle cx="46" cy="32" r="4.5" fill="{RED}"/></g>')

def svg(w, h, body, bg=None):
    b = f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{b}{body}</svg>\n'

def lockup(dark, pad=0):
    sbg, sfg, word, sub = (WHITE, INK, WHITE, SOFT_D) if dark else (INK, WHITE, INK, SOFT_L)
    S = 112; gap = 30
    p1, w1 = text_path("Evoke", "InterDisplay-ExtraBold.otf", 62, pad + S + gap, pad + 60, -0.02)
    p2, w2 = text_path("Strategic Solutions", "InterDisplay-Medium.otf", 26, pad + S + gap + 2, pad + 98, 0.02)
    W = int(pad * 2 + S + gap + max(w1, w2) + 4); H = pad * 2 + S
    body = symbol(sbg, sfg, pad, pad, S) + f'<path d="{p1}" fill="{word}"/><path d="{p2}" fill="{sub}"/>'
    return W, H, body

files = {}
files["evoke-symbol.svg"] = svg(64, 64, symbol(INK, WHITE))
files["evoke-symbol-reversed.svg"] = svg(64, 64, symbol(WHITE, INK))
W, H, b = lockup(False); files["evoke-logo.svg"] = svg(W, H, b)
W, H, b = lockup(True); files["evoke-logo-white.svg"] = svg(W, H, b)
W, H, b = lockup(True, 48); files["evoke-logo-on-dark.svg"] = svg(W, H, b, INK)
# LinkedIn / profile square: symbol centered on charcoal
files["evoke-profile-square.svg"] = svg(400, 400, f'<rect width="400" height="400" fill="{INK}"/>' + symbol(INK, WHITE, 40, 40, 320))
for n, c in files.items(): open(os.path.join(OUT, n), "w").write(c)

# social card 1200x630
W, H, b = lockup(True)
sc = 1.25
p3, _ = text_path("Independent research and advisory on AI governance", "InterDisplay-Medium.otf", 36, 96, 470)
p4, _ = text_path("evokess2026.github.io", "Inter-Medium.otf", 24, 96, 540)
card = (f'<rect width="1200" height="630" fill="{INK}"/><g transform="translate(96 150) scale({sc})">{b}</g>'
        f'<rect x="96" y="380" width="64" height="6" fill="{RED}"/><path d="{p3}" fill="{WHITE}"/><path d="{p4}" fill="#a9b2ba"/>')
open(os.path.join(OUT, "social-card.svg"), "w").write(svg(1200, 630, card))
print("ok", list(files))

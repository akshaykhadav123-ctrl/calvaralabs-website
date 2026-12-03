"""Isometric hero scene for calvaralabs.com: two floating islands (plant + dispatch),
a bridge that rises on scroll, a lime-sack character, grade sacks and a HAP crystal.
Everything is plain SVG; motion is driven by CSS and one --p (0..1) scroll variable."""
import math

S = 30.0                    # px per iso unit
C30, S30 = math.cos(math.radians(30)), math.sin(math.radians(30))
OX, OY = 330.0, 250.0       # screen origin of iso (0,0,0) inside the 760 x 600 viewBox

GAPS = ()                   # (x threshold, extra width) pairs: spreads stations apart

def P(x, y, z=0.0):
    for t, g in GAPS:
        if x > t: x += g
    return (OX + (x - y) * C30 * S, OY + (x + y) * S30 * S - z * S)

def pts(*xyz):
    return " ".join(f"{a:.1f},{b:.1f}" for a, b in (P(*q) for q in xyz))

PAL = {   # top, left (y-face), right (x-face)
    "sand": ("#FCE6C2", "#F2CB92", "#E2B06F"),
    "coral": ("#FFB8AC", "#F4887A", "#DC5F51"),
    "teal": ("#B4E8E1", "#76C9BE", "#4FA69B"),
    "lime": ("#FFFFFF", "#EEF2F5", "#D6DEE6"),
    "sky": ("#D7ECFF", "#A9D2F5", "#82B6E2"),
    "rose": ("#FFD3E0", "#F6A9C0", "#E2869F"),
}

def box(x0, y0, z0, x1, y1, z1, pal, cls=""):
    t, l, r = PAL[pal] if isinstance(pal, str) else pal
    c = f' class="{cls}"' if cls else ""
    return (f'<g{c}><polygon points="{pts((x0,y1,z0),(x1,y1,z0),(x1,y1,z1),(x0,y1,z1))}" fill="{l}"/>'
            f'<polygon points="{pts((x1,y0,z0),(x1,y1,z0),(x1,y1,z1),(x1,y0,z1))}" fill="{r}"/>'
            f'<polygon points="{pts((x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1))}" fill="{t}"/></g>')

def island(x0, y0, x1, y1, z0, z1, pal="sand", depth=3.2):
    """flat slab with a rocky underside that tapers to a point (floating island)"""
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    tip = (cx + .3, cy + .3, z0 - depth)
    o = [f'<polygon points="{pts((x0,y1,z0),(x1,y1,z0),tip)}" fill="#E7B67A"/>',
         f'<polygon points="{pts((x1,y0,z0),(x1,y1,z0),tip)}" fill="#C98F52"/>',
         # a darker band of strata
         f'<polygon points="{pts((x0,y1,z0),(x1,y1,z0),((x1+tip[0])/2,(y1+tip[1])/2,(z0+tip[2])/2),((x0+tip[0])/2,(y1+tip[1])/2,(z0+tip[2])/2))}" fill="#EFC48A" opacity=".55"/>']
    o.append(box(x0, y0, z0, x1, y1, z1, pal))
    # grass/lime rim on the top edge
    return "".join(o)

def arch_window(x, y0, y1, z0, z1, col="#B5271F"):
    """pointed jharokha arch window drawn on an x-face (plane x = const)"""
    ym = (y0 + y1) / 2; h = z1 - z0; sh = z0 + h * .62
    a = P(x, y0, z0); b = P(x, y1, z0); c = P(x, y1, sh); d = P(x, ym, z1); e = P(x, y0, sh)
    return (f'<path d="M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}L{c[0]:.1f} {c[1]:.1f}'
            f'Q{P(x, y1, z1 - h * .12)[0]:.1f} {P(x, y1, z1 - h * .12)[1]:.1f} {d[0]:.1f} {d[1]:.1f}'
            f'Q{P(x, y0, z1 - h * .12)[0]:.1f} {P(x, y0, z1 - h * .12)[1]:.1f} {e[0]:.1f} {e[1]:.1f}Z" fill="{col}"/>')

def arch_window_y(y, x0, x1, z0, z1, col="#B5271F"):
    xm = (x0 + x1) / 2; h = z1 - z0; sh = z0 + h * .62
    a = P(x0, y, z0); b = P(x1, y, z0); c = P(x1, y, sh); d = P(xm, y, z1); e = P(x0, y, sh)
    return (f'<path d="M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}L{c[0]:.1f} {c[1]:.1f}'
            f'Q{P(x1, y, z1 - h * .12)[0]:.1f} {P(x1, y, z1 - h * .12)[1]:.1f} {d[0]:.1f} {d[1]:.1f}'
            f'Q{P(x0, y, z1 - h * .12)[0]:.1f} {P(x0, y, z1 - h * .12)[1]:.1f} {e[0]:.1f} {e[1]:.1f}Z" fill="{col}"/>')

def tree(x, y, z, h=1.6, r=.55):
    base_l, base_r, top = P(x - r, y + r, z), P(x + r, y + r, z), P(x, y, z + h)
    mid = P(x + r * 1.0, y + r * 1.0, z)
    trunk = P(x, y, z)
    return (f'<g class="tree"><path d="M{trunk[0]:.1f} {trunk[1]+6:.1f}V{trunk[1]-4:.1f}" stroke="#9A6B3C" stroke-width="4"/>'
            f'<polygon points="{P(x-r*1.4,y,z+.3)[0]:.1f},{P(x-r*1.4,y,z+.3)[1]:.1f} {trunk[0]:.1f},{P(x,y,z+.3)[1]+8:.1f} {top[0]:.1f},{top[1]:.1f}" fill="#6CC3B8"/>'
            f'<polygon points="{trunk[0]:.1f},{P(x,y,z+.3)[1]+8:.1f} {P(x+r*1.4,y,z+.3)[0]+0:.1f},{P(x,y-r*1.4,z+.3)[1]:.1f} {top[0]:.1f},{top[1]:.1f}" fill="#45A094"/></g>')

def sack(x, y, z, label, band, cls="", w=.66, h=.78):
    """lime sack: white block with a coloured band; grade number on its front (y) face"""
    x0, y0, x1, y1 = x - w / 2, y - w / 2, x + w / 2, y + w / 2
    o = box(x0, y0, z, x1, y1, z + h, "lime")
    o += f'<polygon points="{pts((x0,y1,z+h*.28),(x1,y1,z+h*.28),(x1,y1,z+h*.74),(x0,y1,z+h*.74))}" fill="{band}"/>'
    o += f'<polygon points="{pts((x1,y0,z+h*.28),(x1,y1,z+h*.28),(x1,y1,z+h*.74),(x1,y0,z+h*.74))}" fill="{band}" opacity=".75"/>'
    lx, ly = P(x, y1, z + h * .51)
    o += f'<text x="{lx:.1f}" y="{ly + 4.5:.1f}" font-family="Jost,system-ui,sans-serif" font-weight="700" font-size="16" fill="#fff" text-anchor="middle">{label}</text>'
    return f'<g class="sack {cls}" data-g="{label}" tabindex="0" role="button" aria-label="Grade {label}">{o}</g>'

def crystal(cx, cy, r=24, h=40):
    """hexagonal prism with pyramid tips (hydroxyapatite crystal), screen space"""
    top = [(cx + r * math.cos(math.radians(a)), cy - h / 2 + r * .45 * math.sin(math.radians(a))) for a in range(0, 360, 60)]
    bot = [(x, y + h) for x, y in top]
    ap, bp = (cx, cy - h / 2 - r * 1.05), (cx, cy + h / 2 + r * .9)
    def poly(p, fill): return f'<polygon points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in p)}" fill="{fill}"/>'
    o = []
    for i, f in ((0, "#6FC7BB"), (1, "#8FD8CE"), (2, "#B7E9E2")):
        o.append(poly([top[i], top[i + 1], bot[i + 1], bot[i]], f))
        o.append(poly([bot[i], bot[i + 1], bp], ("#4FA69B", "#62B6AA", "#7CC8BD")[i]))
    for i, f in ((3, "#E9FBF8"), (4, "#D8F5F0"), (5, "#C3EEE7"), (0, "#A9E3DB"), (1, "#C9F1EB"), (2, "#F2FFFD")):
        o.append(poly([top[i], top[(i + 1) % 6], ap], f))
    return "".join(o)

def cloud(x, y, s=1.0, cls="cl"):
    return (f'<g class="{cls}"><g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="46" ry="16" fill="#fff"/>'
            f'<circle cx="-14" cy="-10" r="16" fill="#fff"/><circle cx="12" cy="-14" r="20" fill="#fff"/></g></g>')

def walker():
    """little lime-sack character, drawn around its feet at (0,0)"""
    return ('<g class="walker"><g class="walker-body">'
            '<ellipse cx="0" cy="2" rx="11" ry="4" fill="#13202E" opacity=".12"/>'
            '<path d="M-5 0V-7M5 0V-7" stroke="#13202E" stroke-width="2.6" stroke-linecap="round" class="legs"/>'
            '<path d="M-11 -8C-12 -22 -9 -34 0 -36C9 -34 12 -22 11 -8C6 -5 -6 -5 -11 -8Z" fill="#fff" stroke="#13202E" stroke-width="2"/>'
            '<path d="M-6 -36L0 -40L6 -36" fill="none" stroke="#D9342D" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>'
            '<circle cx="-3.5" cy="-23" r="1.7" fill="#13202E"/><circle cx="3.5" cy="-23" r="1.7" fill="#13202E"/>'
            '<path d="M-3 -18Q0 -15.5 3 -18" fill="none" stroke="#13202E" stroke-width="1.5" stroke-linecap="round"/>'
            '<path d="M-9 -14H9" stroke="#D9342D" stroke-width="3"/>'
            '</g></g>')

def scene():
    o = ['<svg class="iso" viewBox="185 40 580 490" role="img" aria-label="Illustration: our lime plant and dispatch yard as two floating islands joined by a bridge">']
    o.append('<circle class="sun" cx="610" cy="96" r="54" fill="#FFE38A"/><circle cx="610" cy="96" r="78" fill="#FFF7D6" opacity=".8" class="sun-halo"/>')
    o.append(cloud(150, 90, 1.0, "cl cl1") + cloud(540, 190, .8, "cl cl2") + cloud(690, 330, .65, "cl cl3"))
    # ---- island B (dispatch), far right
    o.append('<g class="isl isl-b">')
    o.append(island(6, -1, 10.4, 2.7, -1.2, 0))
    o.append(tree(9.8, -.5, 0, 1.6, .45))
    o.append(box(6.4, -.7, 0, 7.6, .3, .9, "rose"))                         # little store room
    o.append(arch_window(7.6, -.45, .05, .05, .75, "#C9567A"))
    o.append('</g>')
    # ---- bridge (rises on scroll)
    o.append('<g class="bridge">' + box(4, .6, -.35, 6, 1.6, 0, "coral") +
             f'<polygon points="{pts((4,1.6,-.35),(6,1.6,-.35),(6,1.6,-.9),(4,1.6,-.9))}" fill="#C94F42"/>' + '</g>')
    # ---- island A (plant)
    o.append('<g class="isl isl-a">')
    o.append(island(-.5, -.5, 4, 4, -1.4, 0))
    o.append(box(-.5, -.5, 0, 4, -.1, .12, "teal"))                       # back rim
    # kiln tower with jharokha windows and a chimney
    o.append('<g class="kiln" tabindex="0" role="button" aria-label="Kiln">')
    o.append(box(.2, .2, 0, 1.7, 1.7, 3.6, "coral"))
    for z in (.5, 1.7):
        o.append(arch_window(1.7, .55, 1.0, z, z + .8) + arch_window(1.7, 1.05, 1.5, z, z + .8))
        o.append(arch_window_y(1.7, .45, .95, z, z + .8, "#C94F42") + arch_window_y(1.7, 1.0, 1.5, z, z + .8, "#C94F42"))
    o.append(box(.05, .05, 3.6, 1.85, 1.85, 3.85, "lime"))                # parapet cap
    for k in range(4):                                                     # kangura merlons
        o.append(box(.05 + k * .48, 1.6, 3.85, .3 + k * .48, 1.85, 4.15, "lime"))
        o.append(box(1.6, .05 + k * .48, 3.85, 1.85, .3 + k * .48, 4.15, "lime"))
    o.append(box(.6, .6, 3.85, 1.1, 1.1, 5.2, "lime"))                    # chimney
    sx, sy = P(.85, .85, 5.25)
    o.append(f'<g class="smoke" transform="translate({sx:.1f} {sy:.1f})">' + "".join(
        f'<circle class="puff p{i}" cx="0" cy="0" r="{8 + i * 2}" fill="#fff"/>' for i in range(4)) + '</g>')
    o.append('</g>')
    # hydrator drum (teal) and staircase
    o.append(box(2.3, .3, 0, 3.6, 1.4, 1.5, "teal"))
    o.append(box(2.25, .25, 1.5, 3.65, 1.45, 1.7, "lime"))
    for i in range(4):
        o.append(box(2.3 + i * .32, 2.0, 0, 2.62 + i * .32, 2.9, .3 + i * .3, "sand"))
    o.append(tree(.6, 3.2, 0, 1.6, .5) + tree(1.5, 3.5, 0, 1.2, .4))
    o.append('</g>')
    # ---- walker path ends (screen coords) for the script
    ax, ay = P(3.6, 1.1, 0); bx, by = P(8.3, .75, 0)
    o.append(f'<g class="walker-pos" data-ax="{ax:.1f}" data-ay="{ay:.1f}" data-bx="{bx:.1f}" data-by="{by:.1f}" transform="translate({ax:.1f} {ay:.1f})" tabindex="0" role="button" aria-label="Say hello">{walker()}</g>')
    o.append('<g class="sacks">')
    for i, (lab, band) in enumerate((("92", "#D9342D"), ("90", "#D97A1E"), ("85", "#3E9A8E"), ("80", "#4C7FD0"))):
        o.append(sack(6.95 + i * 1.0, 2.1, 0, lab, band, f"g{lab}", w=.84, h=1.0))
    o.append('</g>')
    # ---- crystal floating over island B
    cx, cy = P(9.0, -.2, 3.8)
    o.append(f'<g class="crystal-wrap" tabindex="0" role="button" aria-label="Hydroxyapatite crystal" transform="translate({cx:.1f} {cy:.1f})"><g class="crystal"><g class="crystal-spin"><g class="crystal-tw">{crystal(0, 0)}</g></g></g></g>')
    o.append('</svg>')
    return "".join(o)

if __name__ == "__main__":
    import sys
    open(sys.argv[1], "w", encoding="utf-8").write(
        '<!doctype html><meta charset=utf-8><body style="margin:0;background:linear-gradient(#CFEAFF,#fff)">' + scene())


# ======================================================================================
# Supply-chain scene: mine -> trucks -> kilns -> conveyor -> hydrator -> bagging -> dispatch
# Loops on its own (SMIL animateMotion for vehicles and lumps, CSS for smoke/steam/arm).
# ======================================================================================
PAL.update({
    "stone": ("#F2EEE6", "#D9D1C3", "#BFB4A2"),
    "yellow": ("#FFDA7A", "#F2B84B", "#D99A2B"),
    "steel": ("#8E9AA6", "#66727E", "#4C5762"),
    "road": ("#E9CFA0", "#D8B67E", "#C79F62"),
})

def at(x, y, z=0.0):
    """screen point relative to iso origin (for drawing movable parts around 0,0)"""
    a, b = P(x, y, z); o = P(0, 0, 0); return (a - o[0], b - o[1])

def local(svg):
    o = P(0, 0, 0); return f'<g transform="translate({-o[0]:.1f} {-o[1]:.1f})">{svg}</g>'

def truck(load):
    """isometric dumper truck facing +x, feet at local (0,0)"""
    o = [box(-1.0, -.38, .22, .25, .38, .72, "yellow"), box(.3, -.38, .22, .85, .38, 1.02, "coral"),
         box(.5, -.3, .62, .86, .3, .95, ("#CFE8FF", "#A9D2F5", "#BFE0FF"))]
    for wx in (-.7, .55):
        cx, cy = at(wx, .38, .16)
        o.append(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="5.6" ry="6.4" fill="#2B3440" transform="rotate(-30 {cx:.1f} {cy:.1f})" opacity="0"/>')
    if load == "stone":
        o += [box(-.9, -.3, .72, -.45, .1, 1.0, "stone"), box(-.5, -.05, .72, -.05, .32, .95, "stone"), box(-.4, -.32, .72, .1, -.02, 1.08, "stone")]
    else:
        o += [box(-.95, -.32, .72, -.4, .3, 1.12, "lime"), box(-.35, -.32, .72, .2, .3, 1.12, "lime"),
              f'<polygon points="{pts((-.95,.3,.84),(-.4,.3,.84),(-.4,.3,1.0),(-.95,.3,1.0))}" fill="#D9342D"/>',
              f'<polygon points="{pts((-.35,.3,.84),(.2,.3,.84),(.2,.3,1.0),(-.35,.3,1.0))}" fill="#4C7FD0"/>']
    s = local("".join(o))
    # wheels drawn on top in screen space
    for wx in (-.7, .55):
        cx, cy = at(wx, .38, .16)
        s += f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="4.6" ry="5.4" fill="#2B3440"/><ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="1.8" ry="2.1" fill="#C9D1D9"/>'
    return s

def label(x, y, z, num, text, cls, below=0):
    """station name pill; with below>0 the pill hangs that many px under the anchor, stem pointing up"""
    sx, sy = P(x, y, z)
    import unicodedata
    w = 32 + sum(0 if unicodedata.category(ch) == 'Mn' else (8.4 if ord(ch) > 0x900 else 7.6) for ch in text.replace('&amp;', '&'))
    top = below if below else -26
    stem = f'M0 0V{below}' if below else 'M0 0V14'
    return (f'<g class="st-label {cls}" transform="translate({sx:.1f} {sy:.1f})"><g class="st-in"><path d="{stem}" stroke="#13202E" stroke-width="1.4" stroke-dasharray="2 3"/>'
            f'<rect x="{-w/2:.1f}" y="{top}" width="{w:.1f}" height="26" rx="13" fill="#fff" stroke="#13202E" stroke-width="1.5"/>'
            f'<circle cx="{-w/2+13:.1f}" cy="{top+13}" r="9" fill="#13202E"/><text x="{-w/2+13:.1f}" y="{top+17}" font-size="12" font-weight="700" fill="#fff" text-anchor="middle" font-family="Jost,system-ui,sans-serif">{num}</text>'
            f'<text x="{-w/2+28:.1f}" y="{top+17.5}" font-size="13.5" font-weight="600" fill="#13202E" font-family="Jost,Hind,system-ui,sans-serif">{text}</text></g></g>')

def ell(cx, cy, z, r):
    X, Y = P(cx, cy, z); return X, Y, r * S * 1.2247, r * S * .7071

def round_kiln(cx, cy, r, h, cls):
    X, Yb, rx, ry = ell(cx, cy, 0, r); _, Yt, _, _ = ell(cx, cy, h, r)
    o = [f'<path d="M{X-rx:.1f} {Yt:.1f}L{X-rx:.1f} {Yb:.1f}A{rx:.1f} {ry:.1f} 0 0 0 {X+rx:.1f} {Yb:.1f}L{X+rx:.1f} {Yt:.1f}Z" fill="url(#kgrad)"/>']
    z = .3
    while z < h - .3:                                                    # brick courses
        _, Y, _, _ = ell(cx, cy, z, r)
        o.append(f'<path d="M{X-rx:.1f} {Y:.1f}A{rx:.1f} {ry:.1f} 0 0 0 {X+rx:.1f} {Y:.1f}" fill="none" stroke="#9C7650" stroke-opacity=".22" stroke-width=".8"/>')
        z += .32
    for fx, fz in ((-.5, 1.0), (.35, 1.75), (-.15, 2.5), (.62, .9), (-.62, 2.0)):  # poke holes
        if fz < h - .4:
            _, Y, _, _ = ell(cx, cy, fz, r)
            o.append(f'<ellipse cx="{X + fx * rx:.1f}" cy="{Y + ry * (1 - fx * fx) ** .5:.1f}" rx="1.9" ry="1.5" fill="#6E4E34"/>')
    # gallery platform with railing
    R = r * 1.42; zp = h - .2
    Xp, Yp, RX, RY = ell(cx, cy, zp, R); th = .16 * S
    o.append(f'<path d="M{Xp-RX:.1f} {Yp:.1f}L{Xp-RX:.1f} {Yp+th:.1f}A{RX:.1f} {RY:.1f} 0 0 0 {Xp+RX:.1f} {Yp+th:.1f}L{Xp+RX:.1f} {Yp:.1f}Z" fill="#C98F52"/>')
    o.append(f'<ellipse cx="{Xp:.1f}" cy="{Yp:.1f}" rx="{RX:.1f}" ry="{RY:.1f}" fill="#EBC48E"/>')
    # kiln mouth above the platform
    _, Ym, _, _ = ell(cx, cy, h, r * .78)
    o.append(f'<path d="M{X-rx*.78:.1f} {Ym:.1f}L{X-rx*.78:.1f} {Yp:.1f}A{rx*.78:.1f} {ry*.78:.1f} 0 0 0 {X+rx*.78:.1f} {Yp:.1f}L{X+rx*.78:.1f} {Ym:.1f}Z" fill="#D6B48A"/>')
    o.append(f'<ellipse cx="{X:.1f}" cy="{Ym:.1f}" rx="{rx*.78:.1f}" ry="{ry*.78:.1f}" fill="#E8D2B0"/><ellipse cx="{X:.1f}" cy="{Ym:.1f}" rx="{rx*.45:.1f}" ry="{ry*.45:.1f}" fill="#7A5A3E"/>')
    # railing: posts on the front half, rail ring
    rail = .42 * S
    for k in range(9):
        t = math.pi * k / 8
        px, py = Xp - RX * math.cos(t), Yp + RY * math.sin(t)
        o.append(f'<path d="M{px:.1f} {py:.1f}V{py-rail:.1f}" stroke="#8D8475" stroke-width="1.3"/>')
    o.append(f'<ellipse cx="{Xp:.1f}" cy="{Yp-rail:.1f}" rx="{RX:.1f}" ry="{RY:.1f}" fill="none" stroke="#8D8475" stroke-width="1.5"/>')
    # chimney stub and smoke
    o.append(box(cx - .12, cy - r * .9, h - .2, cx + .14, cy - r * .9 + .26, h + .75, ("#E2DCD2", "#C9C1B4", "#AFA696")))
    sx, sy = P(cx + .01, cy - r * .9 + .13, h + .78)
    o.append(f'<g class="smoke {cls}" transform="translate({sx:.1f} {sy:.1f})">' + ''.join(f'<circle class="puff p{i}" r="{7 + i * 2}" fill="#fff"/>' for i in range(4)) + '</g>')
    return "".join(o)

def truss(B, T, w=.42):
    """inclined lattice truss (skip hoist) from B (bottom) to T (top), drawn in iso"""
    def lerp(a, b, t): return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))
    B2, T2 = (B[0], B[1] - w, B[2]), (T[0], T[1] - w, T[2])
    o = []
    # legs to the ground
    for t in (.35, .7):
        q = lerp(B, T, t); a_, b_ = P(*q); _, g = P(q[0], q[1], 0)
        o.append(f'<path d="M{a_:.1f} {b_:.1f}V{g:.1f}" stroke="#8D8475" stroke-width="3.2"/><path d="M{a_:.1f} {b_:.1f}V{g:.1f}" stroke="#F4EEE3" stroke-width="1.8"/>')
    lines = [(B, T), (B2, T2)]
    n = 10
    for i in range(n):
        lines.append((lerp(B, T, i / n), lerp(B2, T2, (i + 1) / n)))
        lines.append((lerp(B, T, i / n), lerp(B2, T2, i / n)))
    for a_, b_ in lines:
        p0, p1 = P(*a_), P(*b_)
        o.append(f'<path d="M{p0[0]:.1f} {p0[1]:.1f}L{p1[0]:.1f} {p1[1]:.1f}" stroke="#8D8475" stroke-width="3"/>')
    for a_, b_ in lines:
        p0, p1 = P(*a_), P(*b_)
        o.append(f'<path d="M{p0[0]:.1f} {p0[1]:.1f}L{p1[0]:.1f} {p1[1]:.1f}" stroke="#F6F1E7" stroke-width="1.6"/>')
    return "".join(o)

def chain_scene(lab):
    """lab: dict with keys mine, kilns, hydrator, bagging, lab (station names)"""
    global OX, OY, GAPS
    OX, OY = 150.0, 170.0
    GAPS = ((3.5, 1.1), (8.9, .8), (11.6, .7), (15.5, .7))
    o = ['<svg class="iso chain" viewBox="-92 62 834 545" role="img" aria-label="Illustration of our supply chain: limestone mine, kilns, hydrator, bagging and dispatch">']
    o.append('<circle cx="680" cy="128" r="58" fill="#FFF7D6" opacity=".8" class="sun-halo"/><circle class="sun" cx="680" cy="128" r="37" fill="#FFE38A"/>')
    o.append(cloud(30, 120, .8, "cl cl1") + cloud(430, 100, .65, "cl cl2") + cloud(720, 250, .55, "cl cl3"))
    o.append(island(-.6, -.6, 18.3, 4.2, -1.3, 0, depth=1.3))
    # road along the front
    o.append(f'<polygon points="{pts((2.4,2.95,0),(18.3,2.95,0),(18.3,3.75,0),(2.4,3.75,0))}" fill="#EBD3A6"/>')
    o.append(''.join(f'<polygon points="{pts((x,3.33,0),(x+.45,3.33,0),(x+.45,3.39,0),(x,3.39,0))}" fill="#fff" opacity=".8"/>' for x in [2.8 + i * 1.0 for i in range(15)]))
    o.append(tree(4.1, -.3, 0, 1.3, .4) + tree(8.4, -.4, 0, 1.2, .38) + tree(18.0, 2.2, 0, 1.4, .42))
    # 1 mine: terraced limestone quarry with an excavator
    o.append('<g class="mine" tabindex="0" role="button" aria-label="' + lab["mine"] + '">')
    for k, (x1, y1) in enumerate(((3.0, 2.7), (2.4, 2.1), (1.8, 1.5), (1.2, .9))):
        o.append(box(-.5, -.5, k * .5, x1, y1, k * .5 + .5, "stone"))
        o.append(f'<polygon points="{pts((-.5,y1,k*.5+.18),(x1,y1,k*.5+.18),(x1,y1,k*.5+.24),(-.5,y1,k*.5+.24))}" fill="#C9BFAE" opacity=".6"/>')
    ex, ey = P(2.55, 2.3, .5)
    o.append(box(2.25, 2.0, .5, 2.8, 2.55, .62, "steel") + box(2.3, 2.05, .62, 2.75, 2.5, .95, "yellow"))
    o.append(f'<g transform="translate({ex:.1f} {ey - 12:.1f})"><g class="exc-arm"><path d="M0 0L-16 -14L-26 2" fill="none" stroke="#D99A2B" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
             f'<path d="M-30 0L-22 0L-24 8L-31 7Z" fill="#4C5762"/></g></g>')
    o.append(box(2.7, 2.75, 0, 3.0, 3.0, .25, "stone") + box(2.95, 2.6, 0, 3.25, 2.85, .3, "stone"))
    o.append('</g>')
    # 2 kilns: round brick shaft kilns with a gallery and railing on top (like the Ransigaon kilns)
    o.append('<defs><linearGradient id="kgrad" x1="0" x2="1"><stop offset="0" stop-color="#F3E3C8"/><stop offset=".45" stop-color="#E4C9A2"/><stop offset="1" stop-color="#C39C70"/></linearGradient></defs>')
    o.append('<g class="kiln" tabindex="0" role="button" aria-label="' + lab["kilns"] + '">')
    o.append(box(4.5, .15, 0, 8.6, 2.05, .62, "stone"))                     # rubble-stone base wall
    KA = (5.6, 1.1, .68, 3.5, "k1"); KB = (7.6, 1.1, .6, 3.0, "k2")
    for (cx, cy, r, h, cls) in (KA, KB):
        o.append(round_kiln(cx, cy, r, h, cls))
    o.append('</g>')
    # skip-hoist truss feeding stone to the top of kiln 1, with stones riding up
    B, T = (3.9, 2.75, 0.0), (5.55, 1.95, KA[3] - .05)
    o.append(truss(B, T))
    b0, t0 = P(B[0], B[1] - .2, B[2] + .15), P(T[0], T[1] - .2, T[2] + .15)
    lift = f'M{b0[0]:.1f} {b0[1]:.1f}L{t0[0]:.1f} {t0[1]:.1f}'
    for i in range(3):
        o.append(f'<rect x="-4" y="-4" width="8" height="7" rx="1.5" fill="#EFEAE0" stroke="#A89C88" stroke-width=".8"><animateMotion path="{lift}" dur="3.6s" begin="{-i * 1.2:.1f}s" repeatCount="indefinite"/></rect>')
    # conveyor from kilns up into the hydrator
    a0, a1 = (8.4, 2.0, .25), (9.7, 2.0, 1.7)
    o.append(f'<polygon points="{pts((8.4,1.8,.25),(9.7,1.8,1.7),(9.7,2.2,1.7),(8.4,2.2,.25))}" fill="#5D6873"/>')
    o.append(f'<polygon points="{pts((8.4,2.2,.25),(9.7,2.2,1.7),(9.7,2.2,1.55),(8.4,2.2,.1))}" fill="#3F4852"/>')
    for t in (.25, .7):
        x, z = 8.4 + 1.3 * t, .25 + 1.45 * t
        lx, ly = P(x, 2.2, z); bx_, by_ = P(x, 2.2, 0)
        o.append(f'<path d="M{lx:.1f} {ly:.1f}V{by_:.1f}" stroke="#4C5762" stroke-width="2"/>')
    p0, p1 = P(*a0), P(8.4 + 1.3, 2.0, 1.75)
    belt = f'M{p0[0]:.1f} {p0[1] - 3:.1f}L{p1[0]:.1f} {p1[1] - 3:.1f}'
    for i in range(4):
        o.append(f'<rect class="lump" x="-3.5" y="-3.5" width="7" height="6" rx="1.5" fill="#fff" stroke="#BFC8D2" stroke-width=".8">'
                 f'<animateMotion path="{belt}" dur="2.8s" begin="{-i * .7:.2f}s" repeatCount="indefinite"/></rect>')
    # 3 hydrator with water tank and steam
    o.append('<g class="hydrator" tabindex="0" role="button" aria-label="' + lab["hydrator"] + '">')
    o.append(box(9.7, .3, 0, 11.4, 2.3, 2.0, "teal"))
    o.append(f'<polygon points="{pts((11.4,.7,.6),(11.4,1.3,.6),(11.4,1.3,1.4),(11.4,.7,1.4))}" fill="#3E8F85"/>')
    o.append(f'<polygon points="{pts((10.0,2.3,.5),(11.1,2.3,.5),(11.1,2.3,.9),(10.0,2.3,.9))}" fill="#E6FAF7" opacity=".85"/>')
    o.append(box(9.9, .5, 2.0, 10.8, 1.4, 2.75, "sky"))
    o.append(box(9.85, .45, 2.75, 10.85, 1.45, 2.85, "lime"))
    sx, sy = P(11.0, 1.8, 2.05)
    o.append(f'<g class="smoke steam" transform="translate({sx:.1f} {sy:.1f})">' + ''.join(f'<circle class="puff p{i}" r="{5 + i * 1.6}" fill="#fff"/>' for i in range(3)) + '</g>')
    o.append('</g>')
    # 5 our lab: hydroxyapatite made from our own lime (forward integration)
    L = 15.7
    # lime feed pipe along the back, from the hydrator to the lab, with flowing dots
    q0, q1, q2, q3 = P(11.4, .2, 1.4), P(11.9, -.25, 1.4), P(L - .1, -.25, 1.4), P(L, -.25, 1.1)
    pipe = f'M{q0[0]:.1f} {q0[1]:.1f}L{q1[0]:.1f} {q1[1]:.1f}L{q2[0]:.1f} {q2[1]:.1f}L{q3[0]:.1f} {q3[1]:.1f}'
    for xx in (12.6, 13.8, 15.0):
        u, v = P(xx, -.25, 1.4); _, w = P(xx, -.25, 0)
        o.append(f'<path d="M{u:.1f} {v:.1f}V{w:.1f}" stroke="#7D8995" stroke-width="2"/>')
    o.append(f'<path d="{pipe}" fill="none" stroke="#9AA6B2" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/>')
    for i in range(5):
        o.append(f'<circle r="2" fill="#fff"><animateMotion path="{pipe}" dur="3.2s" begin="{-i * .64:.2f}s" repeatCount="indefinite"/></circle>')
    o.append('<g class="lab" tabindex="0" role="button" aria-label="' + lab["lab"] + '">')
    o.append(box(L, -.6, 0, L + 1.9, 1.5, 1.6, ("#FFFFFF", "#E9EFF5", "#D3DDE7")))
    for k in range(4):
        o.append(f'<polygon points="{pts((L+1.9,-.35+k*.47,.55),(L+1.9,-.05+k*.47,.55),(L+1.9,-.05+k*.47,1.15),(L+1.9,-.35+k*.47,1.15))}" fill="#9CCBF2"/>')
    for k in range(3):
        o.append(f'<polygon points="{pts((L+.2+k*.57,1.5,.55),(L+.55+k*.57,1.5,.55),(L+.55+k*.57,1.5,1.15),(L+.2+k*.57,1.5,1.15))}" fill="#B9DAF5"/>')
    o.append(box(L - .05, -.65, 1.6, L + 1.95, 1.55, 1.74, ("#3E9A8E", "#2F7F75", "#25685F")))
    fx, fy = P(L + .95, .45, 1.74)
    o.append(f'<g transform="translate({fx:.1f} {fy:.1f})"><path d="M-3.5 -18V-10L-11 3H11L3.5 -10V-18Z" fill="#fff" stroke="#13202E" stroke-width="1.7" stroke-linejoin="round"/><path d="M-7.8 -2H7.8L11 3H-11Z" fill="#7FD0C5"/></g>')
    o.append('</g>')
    cx, cy = P(L + .95, .45, 3.9)
    o.append(f'<g class="crystal-wrap" tabindex="0" role="button" aria-label="Hydroxyapatite" transform="translate({cx:.1f} {cy:.1f})"><g class="crystal"><g class="crystal-tw">{crystal(0, 0, 18, 30)}</g></g></g>')
    # 4 bagging: sacks in the four grade colours, and a signboard with the grades
    o.append('<g class="bagging">')
    GR = (("92", "#D9342D"), ("90", "#C46A12"), ("85", "#2F8A7E"), ("80", "#3F6FC2"))
    for i, (g, band) in enumerate(GR):
        x, y, z, w, h = 12.2 + i * .95, 1.75, 0, .66, .82
        x0, y0, x1, y1 = x - w / 2, y - w / 2, x + w / 2, y + w / 2
        o.append(box(x0, y0, z, x1, y1, z + h, "lime"))
        o.append(f'<polygon points="{pts((x0,y1,h*.3),(x1,y1,h*.3),(x1,y1,h*.7),(x0,y1,h*.7))}" fill="{band}"/>')
        o.append(f'<polygon points="{pts((x1,y0,h*.3),(x1,y1,h*.3),(x1,y1,h*.7),(x1,y0,h*.7))}" fill="{band}" opacity=".75"/>')
    o.append('</g>')
    # vehicles on the road (loop like a film)
    def road_path(xa, xb):
        a, b = P(xa, 3.35, 0), P(xb, 3.35, 0); return f'M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}'
    o.append(f'<g class="truck t1" opacity="0">{truck("stone")}<animateMotion path="{road_path(2.6, 7.4)}" dur="6s" repeatCount="indefinite" keyPoints="0;1;1" keyTimes="0;.8;1" calcMode="linear"/>'
             f'<animate attributeName="opacity" values="0;1;1;0;0" keyTimes="0;.08;.74;.82;1" dur="6s" repeatCount="indefinite"/></g>')
    o.append(f'<g class="truck t2" opacity="0">{truck("bags")}<animateMotion path="{road_path(11.4, 18.8)}" dur="6s" begin="2.6s" repeatCount="indefinite" keyPoints="0;0;1" keyTimes="0;.2;1" calcMode="linear"/>'
             f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.12;.88;1" dur="6s" begin="2.6s" repeatCount="indefinite"/></g>')
    # station labels
    o.append(label(1.0, .6, 2.6, 1, lab["mine"], "l1") + label(6.6, 1.1, 4.7, 2, lab["kilns"], "l2") +
             label(10.3, 1.0, 3.6, 3, lab["hydrator"], "l3") + label(13.6, 2.05, .45, 4, lab["bagging"], "l4", below=74) + label(16.65, .45, 5.4, 5, lab["lab"], "l5"))
    o.append('</svg>')
    return "".join(o)

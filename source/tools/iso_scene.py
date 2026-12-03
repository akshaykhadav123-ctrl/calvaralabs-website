"""Isometric hero scene for calvaralabs.com: two floating islands (plant + dispatch),
a bridge that rises on scroll, a lime-sack character, grade sacks and a HAP crystal.
Everything is plain SVG; motion is driven by CSS and one --p (0..1) scroll variable."""
import math

S = 30.0                    # px per iso unit
C30, S30 = math.cos(math.radians(30)), math.sin(math.radians(30))
OX, OY = 330.0, 250.0       # screen origin of iso (0,0,0) inside the 760 x 600 viewBox

def P(x, y, z=0.0):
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

"""Isometric hero scene for calvaralabs.com: two floating islands (plant + dispatch),
a bridge that rises on scroll, a lime-sack character, grade sacks and a HAP crystal.
Everything is plain SVG; motion is driven by CSS and one --p (0..1) scroll variable."""
import math

S = 30.0                    # px per iso unit
C30, S30 = math.cos(math.radians(30)), math.sin(math.radians(30))
OX, OY = 330.0, 250.0       # screen origin of iso (0,0,0) inside the 760 x 600 viewBox

GAPS = ()                   # (x threshold, extra width) pairs: spreads stations apart

def P(x, y, z=0.0):
    x = x + sum(g for t, g in GAPS if x > t)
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
    ap, bp = (cx, cy - h / 2 - r * 1.05), (cx, cy + h / 2 + r * 1.3)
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

def vehicle(kind, cls, A, B, off, hop="", sc=1.0):
    """dumper truck with a tiltable bed and loads that appear one by one; JS moves it between A and B"""
    ld = {
        "stone": [(-.92, -.3, -.52, .05, 1.0, "stone"), (-.6, -.02, -.2, .32, .97, "stone"), (-.42, -.34, -.02, -.02, 1.06, "stone"), (-.2, .0, .16, .32, .96, "stone")],
        "lime": [(-.92, -.3, -.55, .05, .98, "lime"), (-.6, -.02, -.22, .32, .96, "lime"), (-.45, -.34, -.05, -.02, 1.02, "lime"), (-.22, .0, .14, .32, .95, "lime")],
        "bags": [(-.93, -.29, -.39, .29, 1.32, "lime"), (-.33, -.29, .21, .29, 1.32, "lime")],
    }[kind]
    bed = box(-1.0, -.38, .22, .25, .38, .72, "yellow")
    bed += f'<polygon points="{pts((-.92,-.3,.72),(.17,-.3,.72),(.17,.3,.72),(-.92,.3,.72))}" fill="#C98A1E"/>'
    items = []
    for i, (x0, y0, x1, y1, z1, pal) in enumerate(ld):
        z0 = .72
        it = jumbo(x0, y0, z0, x1, y1, z1, ("#3F6FC2", "#D9342D")[i]) if kind == "bags" else box(x0, y0, z0, x1, y1, z1, pal)
        items.append(f'<g class="ld" style="opacity:0">{local(it)}</g>')
    px, py = at(-1.0, .38, .72)
    o = [f'<g class="veh {cls}" data-kind="{kind}" data-ax="{A[0]:.1f}" data-ay="{A[1]:.1f}" data-bx="{B[0]:.1f}" data-by="{B[1]:.1f}" data-off="{off}" data-px="{px:.1f}" data-py="{py:.1f}" data-hop="{hop}" transform="translate({A[0]:.1f} {A[1]:.1f})">', f'<g transform="scale({sc})">']
    sx, sy = at(.0, .3, .05)
    o.append(f'<ellipse cx="{sx:.1f}" cy="{sy+3:.1f}" rx="30" ry="9" fill="#13202E" opacity=".1"/>')
    o.append(local(box(-1.05, -.4, .1, .9, .4, .2, "steel")))
    o.append(f'<g class="tbed">{local(bed)}{"".join(items)}</g>')
    o.append(local(box(.3, -.38, .22, .85, .38, 1.02, "coral") +
                   box(.52, -.3, .62, .87, .3, .95, ("#CFE8FF", "#A9D2F5", "#BFE0FF")) +
                   f'<polygon points="{pts((.86,-.25,.3),(.86,-.05,.3),(.86,-.05,.42),(.86,-.25,.42))}" fill="#FFF3B0"/>'))
    for wx in (-.72, .55):
        cx, cy = at(wx, .4, .16)
        o.append(f'<g transform="translate({cx:.1f} {cy:.1f})"><g class="wheel"><ellipse rx="4.8" ry="5.6" fill="#2B3440"/><ellipse rx="2" ry="2.3" fill="#C9D1D9"/><path d="M0 -4.6V4.6" stroke="#C9D1D9" stroke-width="1"/></g></g>')
    ex, ey = at(-1.05, -.3, .3)
    o.append(f'<g class="exh" transform="translate({ex:.1f} {ey:.1f})" style="opacity:0">' + ''.join(f'<circle class="ep e{i}" r="{2.6 + i}" fill="#D7DDE3"/>' for i in range(3)) + '</g>')
    o.append('</g></g>')
    return "".join(o)

def jumbo(x0, y0, z0, x1, y1, z1, strap="#3F6FC2"):
    """jumbo (FIBC) bag: white block, slightly rounded top, four lifting loops and a coloured band"""
    o = box(x0, y0, z0, x1, y1, z1, "lime")
    h = z1 - z0
    o += f'<polygon points="{pts((x0,y1,z0+h*.55),(x1,y1,z0+h*.55),(x1,y1,z0+h*.68),(x0,y1,z0+h*.68))}" fill="{strap}"/>'
    o += f'<polygon points="{pts((x1,y0,z0+h*.55),(x1,y1,z0+h*.55),(x1,y1,z0+h*.68),(x1,y0,z0+h*.68))}" fill="{strap}" opacity=".8"/>'
    for (lx, ly) in ((x0 + .08, y1 - .08), (x1 - .08, y1 - .08), (x1 - .08, y0 + .08)):
        a = P(lx, ly, z1); b = P(lx, ly, z1 + .14)
        o += f'<path d="M{a[0]-3:.1f} {a[1]:.1f}Q{b[0]:.1f} {b[1]-4:.1f} {a[0]+3:.1f} {a[1]:.1f}" fill="none" stroke="{strap}" stroke-width="2"/>'
    return o

def hopper(x0, y0, x1, y1, h, cls):
    """steel intake hopper with a dust cloud that puffs when a truck tips into it"""
    o = box(x0, y0, 0, x1, y1, h, ("#DCE2E8", "#B8C2CC", "#9AA6B2"))
    o += f'<polygon points="{pts((x0+.07,y0+.07,h),(x1-.07,y0+.07,h),(x1-.07,y1-.07,h),(x0+.07,y1-.07,h))}" fill="#7D8995"/>'
    cx, cy = P((x0 + x1) / 2, (y0 + y1) / 2, h)
    o += f'<g class="dust {cls}" transform="translate({cx:.1f} {cy:.1f})">' + ''.join(f'<circle class="dp d{i}" cx="{(i-1.5)*6:.0f}" r="{5 + i % 2 * 2}" fill="#F4EFE6"/>' for i in range(4)) + '</g>'
    return o

def aak(x, y, s=1.0):
    """aak (calotropis) bush, as at the foot of the kiln wall"""
    bx, by = P(x, y, 0)
    leaves = "".join(f'<ellipse cx="{dx*s:.1f}" cy="{dy*s:.1f}" rx="{3.2*s:.1f}" ry="{5.4*s:.1f}" transform="rotate({a} {dx*s:.1f} {dy*s:.1f})" fill="{c}"/>'
                     for dx, dy, a, c in ((-5, -6, -35, "#93AE98"), (5, -7, 35, "#7F9C87"), (-3, -13, -15, "#A9C2AC"), (4, -15, 20, "#93AE98"), (0, -20, 0, "#B5CCB7"), (-7, -2, -60, "#7F9C87"), (7, -2, 60, "#93AE98")))
    return f'<g class="aak" transform="translate({bx:.1f} {by:.1f})"><path d="M0 0V-18" stroke="#6E8A74" stroke-width="1.4"/>{leaves}<circle cx="2" cy="-21" r="1.6" fill="#E9D7F2"/></g>'

def bird(x, y, s, cls):
    return f'<g class="bird {cls}" transform="translate({x} {y}) scale({s})"><path class="wing" d="M-8 0Q-4 -5 0 0Q4 -5 8 0" fill="none" stroke="#34495E" stroke-width="1.8" stroke-linecap="round"/></g>'

RAIL = {"l1": (-24, 0), "l2": (-40, -32), "l3": (-70, 2), "l4": (-52, 26), "l5": (-70, -34)}   # per caption (A, dx): centre x = anchor + dx, y = A + tan30 * x

def label(x, y, z, num, text, cls, up=0, tilt=0, dx=0, dy=None):
    """comic caption on a common diagonal 'rail' parallel to the island, above-left of its station,
    joined to the station by a dotted pointer"""
    sx, sy = P(x, y, z)
    import unicodedata
    w = 24 + sum(0 if unicodedata.category(ch) == 'Mn' else (8.4 if ord(ch) > 0x900 else 7.8) for ch in text.replace('&amp;', '&'))
    A_, dx_ = RAIL[cls]
    cx = sx + dx_
    cy = A_ + math.tan(math.radians(30)) * cx
    ox, oy = cx - sx, cy - sy
    st_ = {"l1": "mine", "l2": "kilns", "l3": "hydrator", "l4": "bagging", "l5": "lab"}.get(cls, "")
    return (f'<g class="st-label {cls}" data-st="{st_}" transform="translate({sx:.1f} {sy:.1f})">'
            f'<path d="M0 0L{ox:.1f} {oy + 14:.1f}" stroke="#13202E" stroke-width="1.6" stroke-dasharray="2 3"/><circle class="ring" r="5" fill="none" stroke="#D9342D" stroke-width="2"/><circle r="2.8" fill="#D9342D" stroke="#13202E" stroke-width="1"/>'
            f'<g transform="translate({ox:.1f} {oy:.1f})"><g class="st-in"><g transform="rotate({tilt})"><rect x="{-w/2+3:.1f}" y="-11" width="{w:.1f}" height="28" rx="4" fill="#13202E"/>'
            f'<rect class="cap-box" x="{-w/2:.1f}" y="-14" width="{w:.1f}" height="28" rx="4" fill="#FFF0A8" stroke="#13202E" stroke-width="2"/>'
            f'<text x="0" y="5" font-size="14.5" font-weight="700" fill="#13202E" text-anchor="middle" font-family="Jost,Hind,system-ui,sans-serif">{text}</text></g></g></g></g>')

def burst(x, y, text, cls, r=26):
    """comic sound-effect starburst (hidden until the script pops it)"""
    pts_ = []
    for k in range(20):
        a = math.pi * k / 10; rr = r if k % 2 == 0 else r * .66
        pts_.append(f"{math.cos(a) * rr * 1.25:.1f},{math.sin(a) * rr * .85:.1f}")
    return (f'<g class="fx {cls}" transform="translate({x:.1f} {y:.1f})"><g class="fx-in"><polygon points="{" ".join(pts_)}" fill="#FFE38A" stroke="#13202E" stroke-width="1.8" stroke-linejoin="round"/>'
            f'<text y="5" font-size="13" font-weight="800" font-style="italic" fill="#D9342D" text-anchor="middle" font-family="Jost,Hind,system-ui,sans-serif" stroke="#13202E" stroke-width=".4">{text}</text></g></g>')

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
    o.append(f'<ellipse cx="{X:.1f}" cy="{Ym:.1f}" rx="{rx*.78:.1f}" ry="{ry*.78:.1f}" fill="#E8D2B0"/><ellipse cx="{X:.1f}" cy="{Ym:.1f}" rx="{rx*.45:.1f}" ry="{ry*.45:.1f}" fill="#7A5A3E"/><ellipse class="glow" cx="{X:.1f}" cy="{Ym:.1f}" rx="{rx*.34:.1f}" ry="{ry*.34:.1f}" fill="#FF8A3D"/>')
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

def conveyor(A, B, w=.46):
    """inclined belt conveyor from A (tail, at the kiln) to B (head, over the hydrator roof), lumps riding up.
    Interpolates on screen, because GAPS stretches the ground between the two stations."""
    def mix(p, q, t): return (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)
    def poly(ps, fill, extra=""): return f'<polygon points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in ps)}" fill="{fill}"{extra}/>'
    f0, f1 = P(*A), P(*B)                                                  # front edge
    b0, b1 = P(A[0], A[1] - w, A[2]), P(B[0], B[1] - w, B[2])               # back edge
    g0, g1 = P(A[0], A[1], 0), P(B[0], B[1], 0)
    h = 7.5
    o = ['<g class="conveyor" style="pointer-events:none">']
    for t in (.24, .52):                                                   # trestle legs with a brace
        q, g = mix(f0, f1, t), mix(g0, g1, t)
        for dx, top in ((-7, 0), (7, 0)):
            o.append(f'<path d="M{q[0]:.1f} {q[1] + h:.1f}L{q[0] + dx:.1f} {g[1]:.1f}" stroke="#66727E" stroke-width="2.6" stroke-linecap="round"/>')
        m = (q[1] + h + g[1]) / 2 + 4
        o.append(f'<path d="M{q[0] - 4:.1f} {m:.1f}H{q[0] + 4:.1f}" stroke="#66727E" stroke-width="2"/>')
    o.append(poly([f0, f1, (f1[0], f1[1] + h), (f0[0], f0[1] + h)], "#E8931A", ' stroke="#13202E" stroke-width="1.2" stroke-linejoin="round"'))
    o.append(poly([f0, f1, b1, b0], "#3A4654", ' stroke="#13202E" stroke-width="1.2" stroke-linejoin="round"'))
    for i in range(1, 12):                                                 # rollers on the side frame
        q = mix(f0, f1, i / 12); o.append(f'<circle cx="{q[0]:.1f}" cy="{q[1] + h / 2:.1f}" r="1.5" fill="#FFF3D6"/>')
    c0, c1 = mix(f0, b0, .5), mix(f1, b1, .5)
    path = f'M{c0[0]:.1f} {c0[1]:.1f}L{c1[0]:.1f} {c1[1]:.1f}l3 13'
    n, dur = 6, 5.4
    for i in range(n):
        o.append(f'<path d="M-5 2L-3.5 -4L2 -5.5L5.5 -1L4 3Z" fill="#FFFFFF" stroke="#8D8475" stroke-width="1" stroke-linejoin="round">'
                 f'<animateMotion path="{path}" dur="{dur}s" begin="{-i * dur / n:.2f}s" repeatCount="indefinite"/></path>')
    return "".join(o) + '</g>'

def chain_scene(lab):
    """lab: dict with keys mine, kilns, hydrator, bagging, lab (station names)"""
    global OX, OY, GAPS
    OX, OY = 150.0, 170.0
    GAPS = ((3.5, 1.4), (9.2, 1.3), (15.5, 1.6))
    o = ['<svg class="iso chain" viewBox="12 22 772 626" role="img" aria-label="Illustration of our supply chain: limestone mine, kilns, hydrator, bagging and dispatch">']
    o.append('<circle cx="726" cy="96" r="52" fill="#FFF7D6" opacity=".8" class="sun-halo"/><circle class="sun" cx="726" cy="96" r="33" fill="#FFE38A"/>')
    o.append(bird(160, 160, 1, "bd1") + bird(190, 150, .8, "bd2"))
    o.append(cloud(640, 160, .7, "cl cl1") + cloud(480, 110, .65, "cl cl2") + cloud(745, 250, .5, "cl cl3"))
    o.append(island(-.6, -.6, 18.3, 4.2, -1.3, 0, depth=1.3))
    # road along the front
    o.append(f'<polygon points="{pts((2.4,2.95,0),(18.3,2.95,0),(18.3,3.75,0),(2.4,3.75,0))}" fill="#EBD3A6"/>')
    o.append(''.join(f'<polygon points="{pts((x,3.33,0),(x+.45,3.33,0),(x+.45,3.39,0),(x,3.39,0))}" fill="#fff" opacity=".8"/>' for x in [2.8 + i * 1.0 for i in range(15)]))
    o.append(tree(4.1, -.3, 0, 1.3, .4) + tree(8.4, -.4, 0, 1.2, .38))
    # 1 mine: terraced limestone quarry with an excavator
    _c = P(1.3, 1.1, 1.0); o.append(f'<g class="mine stn" data-st="mine" data-cx="{_c[0]:.1f}" data-cy="{_c[1]:.1f}" tabindex="0" role="button" aria-label="{lab["mine"]}">')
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
    o.append('<defs><pattern id="haz" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="9" height="9" fill="#13202E"/><rect width="4.5" height="9" fill="#FFD21F"/></pattern><linearGradient id="kgrad" x1="0" x2="1"><stop offset="0" stop-color="#F3E3C8"/><stop offset=".45" stop-color="#E4C9A2"/><stop offset="1" stop-color="#C39C70"/></linearGradient></defs>')
    _c = P(6.6, 1.1, 1.9); o.append(f'<g class="kiln stn" data-st="kilns" data-cx="{_c[0]:.1f}" data-cy="{_c[1]:.1f}" tabindex="0" role="button" aria-label="{lab["kilns"]}">')
    o.append(box(4.5, .15, 0, 8.6, 2.05, .62, "stone"))                     # rubble-stone base wall
    KA = (5.6, 1.1, .68, 3.5, "k1"); KB = (7.6, 1.1, .6, 3.0, "k2")
    for (cx, cy, r, h, cls) in (KA, KB):
        o.append(round_kiln(cx, cy, r, h, cls))
    o.append('</g>')
    fx_, fy_ = P(KA[0] + .62, KA[1] + .62, KA[3] - .2)
    o.append(f'<g transform="translate({fx_:.1f} {fy_:.1f})"><path d="M0 0V-30" stroke="#6B4B33" stroke-width="1.6"/><path class="flagw" d="M0 -30L15 -25.5L0 -21Z" fill="#F28C28"/></g>')
    # skip-hoist truss feeding stone to the top of kiln 1, with stones riding up
    B, T = (4.2, 2.6, 0.45), (5.55, 1.95, KA[3] - .05)
    o.append(truss(B, T))
    b0, t0 = P(B[0], B[1] - .2, B[2] + .15), P(T[0], T[1] - .2, T[2] + .15)
    lift = f'M{b0[0]:.1f} {b0[1]:.1f}L{t0[0]:.1f} {t0[1]:.1f}'
    for i in range(3):
        o.append(f'<rect x="-4" y="-4" width="8" height="7" rx="1.5" fill="#EFEAE0" stroke="#A89C88" stroke-width=".8"><animateMotion path="{lift}" dur="3.6s" begin="{-i * 1.2:.1f}s" repeatCount="indefinite"/></rect>')
    # aak bushes along the stone wall, as in the photo
    for xx, sc in ((4.75, 1.0), (5.3, .8), (6.55, .95), (8.35, .85)):
        o.append(aak(xx, 2.15, sc))
    # hoppers where the trucks tip their loads
    o.append(hopper(3.95, 2.4, 4.45, 2.92, .5, "dh"))
    # 3 hydrator with water tank and steam
    _c = P(10.5, 1.3, 1.1); o.append(f'<g class="hydrator stn" data-st="hydrator" data-cx="{_c[0]:.1f}" data-cy="{_c[1]:.1f}" tabindex="0" role="button" aria-label="{lab["hydrator"]}">')
    o.append(box(9.7, .3, 0, 11.4, 2.3, 2.0, "teal"))
    o.append(f'<polygon points="{pts((11.4,.7,.6),(11.4,1.3,.6),(11.4,1.3,1.4),(11.4,.7,1.4))}" fill="#3E8F85"/>')
    dm = [(10.95, 2.3, 1.55), (11.15, 2.3, 1.3), (10.95, 2.3, 1.05), (10.75, 2.3, 1.3)]
    o.append(f'<polygon points="{pts(*dm)}" fill="#D9342D"/>')
    o.append(f'<polygon points="{pts((10.95,2.3,1.42),(11.05,2.3,1.3),(10.95,2.3,1.18),(10.85,2.3,1.3))}" fill="#fff"/>')
    o.append(f'<polygon points="{pts((9.95,2.3,.45),(10.55,2.3,.45),(10.55,2.3,.85),(9.95,2.3,.85))}" fill="#E6FAF7" opacity=".85"/>')
    o.append(box(9.9, .5, 2.0, 10.8, 1.4, 2.75, "sky"))
    o.append(box(9.85, .45, 2.75, 10.85, 1.45, 2.85, "lime"))
    sx, sy = P(11.0, 1.8, 2.05)
    o.append(f'<g class="smoke steam" transform="translate({sx:.1f} {sy:.1f})">' + ''.join(f'<circle class="puff p{i}" r="{5 + i * 1.6}" fill="#fff"/>' for i in range(3)) + '</g>')
    o.append('</g>')
    # quicklime: a short chute out of the foot of kiln 2 drops onto the belt, which climbs to a feed hopper on the hydrator roof
    o.append(box(9.98, 1.56, 2.0, 10.62, 2.16, 2.34, "steel"))
    hp = [P(9.98 + .32, y_, 2.36) for y_ in (1.86,)][0]
    o.append(f'<ellipse cx="{hp[0]:.1f}" cy="{hp[1]:.1f}" rx="11" ry="5.6" fill="#2B3440"/>')
    kx, ky = P(KB[0] + .42, KB[1] + .42, 1.42)                              # discharge door on the front of kiln 2
    o.append(f'<path d="M{kx - 8:.1f} {ky + 4:.1f}V{ky - 6:.1f}A8 8 0 0 1 {kx + 8:.1f} {ky - 6:.1f}V{ky + 4:.1f}Z" fill="#6B4B33" stroke="#13202E" stroke-width="1.2"/><path d="M{kx - 4.5:.1f} {ky + 3:.1f}V{ky - 4:.1f}A4.5 4.5 0 0 1 {kx + 4.5:.1f} {ky - 4:.1f}V{ky + 3:.1f}Z" fill="#FF8A3D"/>')
    o.append(f'<path d="M{kx - 8:.1f} {ky + 2:.1f}H{kx + 8:.1f}L{kx + 5:.1f} {ky + 25:.1f}H{kx - 7:.1f}Z" fill="#8E9AA6" stroke="#13202E" stroke-width="1.2" stroke-linejoin="round"/>')
    o.append(conveyor((8.15, 2.5, .5), (10.2, 2.05, 2.78)))
    # 5 our lab: hydroxyapatite reactor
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
    _c = P(16.65, .45, 1.6); o.append(f'<g class="lab stn" data-st="lab" data-cx="{_c[0]:.1f}" data-cy="{_c[1]:.1f}" tabindex="0" role="button" aria-label="{lab["lab"]}">')
    o.append(box(L, -.6, 0, L + 1.9, 1.5, 1.6, ("#FFFFFF", "#E9EFF5", "#D3DDE7")))
    for k in range(4):
        o.append(f'<polygon class="{"blink" if k == 2 else ""}" points="{pts((L+1.9,-.35+k*.47,.55),(L+1.9,-.05+k*.47,.55),(L+1.9,-.05+k*.47,1.15),(L+1.9,-.35+k*.47,1.15))}" fill="#9CCBF2"/>')
    for k in range(3):
        o.append(f'<polygon points="{pts((L+.2+k*.57,1.5,.55),(L+.55+k*.57,1.5,.55),(L+.55+k*.57,1.5,1.15),(L+.2+k*.57,1.5,1.15))}" fill="#B9DAF5"/>')
    o.append(box(L - .05, -.65, 1.6, L + 1.95, 1.55, 1.74, ("#3E9A8E", "#2F7F75", "#25685F")))
    fx, fy = P(L + .95, .45, 1.74)
    o.append(f'<g transform="translate({fx:.1f} {fy:.1f})"><path d="M-3.5 -18V-10L-11 3H11L3.5 -10V-18Z" fill="#fff" stroke="#13202E" stroke-width="1.7" stroke-linejoin="round"/><path d="M-7.8 -2H7.8L11 3H-11Z" fill="#7FD0C5"/><circle class="bub b0" cx="-2" cy="-4" r="1.6" fill="#fff"/><circle class="bub b1" cx="2.5" cy="-5" r="1.2" fill="#fff"/><circle class="bub b2" cx="0" cy="-3" r="1" fill="#fff"/></g>')
    o.append('</g>')
    for xx, sc in ((L + .25, .8), (L + 1.6, .7)):                             # low bushes in front of the wall, drawn after it so nothing is cut
        o.append(aak(xx, 1.72, sc))
    cx, cy = P(L + .95, .45, 4.05)
    o.append(f'<g class="crystal-wrap stn" data-st="lab" tabindex="0" role="button" aria-label="Hydroxyapatite" transform="translate({cx:.1f} {cy:.1f})"><g class="crystal"><g class="crystal-tw">{crystal(0, 0, 18, 30)}</g></g></g>')
    # 4 packing: an open shed built onto the side of the hydrated lime plant, and a gantry crane
    _c = P(13.4, 1.9, .9); o.append(f'<g class="bagging stn" data-st="bagging" data-cx="{_c[0]:.1f}" data-cy="{_c[1]:.1f}" tabindex="0" role="button" aria-label="{lab["bagging"]}">')
    TL = ("#E4F6F3", "#B8E4DE", "#9FD3CB")
    o.append(box(11.4, .3, 0, 13.3, 2.3, .07, "stone"))                    # shed floor, flush with the plant wall
    o.append(box(11.4, .3, .07, 13.3, .42, 1.45, TL))                       # back wall
    o.append(f'<polygon points="{pts((11.55,.42,.75),(11.95,.42,.75),(11.95,.42,1.2),(11.55,.42,1.2))}" fill="#3E8F85" opacity=".0"/>')
    # bag chute from the plant into the shed
    o.append(f'<polygon points="{pts((11.4,1.0,1.3),(11.9,1.0,1.0),(11.9,1.35,1.0),(11.4,1.35,1.3))}" fill="#8E9AA6"/>')
    for (bx, by, st_) in ((11.9, .85, "#3F6FC2"), (12.6, .85, "#D9342D"), (11.9, 1.55, "#2F8A7E"), (12.6, 1.55, "#3F6FC2")):
        o.append(jumbo(bx - .29, by - .29, .07, bx + .29, by + .29, .72, st_))
    o.append(jumbo(11.95 - .29, .85 - .29, .72, 11.95 + .29, .85 + .29, 1.3, "#D9342D"))
    for (px_, py_) in ((13.22, 2.22), (11.48, 2.22)):                         # roof posts
        o.append(box(px_ - .05, py_ - .05, .07, px_ + .05, py_ + .05, 1.5, "steel"))
    o.append(box(11.35, .25, 1.5, 13.38, 2.38, 1.62, ("#3E9A8E", "#2F7F75", "#25685F")))   # canopy, same green as the plant
    o.append(f'<polygon points="{pts((11.35,2.38,1.5),(13.38,2.38,1.5),(13.38,2.38,1.42),(11.35,2.38,1.42))}" fill="#D9342D"/>')
    o.append('</g>')
    CX0, CX1, CY0, CY1, CZ = 13.55, 14.75, .9, 4.05, 2.75
    # ready bag waiting under the crane
    PK = (13.62, 1.5)
    o.append(f'<g class="cr-ready">{jumbo(PK[0] - .3, PK[1] - .3, .07, PK[0] + .3, PK[1] + .3, .82, "#2F8A7E")}</g>')
    o.append(box(PK[0] - .38, PK[1] - .38, 0, PK[0] + .38, PK[1] + .38, .07, ("#C9A16E", "#A9814E", "#8F6B3E")))
    # hydra-style pick-and-carry crane parked in the loading bay (boom is drawn later, it moves)
    CRX, CRY = 15.38, 2.2
    OR = ("#FFB43A", "#E8931A", "#C97A10")
    cb_ = local(box(-.5, -.42, .2, .5, .42, .45, OR))
    cb_ += local(f'<polygon points="{pts((-.5,.42,.22),(.5,.42,.22),(.5,.42,.34),(-.5,.42,.34))}" fill="#13202E"/>')
    for k_ in range(5):
        cb_ += local(f'<polygon points="{pts((-.42+k_*.2,.42,.22),(-.34+k_*.2,.42,.22),(-.26+k_*.2,.42,.34),(-.34+k_*.2,.42,.34))}" fill="#FFD21F"/>')
    cb_ += local(box(-.5, .02, .45, -.08, .42, .98, OR))                                   # cab
    cb_ += local(f'<polygon points="{pts((-.46,.42,.6),(-.12,.42,.6),(-.12,.42,.92),(-.46,.42,.92))}" fill="#BFE0FF"/>')
    cb_ += local(f'<polygon points="{pts((-.08,.08,.6),(-.08,.38,.6),(-.08,.38,.92),(-.08,.08,.92))}" fill="#A9D2F5"/>')
    cb_ += local(box(-.52, 0, .98, -.06, .44, 1.04, ("#2B3440", "#1E2630", "#151B22")))
    cb_ += local(box(.06, -.22, .45, .42, .22, .95, OR))                                   # boom pivot post
    cb_ += local(box(.26, -.3, .45, .5, .3, .7, ("#2B3440", "#1E2630", "#151B22")))         # counterweight
    for (wx_, wy_) in ((-.32, .44), (.32, .44)):
        q_ = at(wx_, wy_, .2)
        cb_ += f'<g transform="translate({q_[0]:.1f} {q_[1]:.1f})"><ellipse rx="8" ry="9.4" fill="#1E2630" stroke="#13202E" stroke-width="1"/><ellipse rx="3.6" ry="4.2" fill="#FFB43A"/></g>'
    cpos = P(CRX, CRY, 0)
    o.append(f'<g class="hydra" transform="translate({cpos[0]:.1f} {cpos[1]:.1f})"><ellipse cx="0" cy="14" rx="34" ry="10" fill="#13202E" opacity=".1"/>{cb_}</g>')
    _pv = at(.24, 0, .92); PV = (cpos[0] + _pv[0], cpos[1] + _pv[1])
    # vehicles: a short film driven by the page script (load, drive, tip, return)
    R = lambda x: P(x, 3.35, 0)
    o.append(vehicle("stone", "v1", R(2.85), R(4.95), 0, "dh"))
    o.append(vehicle("bags", "v3", R(14.0), R(20.5), 3, sc=1.35))
    B0 = P(14.0, 0, 0); ex_ = [P(15.0, 0, 0)[i] - B0[i] for i in (0, 1)]; ey_ = [P(14.0, 1, 0)[i] - B0[i] for i in (0, 1)]; ez_ = [P(14.0, 0, 1)[i] - B0[i] for i in (0, 1)]
    o.append(f'<g class="crane-move" data-b="{B0[0]:.2f},{B0[1]:.2f}" data-ex="{ex_[0]:.3f},{ex_[1]:.3f}" data-ey="{ey_[0]:.3f},{ey_[1]:.3f}" data-ez="{ez_[0]:.3f},{ez_[1]:.3f}" '
             f'data-x0="{CX0}" data-x1="{CX1}" data-cz="{CZ}" data-pk="{PK[0]},{PK[1]}" data-pv="{PV[0]:.1f},{PV[1]:.1f}">')
    o.append('<path class="cr-boom" d="" fill="#FFB43A" stroke="#13202E" stroke-width="1.5" stroke-linejoin="round"/><path class="cr-tip" d="" fill="url(#haz)" stroke="#13202E" stroke-width="1.5" stroke-linejoin="round"/>')
    o.append('<path class="cr-cable" d="M0 0L0 0" stroke="#13202E" stroke-width="1.6"/>')
    o.append(f'<g class="cr-bag" style="opacity:0">{local(jumbo(-.365, -.365, -.81, .365, .365, 0, "#2F8A7E"))}</g>')
    o.append(f'<g class="cr-hook">{local(box(-.09, -.09, -.02, .09, .09, .16, ("#FFD21F", "#E0B400", "#C49A00")))}<path d="M0 2q-4 5 0 8q4 2 4 -2" fill="none" stroke="#13202E" stroke-width="2"/></g>')
    o.append(f'<g class="cr-head">{local(box(-.13, -.13, -.16, .13, .13, .06, ("#2B3440", "#1E2630", "#151B22")))}</g>')
    o.append('</g>')
    # station labels
    # comic sound effects, popped by the script at the right moments
    hx, hy = P(4.2, 2.66, 1.4); vx, vy = P(3.4, 3.6, 1.6); zx, zy = P(17.2, 3.6, 1.4)
    fxw = lab.get("fx", {"thud": "Thud!", "vroom": "Vroom!", "zoom": "Zoom!"})
    o.append(burst(hx - 18, hy - 10, fxw["thud"], "fx-thud1") +
             burst(vx, vy, fxw["vroom"], "fx-vroom") + burst(zx, zy, fxw["zoom"], "fx-zoom"))
    o.append(label(1.0, .6, 2.0, 1, lab["mine"], "l1", tilt=-2) + label(5.9, 1.6, 3.4, 2, lab["kilns"], "l2", tilt=2) +
             label(10.3, 1.0, 2.85, 3, lab["hydrator"], "l3", tilt=-2) + label(12.4, 2.38, 1.62, 4, lab["bagging"], "l4", tilt=2) +
             label(16.65, .45, 1.74, 5, lab["lab"], "l5", tilt=-2))
    o.append('</svg>')
    return "".join(o)

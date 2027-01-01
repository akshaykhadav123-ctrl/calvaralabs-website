"""XRD results page for the nano hydroxyapatite development samples: /hydroxyapatite/xrd-results/"""

# The one place that names the laboratory. If CRF does not allow its name, set LAB = "an external university laboratory".
LAB = "the Central Research Facility, IIT Jodhpur"
DATE = "1 January 2027"
PATH = "hydroxyapatite/xrd-results"

ROWS = [  # sample, crystal width, crystal length, length / width
    ("CAL-1", "11 to 13 nm", "26 to 37 nm", "2.4 to 2.9"),
    ("CAL-2", "9 to 11 nm", "24 to 35 nm", "2.6 to 3.1"),
    ("CAL-3", "9 to 12 nm", "22 to 35 nm", "2.4 to 3.0"),
    ("CAL-4", "16 to 19 nm", "38 to 56 nm", "2.4 to 2.9"),
]
IMPURITIES = [
    ("Calcium hydroxide (lime)", "18.0° and 34.1°", "Not detected, limit about 1 %"),
    ("Calcite (chalk)", "29.4°", "Not detected, limit about 1 %"),
    ("Calcium oxide", "37.4°", "Not detected, limit about 1 %"),
    ("Brushite", "11.7°", "Not detected, limit about 2 % (estimate)"),
    ("β-tricalcium phosphate", "31.0° and 27.8°", "Not detected, limit about 2 % (estimate)"),
]


def build(b):
    root = "../../"
    sizes = "".join(f'<tr><th scope="row">{s}</th><td class="num">{w}</td><td class="num">{l}</td><td class="num">{r}</td></tr>' for s, w, l, r in ROWS)
    imps = "".join(f'<tr><th scope="row">{n}</th><td class="num">{p}</td><td>{r}</td></tr>' for n, p, r in IMPURITIES)
    originals = "".join(
        f'<figure class="g-fig"><a href="{root}assets/photos/hap-xrd-cal-{i}.webp" target="_blank" rel="noopener"><img src="{root}assets/photos/hap-xrd-cal-{i}.webp" width="750" height="500" loading="lazy" decoding="async" '
        f'alt="Original XRD graph of sample CAL-{i}, with the highest peak near 32 degrees two theta"></a><figcaption>CAL-{i}, original graph</figcaption></figure>' for i in range(1, 5))
    ask = b.wa("Hello Akshay, please share the XRD report for your nano hydroxyapatite samples CAL-1 to CAL-4. Our use: ___")
    hap = b.href(root, "hydroxyapatite")
    body = f'''
<section class="page-head"><div class="wrap">
{b.crumbs(root, "XRD results")}
<h1>Nano hydroxyapatite: first XRD results</h1>
<p class="lede">Four development samples were measured by X-ray diffraction (XRD) at {LAB}, on {DATE}. All four are hydroxyapatite, and no other crystalline material was detected.</p>
<div class="btn-row" style="margin-top:18px"><a class="btn btn-wa" href="{ask}">Ask for the XRD report</a><a class="btn btn-line" href="{hap}#nano">Nano grade target specification</a></div>
</div></section>

<section class="section" id="patterns"><div class="wrap">
<div class="section-head"><h2>The XRD patterns</h2><p class="lede">Every main peak sits at a known hydroxyapatite position. Wide peaks mean small crystals.</p></div>
<figure class="g-fig"><img src="{root}assets/photos/hap-xrd-patterns.webp" width="1600" height="1120" decoding="async" alt="XRD patterns of four nano hydroxyapatite samples, CAL-1 to CAL-4, from 10 to 70 degrees two theta. All main peaks match hydroxyapatite."><figcaption>XRD patterns of CAL-1 to CAL-4, Cu Kα radiation, 10 to 70° 2θ. Drawn by us from the laboratory's data, shifted up for clarity.</figcaption></figure>
<h3 style="margin:36px 0 14px">The original graphs, as we received them</h3>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,420px),1fr));gap:22px">{originals}</div>
<h3 style="margin:36px 0 14px">How we received the data</h3>
<figure class="g-fig" style="max-width:760px"><a href="{root}assets/photos/hap-xrd-iit-jodhpur-email.webp" target="_blank" rel="noopener"><img src="{root}assets/photos/hap-xrd-iit-jodhpur-email.webp" width="1400" height="1056" loading="lazy" decoding="async" alt="Email from the Central Research Facility, IIT Jodhpur, dated 1 January 2027, sending the XRD data as an attachment"></a><figcaption>Email from the Central Research Facility, IIT Jodhpur, with the XRD data attached, 1 January 2027. Personal details are hidden.</figcaption></figure>
</div></section>

<section class="section section-tint" id="size"><div class="wrap">
<div class="section-head"><h2>Crystal size</h2><p class="lede">Average crystal size, calculated by us from the laboratory's raw data.</p></div>
<div class="table-box fit"><table style="min-width:0"><thead><tr><th scope="col">Sample</th><th scope="col">Width</th><th scope="col">Length</th><th scope="col">Length ÷ width</th></tr></thead><tbody>{sizes}</tbody></table></div>
<div class="prose" style="margin-top:18px"><p>Each range gives the answers from two calculation methods. These are crystal sizes, not particle sizes. Crystals can group into larger particles.</p>
<p>The four samples were made by different recipes. We share recipe and additive details with buyers on request.</p></div>
</div></section>

<section class="section" id="impurities"><div class="wrap">
<div class="section-head"><h2>Impurities checked</h2><p class="lede">The result is the same for all four samples.</p></div>
<div class="table-box fit"><table style="min-width:0"><thead><tr><th scope="col">Material</th><th scope="col">Peak position (2θ)</th><th scope="col">Result</th></tr></thead><tbody>{imps}</tbody></table></div>
</div></section>

<section class="section section-tint" id="limits"><div class="wrap">
<div class="prose"><h2>What these results do not show</h2>
<p>XRD does not measure particle shape, heavy metals, the exact Ca/P ratio, surface residues or a small non-crystalline part. Electron microscopy (TEM), FTIR and heavy metals testing are the next steps.</p>
<p>The nano grade is still in development. These results apply only to the four samples tested, not to our micro grade or to future lots. The laboratory measured the samples; the analysis on this page is ours and is not a laboratory certificate or endorsement.</p>
<div class="btn-row"><a class="btn btn-solid" href="{hap}">See our hydroxyapatite grades</a></div></div>
</div></section>
{b.cta_band(root, "Follow the nano grade", "Tell us your use and the specification you work to. We will share new test results as they arrive.", product="hydroxyapatite")}
'''
    b.page(PATH, root, "hydroxyapatite", "Nano Hydroxyapatite XRD Results | Calvara Labs, Jodhpur",
           f"XRD results for four nano hydroxyapatite development samples measured at {LAB.removeprefix('the ')}: all hydroxyapatite, no lime or calcite detected.",
           body, og_image="og-hap.png")

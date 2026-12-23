"""Detail cards for the explorable hero: one pane per station, each with a small looping
illustration of the method and two short lines of explanation. Text comes per language."""

INK = "#13202E"

def _t(x, y, s, size=15, w=700, fill=INK, anchor="middle", cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<text{c} x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}" font-family="Jost,system-ui,sans-serif">{s}</text>'

def ill_mine():
    layers = "".join(f'<rect x="40" y="{44 + i * 16}" width="150" height="16" fill="{c}" stroke="{INK}" stroke-width="1.5"/>'
                     for i, c in enumerate(("#F2EEE6", "#E4DDCF", "#D6CDBC", "#C8BDA9")))
    chips = "".join(f'<rect class="chip c{i}" x="187" y="60" width="7" height="6" rx="1.5" fill="#EFEAE0" stroke="{INK}" stroke-width="1.2"/>' for i in range(3))
    # pivot = the grip; the iron point sits at (-24,-44) and meets the rock face (x=190) at rotate(-25deg)
    pick = (f'<g transform="translate(229 94)"><g class="pick"><path d="M0 2L0 -50" stroke="#8A5A2B" stroke-width="5" stroke-linecap="round"/>'
            f'<path d="M-24 -44Q-14 -59 0 -59Q14 -59 24 -44Q12 -51 0 -51Q-12 -51 -24 -44Z" fill="#8E9AA6" stroke="{INK}" stroke-width="1.5" stroke-linejoin="round"/></g></g>')
    return (f'<svg viewBox="0 0 300 130" class="ill ill-mine">{layers}{chips}{pick}'
            f'<g transform="translate(70 22)"><rect x="-30" y="-15" width="60" height="22" rx="5" fill="#FFF0A8" stroke="{INK}" stroke-width="1.6"/>{_t(0, 1, "CaCO₃", 14)}</g></svg>')

def ill_kiln():
    flame = (f'<g transform="translate(150 92)"><g class="flame"><path d="M0 0C-16 -6 -14 -26 0 -40C2 -28 14 -22 10 -8C8 -2 4 0 0 0Z" fill="#FF8A3D" stroke="{INK}" stroke-width="1.6"/>'
             f'<path d="M0 -4C-6 -8 -5 -18 1 -24C2 -16 7 -14 5 -7Z" fill="#FFD25A"/></g></g>')
    therm = (f'<g transform="translate(150 20)"><rect x="-26" y="-12" width="52" height="20" rx="10" fill="#fff" stroke="{INK}" stroke-width="1.5"/>{_t(0, 3, "~900 °C", 12, 700, "#B5271F")}</g>')
    co2 = "".join(f'<g transform="translate(236 86)"><g class="co2 b{i}"><circle r="12" fill="#fff" stroke="{INK}" stroke-width="1.4"/>{_t(0, 4, "CO₂", 10)}</g></g>' for i in range(2))
    return (f'<svg viewBox="0 0 300 130" class="ill ill-kiln">'
            f'<g transform="translate(52 86)"><rect x="-34" y="-20" width="68" height="34" rx="7" fill="#F2EEE6" stroke="{INK}" stroke-width="1.6"/>{_t(0, 3, "CaCO₃")}</g>'
            f'<path d="M92 86H118M182 86H204" stroke="{INK}" stroke-width="2" marker-end="url(#ar)"/>{flame}{therm}'
            f'<g transform="translate(236 104)"><rect x="-30" y="-14" width="60" height="28" rx="7" fill="#fff" stroke="{INK}" stroke-width="1.6"/>{_t(0, 5, "CaO")}</g>{co2}'
            f'<defs><marker id="ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10Z" fill="{INK}"/></marker></defs></svg>')

def ill_hyd():
    drops = "".join(f'<g transform="translate({60 + i * 14} 26)"><path class="drop d{i}" d="M0 -6C4 0 4 4 0 6C-4 4 -4 0 0 -6Z" fill="#5DADE2" stroke="{INK}" stroke-width="1.2"/></g>' for i in range(3))
    heat = "".join(f'<path class="heat h{i}" d="M{214 + i * 14} 70q5 -6 0 -12t0 -12" fill="none" stroke="#E8912D" stroke-width="2.2" stroke-linecap="round"/>' for i in range(3))
    powder = "".join(f'<circle class="pw p{i % 4}" cx="{200 + (i * 13) % 70}" cy="{96 + (i * 7) % 14}" r="3" fill="#fff" stroke="{INK}" stroke-width="1"/>' for i in range(12))
    return (f'<svg viewBox="0 0 300 130" class="ill ill-hyd">{drops}'
            f'<g transform="translate(74 92)"><rect x="-34" y="-20" width="68" height="34" rx="7" fill="#fff" stroke="{INK}" stroke-width="1.6"/>{_t(0, 3, "CaO + H₂O", 13)}</g>'
            f'<path d="M116 92H170" stroke="{INK}" stroke-width="2" marker-end="url(#ar2)"/>{heat}{powder}'
            f'<g transform="translate(234 46)"><rect x="-36" y="-14" width="72" height="24" rx="7" fill="#FFF0A8" stroke="{INK}" stroke-width="1.6"/>{_t(0, 3, "Ca(OH)₂", 14)}</g>'
            f'<defs><marker id="ar2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10Z" fill="{INK}"/></marker></defs></svg>')

def ill_bag(kg):
    def chip(i, k, c):
        if i < 4:
            return f'<g transform="translate({170 + (i % 2) * 62} {30 + (i // 2) * 32})"><rect x="-28" y="-13" width="56" height="24" rx="12" fill="{c}" stroke="{INK}" stroke-width="1.5"/>{_t(0, 4, k, 12.5, 700, "#fff")}</g>'
        return f'<g transform="translate(201 98)"><rect x="-59" y="-13" width="118" height="24" rx="12" fill="{c}" stroke="{INK}" stroke-width="1.5"/>{_t(0, 4, k, 12.5, 700, "#fff")}</g>'
    chips = "".join(chip(i, k, c) for i, (k, c) in enumerate(zip(kg, ("#D9342D", "#C46A12", "#2F8A7E", "#7B4B73", "#13202E"))))
    return (f'<svg viewBox="0 0 300 130" class="ill ill-bag"><defs><clipPath id="sk"><path d="M40 30Q40 22 50 22H100Q110 22 110 30V112H40Z"/></clipPath></defs>'
            f'<rect class="fill" x="40" y="22" width="70" height="90" fill="#F2EEE6" clip-path="url(#sk)"/>'
            f'<path d="M40 30Q40 22 50 22H100Q110 22 110 30V112H40Z" fill="none" stroke="{INK}" stroke-width="2"/>'
            f'<rect x="40" y="58" width="70" height="16" fill="#D9342D" opacity=".9"/>{_t(75, 70, "Ca(OH)₂", 11, 700, "#fff")}'
            f'<path class="spout" d="M75 4V18" stroke="#BFC8D2" stroke-width="6" stroke-linecap="round" stroke-dasharray="3 5"/>{chips}</svg>')

def ill_lab():
    crys = (f'<g transform="translate(78 66)"><g class="spin">'
            f'<polygon points="0,-44 22,-28 22,22 0,38 -22,22 -22,-28" fill="#9ADCD3" stroke="{INK}" stroke-width="1.8"/>'
            f'<polygon points="0,-44 22,-28 0,-14 -22,-28" fill="#E6FAF7" stroke="{INK}" stroke-width="1.4"/>'
            f'<path d="M0 -14V38" stroke="{INK}" stroke-width="1.2"/></g></g>')
    flask = (f'<g transform="translate(232 94)"><path d="M-6 -42V-24L-24 8H24L6 -24V-42Z" fill="#fff" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/>'
             f'<path d="M-17 -4H17L24 8H-24Z" fill="#7FD0C5"/>' +
             "".join(f'<circle class="fb f{i}" cx="{-6 + i * 6}" cy="-2" r="2.4" fill="#fff" stroke="{INK}" stroke-width=".8"/>' for i in range(3)) + '</g>')
    return (f'<svg viewBox="0 0 300 130" class="ill ill-lab">{crys}{flask}'
            f'<g transform="translate(160 28)"><rect x="-56" y="-14" width="112" height="24" rx="7" fill="#FFF0A8" stroke="{INK}" stroke-width="1.6"/>{_t(0, 3, "Ca₁₀(PO₄)₆(OH)₂", 12.5)}</g></svg>')

ILL = {"mine": ill_mine, "kilns": ill_kiln, "hydrator": ill_hyd, "lab": ill_lab}

def panel(det, ui, order=("mine", "kilns", "hydrator", "bagging", "lab")):
    panes = []
    for st in order:
        d = det[st]
        ill = ill_bag(d["kg"]) if st == "bagging" else ILL[st]()
        lines = "".join(f'<p style="--i:{i + 2}">{x}</p>' for i, x in enumerate(d["p"]))
        link = f'<a class="dt-link" style="--i:4" href="{d["href"]}">{d["link"]}</a>' if d.get("href") else ""
        panes.append(f'<section class="dt-pane" data-st="{st}"><h3 style="--i:0">{d["t"]}</h3><div class="dt-ill" style="--i:1">{ill}</div>{lines}{link}</section>')
    dots = "".join(f'<i data-st="{st}"></i>' for st in order)
    return (f'<div class="detail" hidden role="dialog" aria-label="{ui["dlg"]}"><div class="dt-card">'
            f'<div class="dt-top"><span class="dt-dots">{dots}</span><button type="button" class="dt-x" aria-label="{ui["close"]}">&#215;</button></div>'
            f'{"".join(panes)}'
            f'<div class="dt-nav"><button type="button" class="dt-prev">&#8249; {ui["prev"]}</button><button type="button" class="dt-next">{ui["next"]} &#8250;</button></div>'
            f'</div></div>'
            f'<p class="iso-hint"><span></span>{ui["hint"]}</p>')

DET_EN = {
    "mine": {"t": "Limestone from the mine", "p": ["Limestone, which is calcium carbonate (CaCO₃), is quarried in benches and loaded onto dumpers.",
                                                   "Stone of the right size is trucked to the plant and goes up the skip hoist to the top of the kiln."]},
    "kilns": {"t": "Burning in the kilns", "p": ["In our vertical shaft kilns the stone is heated to about 900 °C.",
                                                 "It gives off carbon dioxide and becomes quicklime: CaCO₃ → CaO + CO₂."]},
    "hydrator": {"t": "Hydrating and milling", "p": ["Quicklime meets a measured dose of water and gives off heat: CaO + H₂O → Ca(OH)₂.",
                                                     "The dry powder is milled and air-classified, and every lot is tested in our plant lab."]},
    "bagging": {"t": "Bagging and dispatch", "kg": ["25 kg", "30 kg", "35 kg", "40 kg", "900 kg jumbo"],
                "p": ["Four grades, 80 to 92 % Ca(OH)₂, packed in 25, 30, 35 or 40 kg bags or 900 kg jumbo bags.",
                      "Every dispatch goes out with its Certificate of Analysis."], "href": "hydrated-lime/", "link": "See all grades"},
    "lab": {"t": "Hydroxyapatite reactor", "p": ["Our second product: synthetic, animal-free hydroxyapatite, Ca₁₀(PO₄)₆(OH)₂.",
                                                    "Made in our own plant, and every lot is tested for purity before it ships."],
            "href": "hydroxyapatite/", "link": "About hydroxyapatite"},
}
UI_EN = {"hint": "Tap a building to explore", "prev": "Previous", "next": "Next", "close": "Close", "dlg": "How we make it"}

DET_HI = {
    "mine": {"t": "खदान से चूना पत्थर", "p": ["चूना पत्थर यानी कैल्शियम कार्बोनेट (CaCO₃) खदान से सीढ़ीनुमा कटाई में निकालकर डंपर में भरा जाता है।",
                                              "सही आकार का पत्थर ट्रक से प्लांट आता है और स्किप होइस्ट से भट्ठे के ऊपर पहुँचता है।"]},
    "kilns": {"t": "भट्ठों में पकाई", "p": ["हमारे वर्टिकल शाफ़्ट भट्ठों में पत्थर लगभग 900 °C तक गरम होता है।",
                                           "कार्बन डाइऑक्साइड निकलती है और क्विकलाइम बनता है: CaCO₃ → CaO + CO₂।"]},
    "hydrator": {"t": "हाइड्रेशन और पिसाई", "p": ["क्विकलाइम में नपा-तुला पानी मिलता है और गर्मी निकलती है: CaO + H₂O → Ca(OH)₂।",
                                                  "सूखे पाउडर की पिसाई और एयर-क्लासिफ़िकेशन होती है, और हर लॉट हमारी प्लांट लैब में जाँचा जाता है।"]},
    "bagging": {"t": "पैकिंग और डिस्पैच", "kg": ["25 किलो", "30 किलो", "35 किलो", "40 किलो", "900 किलो जंबो"],
                "p": ["चार ग्रेड, 80 से 92 % Ca(OH)₂, 25, 30, 35 या 40 किलो के बैग या 900 किलो जंबो बैग में।",
                      "हर डिस्पैच के साथ उसका सर्टिफ़िकेट ऑफ़ एनालिसिस जाता है।"], "href": "hydrated-lime/", "link": "सभी ग्रेड देखें"},
    "lab": {"t": "हाइड्रॉक्सीएपेटाइट रिएक्टर", "p": ["हमारा दूसरा उत्पाद: कृत्रिम, पशु-मुक्त हाइड्रॉक्सीएपेटाइट, Ca₁₀(PO₄)₆(OH)₂।",
                                                         "हमारे अपने प्लांट में बनता है, और हर लॉट भेजने से पहले शुद्धता के लिए जाँचा जाता है।"],
            "href": "../hydroxyapatite/", "link": "हाइड्रॉक्सीएपेटाइट के बारे में"},
}
UI_HI = {"hint": "किसी इमारत पर टैप करके देखें", "prev": "पिछला", "next": "अगला", "close": "बंद करें", "dlg": "हम इसे कैसे बनाते हैं"}

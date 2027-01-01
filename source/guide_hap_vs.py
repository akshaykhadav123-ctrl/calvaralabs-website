"""Article: hydroxyapatite vs fluoride toothpaste. Facts are cited in the Sources list at the end."""

_R = [
    ("Cochrane 2019, Fluoride toothpastes of different strengths (96 studies)", "https://www.cochrane.org/CD007868"),
    ("Paszynska et al. 2023, 18-month trial in adults, Frontiers in Public Health", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10393266/"),
    ("Popular Science, November 2026, What the science says about hydroxyapatite toothpaste", "https://www.popsci.com/science/what-is-nano-hydroxyapatite-toothpaste/"),
    ("Yahoo Health, December 2026, Dentists on who may benefit from swapping", "https://health.yahoo.com/your-body/oral-health/teeth-cavities/article/dentists-explain-who-may-benefit-from-swapping-fluoride-toothpaste-for-hydroxyapatite-and-what-it-means-for-your-teeth-161716201.html"),
    ("Limeback et al. 2023, Hydroxyapatite for sensitive teeth: review of 44 trials", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9844412"),
    ("US FDA, 510(k) K260830, 18 March 2026", "https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260830"),
    ("American Dental Association, Toothpastes", "https://www.ada.org/resources/ada-library/oral-health-topics/toothpastes"),
    ("Lok Sabha starred question 58, July 2018, Fluoride content in toothpaste", "https://eparlib.nic.in/bitstream/123456789/778544/1/AS58.pdf"),
    ("National Centre for Disease Control, 2022, CD Alert on Fluorosis", "https://ncdc.mohfw.gov.in/wp-content/uploads/2024/05/CD-Alert-on-Fluorosis-Final-28-Apr-2022.pdf"),
    ("Fluorosis in endemic villages of Jodhpur district, Rajasthan", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5787950"),
    ("EU SCCS 2025, Opinion on hydroxyapatite (nano), SCCS/1677/25", "https://repositorio.insa.pt/bitstreams/e5a235e1-c57f-447b-9de1-3317396967d2/download"),
]


def c(*n):
    return '<sup class="cite">' + ", ".join(f'<a href="#source-{i}" aria-label="Source {i}">{i}</a>' for i in n) + "</sup>"


_SOURCES = '<ol class="g-src">' + "".join(
    f'<li id="source-{i}"><a href="{u}" rel="noopener">{t}</a></li>' for i, (t, u) in enumerate(_R, 1)) + "</ol>"


def _bar(label, pct, cls):
    return f'<div class="vbar"><span>{label}</span><i class="{cls}" style="width:{pct}%"><b>{pct}\u00a0%</b></i></div>'


GUIDE = {
    "slug": "hydroxyapatite-vs-fluoride-toothpaste",
    "date": "2027-01-01",
    "h1": "Hydroxyapatite vs fluoride toothpaste: who should switch?",
    "seo": "Hydroxyapatite vs Fluoride Toothpaste: Who Should Switch?",
    "desc": "Hydroxyapatite or fluoride toothpaste? What the trials found on cavities and sensitive teeth, the 2026 US FDA clearance, fluoride rules in India, and who should not switch.",
    "answer": "For most people, fluoride toothpaste is still the safer choice, because it has far more research behind it. Hydroxyapatite did about as well against cavities in the trials run so far, and it looks good for sensitive teeth. If you rarely get cavities, it is a reasonable option. If you get them often, stay with fluoride unless your dentist says otherwise.",
    "lede": "Fluoride-free toothpaste is in the news again, and the US regulator cleared one for sensitive teeth in 2026. Here is what has been proven, what has not, and how to decide.",
    "min": 7,
    "about": "Hydroxyapatite",
    "image": "/assets/photos/hydroxyapatite-vs-fluoride-how-they-work.webp",
    "citation": [u for _t, u in _R],
    "sections": [
        ("difference", "What is the difference?", f"""
<p>Your teeth lose a little mineral every time you eat or drink something sugary or acidic. Saliva puts some of it back. Both ingredients help with that repair, in different ways.</p>
<ul>
<li><b>Fluoride</b> helps the calcium and phosphate in your saliva settle back into the tooth. The repaired surface also stands up to acid better.</li>
<li><b>Hydroxyapatite</b> is the mineral itself. Its particles stick to rough, weakened spots and can cover the tiny open channels that make teeth sensitive.</li>
</ul>
<figure class="g-fig"><img src="../../assets/photos/hydroxyapatite-vs-fluoride-how-they-work.webp" width="1600" height="1040" loading="lazy" decoding="async" alt="Two drawings of a tooth surface. Left: fluoride helps minerals from saliva rebuild the surface. Right: hydroxyapatite particles fill rough spots and cover open channels.">
<figcaption>Simplified drawing, not to scale.</figcaption></figure>
<div class="table-box fit"><table style="min-width:0"><thead><tr><th scope="col"></th><th scope="col">Fluoride</th><th scope="col">Hydroxyapatite</th></tr></thead><tbody>
<tr><th scope="row">Cavities</th><td>Proven in large reviews of many trials</td><td>As good as fluoride in a few trials</td></tr>
<tr><th scope="row">Sensitive teeth</th><td>Some types help</td><td>Good evidence, though much of it is industry-linked</td></tr>
<tr><th scope="row">If swallowed</th><td>Too much while teeth are forming can mark them</td><td>No fluorosis risk; still not for eating</td></tr>
<tr><th scope="row">US anti-cavity claim</th><td>Allowed</td><td>Not allowed</td></tr>
<tr><th scope="row">Japan anti-cavity claim</th><td>Allowed</td><td>Allowed since 1993{c(3)}</td></tr>
</tbody></table></div>"""),
        ("cavities", "Which is better at preventing cavities?", f"""
<p>Fluoride has the stronger case. A 2019 Cochrane review pulled together 96 studies and found that toothpaste with 1,000 ppm fluoride or more leads to less decay than toothpaste without it.{c(1)}</p>
<p>Hydroxyapatite has been tested head to head with fluoride only a few times. The best known trial followed healthy adults for 18 months. This is the share who had no new decay:{c(2)}</p>
<figure class="g-fig"><div class="vbars">{_bar("10 % hydroxyapatite", 89.3, "a")}{_bar("1,450 ppm fluoride", 87.4, "b")}</div>
<figcaption>The gap is too small to call a winner. The trial shows hydroxyapatite was no worse, not that it was better.</figcaption></figure>
<p>A similar trial in children aged 3 to 7 also found no clear difference.{c(3)}</p>
<p><b>Now the fine print.</b></p>
<ul>
<li>A company that makes hydroxyapatite toothpaste helped pay for both trials.{c(3, 4)}</li>
<li>The adults were aged 18 to 45, had healthy mouths and used electric toothbrushes.{c(4)} People with a lot of decay were not tested.</li>
<li>Each trial had fewer than 200 people.{c(3)} Fluoride has decades of trials behind it.{c(1)}</li>
</ul>"""),
        ("sensitive", "Is hydroxyapatite good for sensitive teeth?", f"""
<p>This is where it looks strongest. Sensitive teeth hurt because tiny channels under the enamel are open, and cold or touch reaches the nerve. Hydroxyapatite can plug those channels.</p>
<p>A 2023 review of 44 trials found it eased sensitivity about 40 % more than a dummy treatment and 23 % more than fluoride.{c(5)} Two of its three authors work for a company that sells it,{c(4)} so treat the exact numbers with care.</p>
<p>In March 2026 the US Food and Drug Administration cleared a hydroxyapatite toothpaste from the Japanese company Sangi for sensitive teeth.{c(6)} The clearance covers sensitivity only, not cavities, and it rested on lab tests.{c(4)}</p>"""),
        ("who", "Who should switch, and who should not?", f"""
<div class="table-box fit"><table style="min-width:0"><thead><tr><th scope="col">If this is you</th><th scope="col">A sensible choice</th></tr></thead><tbody>
<tr><th scope="row">You get cavities often</th><td>Stay with fluoride{c(4)}</td></tr>
<tr><th scope="row">You have a dry mouth or exposed roots</th><td>Stay with fluoride{c(4)}</td></tr>
<tr><th scope="row">You rarely get cavities and your teeth are sensitive</th><td>Hydroxyapatite is worth trying</td></tr>
<tr><th scope="row">You will not use fluoride</th><td>Hydroxyapatite. Guidance in the US dental association&rsquo;s journal calls it the likely second-best option{c(3)}</td></tr>
<tr><th scope="row">It is for a young child</th><td>Ask the dentist first. Fluoride in a tiny amount is still the standard advice</td></tr>
<tr><th scope="row">You want both</th><td>Some toothpastes contain both. Swapping between two tubes has no clear benefit{c(4)}</td></tr>
</tbody></table></div>
<p>For children using fluoride toothpaste, the American Dental Association advises a smear the size of a grain of rice until age 3, then a pea-sized amount until age 6. Watch them brush, and teach them to spit it out.{c(7)}</p>
<p>Whichever tube you pick, brushing twice a day matters more than the brand. Pain, a visible hole or a loose tooth needs a dentist, not a new toothpaste.</p>"""),
        ("india", "What about fluoride in India?", f"""
<p>India has a fluoride problem, but mostly in its water. The national health ministry&rsquo;s disease centre says water should have no more than 1 mg of fluoride per litre, and some Indian sources have measured 48.{c(9)} Too much, over years, causes fluorosis: marked teeth and, in bad cases, damaged bones.</p>
<p>It is a local issue for us. Researchers report high groundwater fluoride across Rajasthan, including Jodhpur district, where our plant is.{c(10)}</p>
<ul>
<li><b>If your water comes from a borewell,</b> have the fluoride tested. That matters far more than your toothpaste.</li>
<li><b>If your area has high fluoride,</b> tell your dentist before choosing a toothpaste for a child under 6, because young children swallow some of it.</li>
<li><b>Check the label.</b> Indian rules cap fluoride in toothpaste at 1,000 ppm and say the amount must be printed on the pack.{c(8)}</li>
</ul>"""),
        ("myths", "4 claims to be careful with", f"""
<div class="myth"><h3>&ldquo;Regrows your enamel&rdquo;</h3><p>No toothpaste can. Both ingredients can help harden a weak spot before it becomes a hole. Neither fills a cavity.</p></div>
<div class="myth"><h3>&ldquo;FDA approved to fight cavities&rdquo;</h3><p>Not true for hydroxyapatite. US rules let only fluoride toothpaste make that claim.{c(4)} The 2026 clearance was for sensitive teeth.</p></div>
<div class="myth"><h3>&ldquo;Fluoride toothpaste is poison&rdquo;</h3><p>Used as directed and spat out, the WHO and the American Dental Association consider it safe and highly effective.{c(3)} The real risk is swallowing too much, which is why small children need tiny amounts.</p></div>
<div class="myth"><h3>&ldquo;Nano is always better&rdquo;</h3><p>Not shown. The children&rsquo;s trial used larger, micro-sized particles.{c(4)} In the EU, the nano form judged safe is one specific rod-shaped type, up to 29.5 % in toothpaste.{c(11)}</p></div>"""),
        ("label", "How to choose a hydroxyapatite toothpaste", """
<ol>
<li><b>Find it in the ingredients.</b> Look for &ldquo;hydroxyapatite&rdquo; by name. Words like &ldquo;mineral&rdquo; or &ldquo;enamel care&rdquo; prove nothing.</li>
<li><b>Look for a percentage.</b> The adult trial used 10 %. Many brands do not say how much they use, so ask.</li>
<li><b>Check micro or nano.</b> EU labels must say &ldquo;nano&rdquo;.</li>
<li><b>Check the source</b> if you need vegan, halal or kosher. Hydroxyapatite can be synthetic or come from animal bone.</li>
<li><b>Give it a few weeks</b> for sensitivity. If it still hurts, see a dentist.</li>
</ol>"""),
        ("makers", "If you make toothpaste", """
<p>The safest story for a brand today is sensitivity and fluoride-free care, backed by your own data. Cavity claims need evidence on your finished product and approval under the rules where you sell.</p>
<p>Your supplier should give you purity by XRD, the Ca/P ratio, the full particle size range and heavy metal results for the lot you buy. Our guide to <a href="../hydroxyapatite-for-toothpaste/">hydroxyapatite for toothpaste makers</a> explains each one.</p>
<p><b>Our interest in this:</b> we make hydroxyapatite powder and sell it to toothpaste makers. That is why we have told you who should stay with fluoride, and linked every source. <a href="../../hydroxyapatite/#quote">Ask us for a 250 g sample</a>.</p>"""),
    ],
    "faq": [
        ("Is hydroxyapatite toothpaste better than fluoride?", "Not proven. In the trials so far it prevented cavities about as well as fluoride, but there are only a few and a toothpaste maker helped fund them. Fluoride has much more evidence."),
        ("Can I use hydroxyapatite and fluoride together?", "Yes. Some toothpastes contain both, and some people use hydroxyapatite toothpaste with a fluoride mouthwash. Ask your dentist which suits you."),
        ("Is hydroxyapatite toothpaste safe for children?", "It carries no fluorosis risk, and one trial tested it in children aged 3 to 7. Children who get cavities still need fluoride, so ask a dentist before you switch."),
        ("How long does hydroxyapatite toothpaste take to work on sensitivity?", "One study saw less sensitivity to cold air and touch after two to four weeks of use."),
        ("Does hydroxyapatite toothpaste whiten teeth?", "Maybe slightly. Most of the evidence comes from lab tests, and good trials in people are still needed."),
        ("Is hydroxyapatite toothpaste approved in India?", "It is on sale in India. What a brand may claim depends on its licence and its evidence, so check the label and ask the maker."),
    ],
    "after": ("sources", "Sources", _SOURCES + '<p class="g-note">General information, not dental advice. Your dentist knows your teeth; we do not.</p>'),
    "related": ["what-is-hydroxyapatite", "hydroxyapatite-for-toothpaste"],
    "product": "hydroxyapatite",
}
for _k in ("sections",):
    GUIDE[_k] = [(a, b, __import__("re").sub(r"(?<=\d) %", "\u00a0%", t)) for a, b, t in GUIDE[_k]]

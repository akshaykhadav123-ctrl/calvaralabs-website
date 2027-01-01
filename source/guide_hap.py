"""Guide: What is hydroxyapatite (HAP)? Facts are cited in the Sources list at the end of the article."""

_R = [
    ("NIH Office of Dietary Supplements, Calcium fact sheet", "https://ods.od.nih.gov/factsheets/Calcium-HealthProfessional/"),
    ("Dorozhkin 2009, Calcium orthophosphates in nature, biology and medicine", "https://www.mdpi.com/1996-1944/2/2/399"),
    ("Rey et al. 2009, Bone mineral: chemical composition and structure", "https://pmc.ncbi.nlm.nih.gov/articles/PMC2760485"),
    ("NASA Spinoff, the origin of hydroxyapatite toothpaste", "https://spinoff.nasa.gov/node/11491"),
    ("Paszynska et al. 2023, 18-month toothpaste trial in adults", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10393266/"),
    ("Unterbrink et al. 2026, Review of fluoride-free toothpaste trials", "https://www.dovepress.com/fluoride-free-toothpastes-for-caries-prevention-a-systematic-review-of-peer-reviewed-fulltext-article-CCIDE"),
    ("American Dental Association, Toothpastes", "https://www.ada.org/resources/ada-library/oral-health-topics/toothpastes"),
    ("Limeback et al. 2023, Tooth whitening with hydroxyapatite: systematic review", "https://www.mdpi.com/2304-6767/11/2/50"),
    ("EU SCCS 2025, Opinion on hydroxyapatite (nano), SCCS/1677/25", "https://repositorio.insa.pt/bitstreams/e5a235e1-c57f-447b-9de1-3317396967d2/download"),
    ("RIVM 2025, summary of the EU opinion on nano hydroxyapatite", "https://www.rivm.nl/en/weblog/new-safety-data-confirms-hydroxyapatite-in-nanoform-is-safe-for-oral-care-products"),
    ("Rajaratnam et al. 2008, Coated hip implants followed for 15 to 21 years", "https://eprints.soton.ac.uk/187373/"),
    ("Carella et al. 2021, Calcium phosphates in cosmetics", "https://iris.cnr.it/retrieve/355e2507-edd5-416d-b23d-3d6f160257d3/materials-14-06398.pdf"),
    ("BioProcess International, Antibody purification with hydroxyapatite", "https://bioprocessintl.com/biochemicals-raw-materials/igm-purification-with-hydroxyapatite"),
    ("Rathnayake et al. 2022, Hydroxyapatite for removing fluoride from water", "https://agris.fao.org/search/fr/records/65de98cc6eef00c2cea0a10f"),
    ("The Potteries, Bone china", "https://thepotteries.org/types/bonechina.htm"),
]


def c(*n):
    return '<sup class="cite">' + ", ".join(f'<a href="#source-{i}" aria-label="Source {i}">{i}</a>' for i in n) + "</sup>"


_SOURCES = '<ol class="g-src">' + "".join(
    f'<li id="source-{i}"><a href="{u}" rel="noopener">{t}</a></li>' for i, (t, u) in enumerate(_R, 1)) + "</ol>"

GUIDE = {
    "slug": "what-is-hydroxyapatite",
    "date": "2026-12-28",
    "h1": "What is hydroxyapatite (HAP)? Uses, properties, facts and myths",
    "seo": "What Is Hydroxyapatite (HAP)? Uses, Properties, Facts, Myths",
    "desc": "Hydroxyapatite (HAP) is the calcium phosphate mineral in teeth and bone. What it does in toothpaste, cosmetics, implants and more, with research, facts and myths.",
    "answer": "Hydroxyapatite, or HAP, is a white mineral made of calcium and phosphate, with the formula Ca<sub>10</sub>(PO<sub>4</sub>)<sub>6</sub>(OH)<sub>2</sub>. Natural forms of it make your teeth and bones hard. A synthetic, animal-free powder is used in toothpaste, cosmetics, tablets, medical implants, laboratories and water treatment.",
    "lede": "You are carrying a few kilos of it right now. Here is what hydroxyapatite is, why so many products use it, and which claims about it are true.",
    "min": 8,
    "about": "Hydroxyapatite",
    "image": "/assets/photos/hydroxyapatite-in-teeth-and-bone.webp",
    "citation": [u for _t, u in _R],
    "sections": [
        ("meaning", "What does hydroxyapatite mean?", f"""
<p>The name has two parts. <b>Hydroxy</b> is the OH group in the crystal. <b>Apatite</b> is a family of phosphate minerals. You will see it shortened to HAP, HAp or HA, and geologists call it hydroxylapatite. In skincare, HA usually means hyaluronic acid, which is a completely different ingredient.</p>
<p>Your body makes its own version. More than 99 % of the calcium in your body is held in this mineral, in your bones and teeth.{c(1)}</p>
<figure class="g-fig"><img src="../../assets/photos/hydroxyapatite-in-teeth-and-bone.webp" width="1600" height="1040" loading="lazy" decoding="async" alt="Drawing of a tooth cut in half and a bone. Tooth enamel is about 97 % mineral, dentine about 70 % and bone up to 70 %, and that mineral is a natural form of hydroxyapatite.">
<figcaption>Share of mineral by weight. The rest is mostly protein and water. Enamel and dentine figures: Dorozhkin 2009.{c(2)}</figcaption></figure>"""),
        ("facts", "7 facts about hydroxyapatite", f"""
<ol>
<li><b>You carry about 3 kg of it.</b> An adult body holds roughly 1.2 to 1.4 kg of calcium,{c(1)} and pure hydroxyapatite is 40 % calcium. That works out to 3 to 3.5 kg.</li>
<li><b>Its name comes from a trick.</b> In 1786 the geologist Abraham Werner named apatite after the Greek word for &ldquo;deceive&rdquo;, because collectors kept mistaking it for more valuable gems.</li>
<li><b>It hardly dissolves in water.</b> About 0.3 mg dissolves in a litre,{c(2)} so one gram would need more than 3,000 litres. Acid is different: it dissolves hydroxyapatite, and that is how cavities start.</li>
<li><b>It has its own spot on the hardness scale.</b> Apatite is the reference mineral for 5 on the Mohs scale, which runs from talc at 1 to diamond at 10.</li>
<li><b>A space agency helped start the toothpaste.</b> A NASA scientist growing crystals for electronics saw a likeness to how bone mineral forms, and the idea was patented in 1972.{c(4)}</li>
<li><b>It helps make medicines.</b> Drug makers pass antibodies through columns packed with hydroxyapatite to remove clumps, DNA and viruses.{c(13)}</li>
<li><b>It may be in your best teacups.</b> The classic bone china recipe is half bone ash,{c(15)} and bone ash is mostly hydroxyapatite.</li>
</ol>"""),
        ("properties", "Properties of hydroxyapatite and why they matter", f"""
<div class="table-box fit"><table style="min-width:0"><thead><tr><th scope="col">Property</th><th scope="col">Value</th><th scope="col">What it means in a product</th></tr></thead><tbody>
<tr><th scope="row">Make-up</th><td>Calcium, phosphate and hydroxide</td><td>Close to tooth and bone mineral, so the body tolerates it well</td></tr>
<tr><th scope="row">Ca/P ratio</th><td>1.67 (molar)</td><td>A quick check that the powder really is hydroxyapatite</td></tr>
<tr><th scope="row">Solubility</th><td>About 0.0003 g per litre at 25 °C{c(2)}</td><td>Stays as solid particles in a paste or cream</td></tr>
<tr><th scope="row">In acid</th><td>Dissolves</td><td>Releases calcium and phosphate</td></tr>
<tr><th scope="row">Density</th><td>3.16 g/cm³{c(2)}</td><td>Settles in thin liquids unless the formula holds it up</td></tr>
<tr><th scope="row">Hardness</th><td>About 5 on the Mohs scale</td><td>Polishes gently; particle size and shape matter too</td></tr>
<tr><th scope="row">Surface</th><td>Attracts proteins, oils and some metals</td><td>Useful in purification, skincare and water treatment</td></tr>
<tr><th scope="row">Colour</th><td>White</td><td>Blends into white pastes, tablets and creams</td></tr>
</tbody></table></div>
<p>Want the chemistry? See <a href="../hydroxyapatite-formula/">the hydroxyapatite formula, molar mass and structure</a>.</p>"""),
        ("uses", "What is hydroxyapatite used for?", f"""
<p>One mineral, many jobs. The last column is our honest reading of how strong the proof is, because marketing often runs ahead of it.</p>
<div class="table-box fit"><table style="min-width:0"><thead><tr><th scope="col">Product</th><th scope="col">What it does there</th><th scope="col">How strong is the proof?</th></tr></thead><tbody>
<tr><th scope="row">Toothpaste</th><td>Settles on weakened enamel, helps with sensitivity</td><td>Good and growing; several human trials</td></tr>
<tr><th scope="row">Implants</th><td>Coats metal so bone bonds to it</td><td>Strong; patients followed for 20 years</td></tr>
<tr><th scope="row">Bone grafts</th><td>Gives new bone a frame to grow on</td><td>Strong; long surgical use</td></tr>
<tr><th scope="row">Medicine making</th><td>Purifies proteins and antibodies</td><td>Strong; used since 1956</td></tr>
<tr><th scope="row">Tablets</th><td>Adds calcium and phosphorus, works as a filler</td><td>Established use</td></tr>
<tr><th scope="row">Sunscreen</th><td>Scatters light alongside the main filters</td><td>Early; weak on its own</td></tr>
<tr><th scope="row">Skincare and make-up</th><td>Soaks up oil, smooths texture</td><td>Mostly patents, few studies</td></tr>
<tr><th scope="row">Water treatment</th><td>Traps fluoride and heavy metals</td><td>Good in the lab, limited at large scale</td></tr>
</tbody></table></div>
<h3>Toothpaste and tooth powder</h3>
<p>Every acidic drink or sugary snack pulls a little mineral out of your enamel. Saliva puts some back. Hydroxyapatite particles add to that repair by sticking to the weakened surface and supplying calcium and phosphate. They can also cover the tiny open channels that make teeth sensitive. If you make oral care products, read <a href="../hydroxyapatite-for-toothpaste/">what formulators check when buying hydroxyapatite for toothpaste</a>.</p>
<h3>Implants and bone repair</h3>
<p>Bone does not naturally bond to bare metal very well. Coat the metal with hydroxyapatite and bone grows right up to it. Surgeons in one study tracked 331 coated hip stems, and about 97 % had not needed replacing after up to 21 years.{c(11)} This work needs medical-grade material made under a device licence, which is not what we sell.</p>
<h3>Skincare, make-up and sunscreen</h3>
<p>Brands like it as a white mineral powder that takes up skin oil. In sunscreen, plain hydroxyapatite leaves gaps in UV protection, so it works as a helper and cannot replace the main filters. A 2021 review found dozens of patents for make-up and cleansers but almost no published tests behind them.{c(12)}</p>
<h3>Clean water</h3>
<p>Too much fluoride in groundwater is a real problem in parts of India, including Rajasthan. Hydroxyapatite can swap its OH group for fluoride, and it does so at the near-neutral pH of drinking water, where many other materials struggle.{c(14)}</p>"""),
        ("research", "What the research says about hydroxyapatite toothpaste", f"""
<p>This is the most studied everyday use, and the most argued about. We compare the two in full in <a href="../hydroxyapatite-vs-fluoride-toothpaste/">hydroxyapatite vs fluoride toothpaste</a>. In short, the results are promising, but the evidence is thinner than it is for fluoride.</p>
<ul>
<li><b>Adults, 18 months.</b> In a 2023 trial, 89.3 % of people using a 10 % hydroxyapatite paste had no new tooth decay, against 87.4 % with a 1,450 ppm fluoride paste. Statistically, hydroxyapatite was no worse.{c(5)}</li>
<li><b>All ages.</b> A 2026 review found three such trials, in children, teenagers and adults. All three reached the same result.{c(6)}</li>
<li><b>Whitening.</b> A 2023 review found a whitening effect, but rated the six human trials as preliminary.{c(8)}</li>
</ul>
<p><b>Read this before you quote those studies.</b> A company that sells hydroxyapatite toothpaste helped fund the adult trial, and some of its employees were authors on both the trial and the 2026 review.{c(5, 6)} That does not make the results wrong, but independent trials would make them stronger. The American Dental Association still gives its cavity-protection seal only to toothpastes with fluoride.{c(7)}</p>"""),
        ("myths", "6 hydroxyapatite myths, checked", f"""
<div class="myth"><h3>Myth: hydroxyapatite toothpaste regrows lost enamel</h3>
<p><b>Fact:</b> it can help repair enamel that has gone soft, at the very start of decay. It cannot rebuild a cavity or a chipped tooth. The cells that make enamel are gone once a tooth comes through, so a hole needs a dentist.</p></div>
<div class="myth"><h3>Myth: it is proven to be better than fluoride</h3>
<p><b>Fact:</b> the main trials show it doing about as well, not better.{c(5, 6)} Fluoride also has decades more evidence. If you get cavities easily, ask your dentist before you switch.</p></div>
<div class="myth"><h3>Myth: NASA invented hydroxyapatite toothpaste</h3>
<p><b>Fact:</b> NASA research led to a patent on growing crystals to repair teeth. A Japanese company, Sangi, bought the patent, changed the idea and launched the first toothpaste in 1980.{c(4)}</p></div>
<div class="myth"><h3>Myth: it always comes from animal bones</h3>
<p><b>Fact:</b> some of it does, and some comes from fish. Synthetic hydroxyapatite is made from minerals, with no animal material. If you need a vegan, halal or kosher product, ask your supplier for the source in writing.</p></div>
<div class="myth"><h3>Myth: nano hydroxyapatite is banned in Europe</h3>
<p><b>Fact:</b> it was under review for years. In 2025 the EU safety committee found rod-shaped, uncoated nano hydroxyapatite safe at up to 29.5 % in toothpaste and 10 % in mouthwash. Needle-shaped particles are not covered.{c(9)} Swallowed particles quickly dissolve in stomach acid into calcium and phosphate.{c(10)}</p></div>
<div class="myth"><h3>Myth: the powder is identical to your own bone</h3>
<p><b>Fact:</b> it is close, but not the same. Bone mineral has tinier crystals, contains carbonate and has very few OH groups.{c(3)} Synthetic powder is purer and more regular, which is what you want in a product.</p></div>"""),
        ("history", "A short history of hydroxyapatite", f"""
<dl class="g-dl g-years">
<dt>1786</dt><dd>Abraham Werner names the mineral apatite.</dd>
<dt>1926</dt><dd>X-rays show that bone contains an apatite-like crystal.{c(3)}</dd>
<dt>1956</dt><dd>Swedish chemists, led by Nobel laureate Arne Tiselius, use it to separate proteins.</dd>
<dt>1972</dt><dd>NASA&rsquo;s tooth-repair patent is granted.{c(4)}</dd>
<dt>1980</dt><dd>The first hydroxyapatite toothpaste goes on sale in Japan.{c(4)}</dd>
<dt>1985</dt><dd>Surgeons start using hip implants coated with it.</dd>
<dt>1993</dt><dd>Japan recognises it as an anti-cavity ingredient.{c(4)}</dd>
<dt>2025</dt><dd>The EU safety committee clears one type of nano hydroxyapatite for oral care.{c(9)}</dd>
</dl>"""),
        ("choose", "Micro or nano, and what to check before you buy", """
<p><b>Micro</b> grades have particles a few thousandths of a millimetre across. They suit tooth powder, polishing, tablets and many cosmetics. <b>Nano</b> grades are smaller than 0.0001 mm and closer in size to natural enamel crystals, but they have extra labelling and safety rules in some countries.</p>
<p>Whichever you choose, ask the supplier for:</p>
<ul>
<li>an XRD result, which shows how much of the powder is really hydroxyapatite</li>
<li>the Ca/P ratio, which should be close to 1.67</li>
<li>particle size, as a full distribution and not one number</li>
<li>lead, arsenic, cadmium and mercury results</li>
<li>microbial counts, if it goes in the mouth or on the skin</li>
<li>the source, synthetic or animal</li>
</ul>
<p>We make synthetic, animal-free hydroxyapatite in Jodhpur, India. The micro grade is available for samples now, and a rod-shaped nano grade is in development. See <a href="../../hydroxyapatite/#spec">our hydroxyapatite specification</a>.</p>"""),
    ],
    "faq": [
        ("What is hydroxyapatite in simple words?", "It is the white mineral that makes teeth and bones hard. It is made of calcium and phosphate, and it can also be made as a powder for use in products."),
        ("Is hydroxyapatite natural or synthetic?", "Both exist. Your body and some rocks contain natural forms. Most toothpaste and cosmetic brands use a synthetic powder because its purity and particle size can be controlled."),
        ("Is hydroxyapatite safe?", "It is close to the mineral already in your body and is widely used in oral care and medicine. Safety still depends on purity, particle shape and how it is used. Do not breathe in the dust, as with any fine powder."),
        ("Is hydroxyapatite the same as calcium?", "No. Calcium is one element inside it. Pure hydroxyapatite is about 40 % calcium by weight; the rest is phosphate and hydroxide."),
        ("Is hydroxyapatite the same as hyaluronic acid?", "No. Both are shortened to HA, but hyaluronic acid is a sugar-based molecule that holds water. Hydroxyapatite is a mineral."),
        ("How much hydroxyapatite is used in toothpaste?", "The 2023 adult trial used 10 %. Products vary, so the right level depends on your formula, your claims and the rules where you sell."),
    ],
    "after": ("sources", "Sources", _SOURCES + '<p class="g-note">This article is general information, not medical or dental advice.</p>'),
    "related": ["hydroxyapatite-vs-fluoride-toothpaste", "hydroxyapatite-formula"],
    "product": "hydroxyapatite",
}

"""Buyer guides: /guides/ and one page per article. Called from build.py with the build module."""
import datetime

UPDATED = "2026-12-10"

# Each guide: slug, title (h1), seo title, desc, lede, minutes, sections [(id, h2, html)], faq [(q, a)], related slugs
GUIDES = [
    {
        "slug": "hydrated-lime-vs-quicklime",
        "h1": "Hydrated lime vs quicklime (slaked lime vs quick lime): the difference",
        "seo": "Quicklime vs Slaked (Hydrated) Lime: The Difference",
        "answer": "Quicklime is calcium oxide (CaO), made by burning limestone. Slaked lime, also called hydrated lime or chuna, is calcium hydroxide (Ca(OH)<sub>2</sub>), made by adding water to quicklime. Quicklime is stronger per kilo but gets very hot with water and must be slaked first; hydrated lime is a dry powder ready to dose. Limestone itself is calcium carbonate (CaCO<sub>3</sub>), and lime water is a clear solution of calcium hydroxide in water.",
        "desc": "Quicklime (CaO) and hydrated lime (Ca(OH)2) do the same job in most processes. How they differ in strength, handling, safety and cost, and how to choose.",
        "lede": "Both are lime and both raise pH. The difference is what happens at your site: quicklime has to be slaked with water before most uses, and hydrated lime arrives ready to dose.",
        "min": 5,
        "sections": [
            ("what", "Two forms of the same stone", """
<p>Limestone (calcium carbonate, CaCO<sub>3</sub>) is burnt in a kiln at around 900 to 1,000 °C. Carbon dioxide is driven off and what is left is <b>quicklime</b>, calcium oxide (CaO), as hard white lumps.</p>
<p>When quicklime meets water it reacts strongly and gets very hot. The product is <b>hydrated lime</b>, calcium hydroxide (Ca(OH)<sub>2</sub>), also called slaked lime or chuna. A plant like ours does this in a hydrator with a measured dose of water, then mills and air-classifies the powder so it is dry and fine.</p>
<p class="reaction"><span>CaCO<sub>3</sub> → CaO + CO<sub>2</sub></span> <span>CaO + H<sub>2</sub>O → Ca(OH)<sub>2</sub> + heat</span></p>"""),
            ("strength", "Kilo for kilo, quicklime is stronger", """
<p>Quicklime has no water in it yet, so each kilo carries more calcium. One kilo of pure CaO turns into about 1.32 kg of Ca(OH)<sub>2</sub>. That means a tonne of quicklime does roughly the work of 1.3 tonnes of hydrated lime, and costs less to transport per unit of alkali.</p>
<p>That advantage only counts if you can slake it properly. Poor slaking leaves grit and unreacted lumps, which waste lime and block dosing lines.</p>"""),
            ("compare", "Side by side", """
<div class="table-box"><table style="min-width:0"><thead><tr><th scope="col"></th><th scope="col">Quicklime (CaO)</th><th scope="col">Hydrated lime (Ca(OH)<sub>2</sub>)</th></tr></thead><tbody>
<tr><th scope="row">Form</th><td>Lumps or ground powder</td><td>Fine dry powder</td></tr>
<tr><th scope="row">Before use</th><td>Usually slaked on site, needs a slaker and water</td><td>Dose dry or as a slurry straight away</td></tr>
<tr><th scope="row">Heat</th><td>Gets very hot with water</td><td>No heat on mixing</td></tr>
<tr><th scope="row">Storage</th><td>Picks up moisture and swells; keep sealed and dry</td><td>Keeps well in dry, covered storage</td></tr>
<tr><th scope="row">Alkali per tonne</th><td>Higher</td><td>About 24 % lower than pure quicklime</td></tr>
<tr><th scope="row">Best for</th><td>Large plants with a slaker: steel, big FGD units, sugar mills with lime kilns</td><td>Water and effluent plants, chemicals, construction, smaller and steady users</td></tr>
</tbody></table></div>"""),
            ("names", "Chuna, lime water, builders lime and hydraulic lime", """
<dl class="g-dl">
<dt>Chuna (चूना)</dt><dd>The everyday Indian name for slaked lime, Ca(OH)<sub>2</sub>. It is not CaCO<sub>3</sub>: calcium carbonate is limestone or chalk, the raw stone that lime is made from.</dd>
<dt>Lime water</dt><dd>A clear, saturated solution of calcium hydroxide in water. It is made from hydrated lime, not the same thing as quicklime.</dd>
<dt>Builders lime</dt><dd>Hydrated lime sold for mortar and plaster. It is the same chemical; grades for construction are usually 80 to 85 % Ca(OH)<sub>2</sub>.</dd>
<dt>Hydraulic lime</dt><dd>Lime burnt from limestone that contains clay. Besides hardening in air like hydrated lime, it sets by reacting with water, so it can harden in damp conditions. Pure hydrated lime is a non-hydraulic or air lime: it hardens only by slowly taking up CO<sub>2</sub> from air.</dd>
</dl>"""),
            ("choose", "How to choose", """
<ul>
<li><b>Buy hydrated lime</b> if you do not have a slaker, dose less than a few tonnes a day, or need a consistent fine powder (water treatment, chemicals, AAC blocks, plaster, ETPs).</li>
<li><b>Look at quicklime</b> if you use large tonnages every day, already run a slaker, and can manage the heat and safety risks.</li>
<li><b>Compare on cost per tonne of useful lime</b>, not per tonne delivered. Our <a href="../hydrated-lime-price-india/">price guide</a> shows how to do this.</li>
</ul>"""),
        ],
        "faq": [
            ("Is chuna calcium carbonate (CaCO3)?", "No. Chuna is slaked lime, calcium hydroxide, Ca(OH)2. Calcium carbonate, CaCO3, is limestone or chalk. Chuna slowly turns back into calcium carbonate when left open to air."),
            ("Is slaked lime the same as hydrated lime?", "Yes. Slaked lime, hydrated lime, calcium hydroxide and chuna (चूना) are names for the same material, Ca(OH)2."),
            ("Can I use hydrated lime where a process asks for quicklime?", "Usually yes, for neutralising, pH control and softening. Use about 1.32 kg of Ca(OH)2 for each kg of pure CaO, then adjust for the purity of both products. Processes that need the heat of slaking, or CaO itself, need quicklime."),
            ("Is hydrated lime safer to handle?", "It is safer because it does not heat up with water, but it is still alkaline. It irritates skin and can seriously damage eyes, so wear goggles, gloves and a dust mask."),
        ],
        "related": ["hydrated-lime-grades-explained", "hydrated-lime-price-india", "lime-dosage-calculator"],
    },
    {
        "slug": "hydrated-lime-grades-explained",
        "h1": "Hydrated lime grades explained: what 92, 90, 85 and 80 mean",
        "seo": "Hydrated Lime Grades 80 to 92 %: What They Mean and Which to Use",
        "desc": "What the percentage on a hydrated lime grade means, what makes up the rest, why fineness matters, and which grade suits water, sugar, steel, construction and more.",
        "lede": "The number on a grade is the share of calcium hydroxide in the powder. The rest is what you pay for but do not use, so it decides how much lime you dose and how much sludge you make.",
        "min": 6,
        "sections": [
            ("number", "What the number means", """
<p>A grade 90 hydrated lime contains at least 90 % calcium hydroxide, Ca(OH)<sub>2</sub>, by weight. This is the active part: the part that neutralises acid, raises pH and reacts in your process. It is measured in the lab as <b>available lime</b>, by titration.</p>
<p>Some suppliers quote the same thing as CaO. To convert, multiply the Ca(OH)<sub>2</sub> figure by 0.757. So 92 % Ca(OH)<sub>2</sub> is about 69.6 % CaO. A sheet that says “70 % CaO” for hydrated lime is not claiming more than one that says “92 % Ca(OH)<sub>2</sub>”; they are the same.</p>"""),
            ("rest", "What makes up the rest", """
<ul>
<li><b>Calcium carbonate</b>: limestone that did not burn fully in the kiln, or lime that took up CO<sub>2</sub> from air. It is inert in most uses.</li>
<li><b>Silica and acid insolubles</b>: sand and clay from the stone. They settle as sludge and wear pumps.</li>
<li><b>Magnesium, iron and aluminium oxides</b>: small amounts from the stone.</li>
<li><b>Moisture</b>: free water. Too much and the powder lumps and bridges in hoppers.</li>
</ul>"""),
            ("ours", "Our four grades", "__GRADE_TABLE__"),
            ("fine", "Why fineness matters", """
<p>Fineness is reported as the share passing a 200 mesh (75 µm) sieve. Finer lime dissolves and reacts faster, stays in suspension in a slurry, and feeds smoothly from a screw feeder. Coarse particles settle in tanks and come out with the sludge, still unreacted.</p>
<p>For drinking water, chemicals and sugar, fineness can matter as much as purity. For soil stabilisation or a steel plant, it matters less.</p>"""),
            ("which", "Which grade for which use", """
<p>A short rule: the more your product or water has to stay clean, the higher the grade. Where the lime is a bulk reagent and the residue does not matter, a lower grade is cheaper per tonne of work done.</p>
<ul>
<li><b>92</b>: drinking water, chemicals, ceramics and glass, sugar refining.</li>
<li><b>90 and 85</b>: effluent treatment, sugar mills, flue gas scrubbing, mining.</li>
<li><b>80</b>: construction, soil, steel, agriculture, tanneries.</li>
</ul>
<p>Our <a href="../../industries/#picker">grade picker</a> gives a starting grade for eleven industries. Always confirm with a sample in your own process.</p>"""),
        ],
        "faq": [
            ("Is a higher grade always better?", "No. A higher grade gives less residue and needs a smaller dose, but costs more per tonne. Compare the cost per tonne of Ca(OH)2 you actually get, and check whether the residue matters in your process."),
            ("What is the difference between Ca(OH)2 % and CaO %?", "They describe the same lime in two ways. CaO % equals Ca(OH)2 % multiplied by 0.757."),
            ("How is the grade tested?", "Available lime is measured by titration. In India the methods are set out in IS 1514, Methods of sampling and test for quicklime and hydrated lime. Every lot we ship has a Certificate of Analysis with these results."),
        ],
        "related": ["reading-a-hydrated-lime-coa", "hydrated-lime-price-india", "hydrated-lime-vs-quicklime"],
    },
    {
        "slug": "hydrated-lime-price-india",
        "h1": "Hydrated lime price per ton in India: what decides it",
        "seo": "Hydrated Lime Price per Ton in India: What Decides It",
        "answer": "There is no single rate: the price per ton of hydrated lime in India depends mainly on grade (80 to 92 % Ca(OH)<sub>2</sub>), fuel cost at the kiln, packing, order size and road freight to your site, with GST added on top. Compare quotes on the price per ton of actual Ca(OH)<sub>2</sub>, not per ton delivered. Send your grade, quantity and city for a same-day quote.",
        "desc": "Why hydrated lime prices per tonne vary in India: grade, fuel, packing, quantity, freight from Jodhpur, GST and terms. How to compare quotes fairly, with a worked example.",
        "lede": "Two quotes per tonne can look very different and cost you the same, or look the same and cost you very differently. Here is what moves the price, and how to compare quotes fairly.",
        "min": 6,
        "sections": [
            ("factors", "What moves the price", """
<ul>
<li><b>Grade.</b> Higher Ca(OH)<sub>2</sub> needs better stone and tighter burning, so it costs more.</li>
<li><b>Fuel.</b> Burning limestone is the biggest cost in making lime. When coal or petcoke prices rise, lime prices follow.</li>
<li><b>Packing.</b> 25 to 40 kg bags, 900 kg jumbo bags, and whether bags are palletised. Smaller bags cost more per tonne to fill and handle.</li>
<li><b>Quantity.</b> A full truck load is priced better than a part load, and a monthly contract better than a one-off order.</li>
<li><b>Freight.</b> Road freight from Jodhpur to your site is often a large share of the delivered price, especially for distant states.</li>
<li><b>Price basis.</b> Ex-works (you collect), delivered to site, or for export FOB, CFR or CIF.</li>
<li><b>Payment terms.</b> Advance payment is usually quoted lower than credit.</li>
<li><b>GST.</b> Hydrated lime falls under HSN 2522. GST is charged on top of the basic price, so check whether a quote is with or without it.</li>
</ul>"""),
            ("compare", "Compare on cost of useful lime", """
<p>What you use is the calcium hydroxide, not the whole tonne. Divide the delivered price by the grade to get the price per tonne of Ca(OH)<sub>2</sub>.</p>
<div class="g-example"><p><b>Worked example.</b> Suppose grade 85 is quoted 10 % below grade 92.</p>
<p>Grade 92: 100 ÷ 0.92 = <b>108.7</b> per tonne of Ca(OH)<sub>2</sub>.<br>Grade 85: 90 ÷ 0.85 = <b>105.9</b> per tonne of Ca(OH)<sub>2</sub>.</p>
<p>Grade 85 is still about 3 % cheaper for the work done. If it were only 5 % cheaper, grade 92 would win. Remember the extra sludge from the lower grade too.</p></div>
<p>Do the same check between suppliers: a cheaper quote at a lower real purity can cost more per tonne of work. <a href="../../hydrated-lime/#compare">Put your two quotes on the scale</a>.</p>"""),
            ("ask", "What to ask for in a quote", """
<ul>
<li>Grade with a specification sheet and a recent Certificate of Analysis</li>
<li>Packing, bag type and pallets</li>
<li>Price basis and the delivery point</li>
<li>Minimum order and lead time</li>
<li>Payment terms, and whether GST and freight are included</li>
<li>A sample to test before the first order</li>
</ul>"""),
        ],
        "faq": [
            ("Why don't you publish a price list?", "Because grade, packing, freight and fuel move the price, a list would be wrong for most buyers. Send your grade, quantity and city and we quote the same day."),
            ("Is jumbo bag packing cheaper?", "Usually yes per tonne, because filling and handling cost less. You need a forklift or crane to unload 900 kg bags."),
            ("Do you sell to small buyers?", "Yes. Start with a sample, then a trial lot. Ask us for the smallest quantity that makes sense for your city."),
        ],
        "related": ["hydrated-lime-grades-explained", "hydrated-lime-vs-quicklime", "storing-hydrated-lime"],
    },
    {
        "slug": "lime-dosage-calculator",
        "h1": "How much hydrated lime to neutralise acid: calculator",
        "seo": "Lime Dosage Calculator: Hydrated Lime to Neutralise Acid",
        "desc": "Work out how much hydrated lime you need to neutralise sulphuric, hydrochloric or nitric acid, or effluent acidity, adjusted for lime grade. Free calculator with the chemistry shown.",
        "lede": "A starting estimate for neutralising acid or acidic effluent, adjusted for the grade you buy. Use it to size an order or a trial, then confirm with a jar test.",
        "min": 4,
        "sections": [
            ("calc", "Calculator", "__CALC__"),
            ("chem", "The chemistry behind it", """
<p>Each acid reacts with calcium hydroxide in a fixed ratio. Per kilo of pure acid, you need:</p>
<div class="table-box"><table style="min-width:0"><thead><tr><th scope="col">Acid</th><th scope="col">Reaction</th><th scope="col">kg Ca(OH)<sub>2</sub> per kg acid</th></tr></thead><tbody>
<tr><th scope="row">Sulphuric</th><td>Ca(OH)<sub>2</sub> + H<sub>2</sub>SO<sub>4</sub> → CaSO<sub>4</sub> + 2 H<sub>2</sub>O</td><td class="num">0.755</td></tr>
<tr><th scope="row">Hydrochloric</th><td>Ca(OH)<sub>2</sub> + 2 HCl → CaCl<sub>2</sub> + 2 H<sub>2</sub>O</td><td class="num">1.016</td></tr>
<tr><th scope="row">Nitric</th><td>Ca(OH)<sub>2</sub> + 2 HNO<sub>3</sub> → Ca(NO<sub>3</sub>)<sub>2</sub> + 2 H<sub>2</sub>O</td><td class="num">0.588</td></tr>
<tr><th scope="row">Acidity as CaCO<sub>3</sub></th><td>per kg of acidity expressed as CaCO<sub>3</sub></td><td class="num">0.740</td></tr>
</tbody></table></div>
<p>The calculator divides by the grade: at grade 90, only 90 % of each kilo is Ca(OH)<sub>2</sub>.</p>"""),
            ("real", "Why real doses run higher", """
<ul>
<li>Dissolved metals (iron, zinc, copper) also take up lime as they precipitate.</li>
<li>Dissolved CO<sub>2</sub> and buffers in effluent consume lime before the pH moves.</li>
<li>Lime that is coarse, lumpy or not mixed well does not fully react.</li>
<li>Sulphuric acid forms gypsum, which can coat lime particles and slow the reaction.</li>
</ul>
<p>Treat the result as a starting point. A jar test on your own effluent, with a sample of the grade you plan to buy, gives the real dose. We send samples for exactly this.</p>"""),
        ],
        "faq": [
            ("How do I run a jar test?", "Take a litre of your effluent, add a weighed amount of lime as a 10 % slurry while stirring, wait 10 to 15 minutes and read the pH. Repeat with different amounts until you reach your target pH, then scale up by your flow."),
            ("Which grade is best for effluent?", "Grade 90 is a common start; grade 85 where cost per tonne decides. If sludge volume or disposal cost is high, the higher grade often pays for itself."),
        ],
        "related": ["hydrated-lime-grades-explained", "reading-a-hydrated-lime-coa", "storing-hydrated-lime"],
    },
    {
        "slug": "reading-a-hydrated-lime-coa",
        "h1": "How to read a hydrated lime Certificate of Analysis",
        "seo": "Hydrated Lime Certificate of Analysis (CoA): How to Read It",
        "desc": "What each line on a hydrated lime CoA means: available Ca(OH)2, CaO, moisture, acid insolubles and fineness. Plus three quick checks you can do at your gate.",
        "lede": "A Certificate of Analysis tells you what is in the lot you received. Knowing what each line means helps you accept good lots quickly and catch a bad one before it reaches your process.",
        "min": 5,
        "sections": [
            ("lines", "Line by line", """
<dl class="g-dl">
<dt>Lot or batch number, date</dt><dd>Links the certificate to the bags in front of you. Check it matches the bag marking.</dd>
<dt>Available lime, Ca(OH)<sub>2</sub> %</dt><dd>The active calcium hydroxide, by titration. This is the grade. It should be at or above the grade on your order.</dd>
<dt>CaO equivalent %</dt><dd>The same result expressed as calcium oxide: Ca(OH)<sub>2</sub> % × 0.757.</dd>
<dt>Moisture %</dt><dd>Free water, by loss on drying. Low moisture means free-flowing powder that will not lump in your hopper.</dd>
<dt>Acid insoluble %</dt><dd>Mostly silica and clay. This becomes residue and sludge. Lower is cleaner.</dd>
<dt>Passing 200 mesh %</dt><dd>Fineness: the share smaller than 75 µm. Higher means faster reaction and smoother dosing.</dd>
<dt>Magnesium, iron, others</dt><dd>Reported when your use needs them, for example in glass, ceramics or chemicals.</dd>
</dl>"""),
            ("method", "How the tests are done", """
<p>In India, sampling and test methods for lime are set out in IS 1514, Methods of sampling and test for quicklime and hydrated lime. Available lime is usually measured by the sugar method: lime dissolves in a sugar solution and is titrated with acid. Our plant lab runs these tests on every lot before it leaves.</p>"""),
            ("gate", "Three checks at your gate", """
<ul>
<li><b>Feel and look.</b> It should be a white, dry, free-flowing powder. Hard lumps mean it has taken up moisture or air.</li>
<li><b>Sieve it.</b> Shake 100 g through a kitchen-fine sieve. A lot of grit left on top means poor fineness.</li>
<li><b>Vinegar test.</b> Drop a spoon of powder into vinegar. Strong fizzing means carbonate: the lime has aged or was underburnt.</li>
</ul>
<p>These do not replace a lab test, but they catch a bad lot in two minutes.</p>"""),
        ],
        "faq": [
            ("Should every lot come with a CoA?", "Yes. Ask for a CoA per lot, not a single sheet for the year. Ours ships with every dispatch."),
            ("What if my own test gives a lower result?", "Keep a sealed sample, note the lot number and tell the supplier. Lime that has been stored open will test lower over time because it absorbs CO2 from air."),
        ],
        "related": ["hydrated-lime-grades-explained", "storing-hydrated-lime", "lime-dosage-calculator"],
    },
    {
        "slug": "storing-hydrated-lime",
        "h1": "Does hydrated lime go off? Shelf life, storage and safe handling",
        "seo": "Does Hydrated Lime Go Off? Shelf Life and Storage",
        "desc": "Hydrated lime has no expiry date, but it slowly turns back into limestone in air and damp. How long it keeps, how to store bags and jumbo bags, and how to handle it safely.",
        "answer": "Not quickly, but yes over time. Hydrated lime has no expiry date. Exposed to air and moisture it slowly absorbs carbon dioxide and turns back into calcium carbonate, so it loses strength and forms hard lumps. Kept dry in closed bags, off the floor and under a roof, it keeps its quality for several months. Test older or exposed stock before use.",
        "lede": "Hydrated lime keeps well when it is dry and sealed. Left open, it slowly turns back into limestone. Here is how to keep its strength and keep your team safe.",
        "min": 4,
        "sections": [
            ("why", "Why lime loses strength", """
<p>Calcium hydroxide reacts with carbon dioxide in air and turns back into calcium carbonate. Moisture speeds this up. A torn bag left in a damp shed can lose a noticeable part of its available lime over weeks, and the powder forms hard lumps.</p>"""),
            ("store", "How to store it", """
<ul>
<li>Keep it under a roof, off the ground on pallets, away from walls that sweat.</li>
<li>Keep bags closed. Reseal or use part bags first.</li>
<li>Stack evenly and not too high, so bottom bags do not burst.</li>
<li>Use first in, first out. Mark the arrival date on each lot.</li>
<li>Keep it away from acids and from aluminium powder.</li>
</ul>
<p>Stored like this, hydrated lime typically keeps its quality for several months. If a lot is old or has been exposed, test it before use.</p>"""),
            ("safe", "Safety for workers", """
<p>Hydrated lime is strongly alkaline. It irritates skin and the airways, and it can cause serious eye damage.</p>
<ul>
<li>Wear tight safety goggles, gloves and a dust mask when emptying bags.</li>
<li>Keep an eye-wash bottle or clean water near the dosing point.</li>
<li>If lime gets in the eyes, rinse with plenty of clean water for at least 15 minutes and see a doctor.</li>
<li>Wash skin with water; do not rub dry powder into sweat.</li>
</ul>
<p>Ask us for the Safety Data Sheet for your grade.</p>"""),
        ],
        "faq": [
            ("Does hydrated lime go off?", "It does not expire, but it slowly reacts with carbon dioxide in air and turns back into calcium carbonate, especially when damp. Lumps and fizzing in vinegar are signs it has aged. Dry, closed storage slows this to a crawl."),
            ("What is the shelf life of hydrated lime?", "There is no fixed expiry. In dry, closed storage it keeps for months. Exposure to air and damp lowers the available lime over time, so test older stock."),
            ("Can lime bags be stored outside under a tarpaulin?", "Only for a short time. Ground damp and condensation under a tarpaulin cause lumps. A covered shed and pallets are much better."),
        ],
        "related": ["reading-a-hydrated-lime-coa", "hydrated-lime-price-india", "hydrated-lime-vs-quicklime"],
    },
    {
        "slug": "calcium-hydroxide-uses",
        "h1": "Calcium hydroxide uses: where hydrated lime goes and which grade",
        "seo": "Calcium Hydroxide: Uses in Industry and the Grade for Each",
        "answer": "Calcium hydroxide, Ca(OH)<sub>2</sub>, also called hydrated lime, slaked lime or chuna, is a white alkaline powder (CAS 1305-62-0, molar mass 74.09 g/mol). It is made by adding water to quicklime. Industry uses it mainly to neutralise acids, raise pH, soften water, remove sulphur dioxide from flue gas, clarify sugar juice and make mortar and plaster.",
        "desc": "Calcium hydroxide (hydrated lime) uses across water treatment, effluent, sugar, chemicals, flue gas, construction, steel, leather, agriculture and mining, with the usual grade for each.",
        "lede": "Calcium hydroxide, Ca(OH)<sub>2</sub>, is one of the most widely used industrial chemicals. It is cheap, strongly alkaline and supplies calcium, so it neutralises acids, softens water, precipitates metals and binds materials.",
        "min": 5,
        "sections": [
            ("why", "Why so many industries use it", """
<ul>
<li><b>It is a strong base.</b> It raises pH and neutralises acids at low cost.</li>
<li><b>It supplies calcium.</b> Calcium precipitates phosphate, fluoride and sulphate, and forms the binding minerals in mortar and plaster.</li>
<li><b>It precipitates metals.</b> At high pH, iron, zinc, copper and many other metals come out of solution as hydroxides.</li>
<li><b>It reacts with CO<sub>2</sub> and SO<sub>2</sub>.</b> That is how it softens water and scrubs flue gas.</li>
</ul>"""),
            ("uses", "Uses by industry, with the usual grade", """
<div class="table-box"><table style="min-width:0"><thead><tr><th scope="col">Industry</th><th scope="col">What the lime does</th><th scope="col">Usual grade</th></tr></thead><tbody>
<tr><th scope="row"><a href="../../industries/water-treatment/">Drinking water</a></th><td>pH correction, softening, coagulation aid</td><td class="num">92</td></tr>
<tr><th scope="row"><a href="../../industries/effluent-treatment/">Effluent treatment</a></th><td>Neutralising acid, precipitating metals and fluoride</td><td class="num">90, 85</td></tr>
<tr><th scope="row"><a href="../../industries/sugar/">Sugar</a></th><td>Clarifying cane juice by liming</td><td class="num">90, 92</td></tr>
<tr><th scope="row"><a href="../../industries/chemicals/">Chemicals</a></th><td>Raw material for calcium salts, causticising, bleaching powder</td><td class="num">92, 90</td></tr>
<tr><th scope="row"><a href="../../industries/ceramics-glass/">Ceramics and glass</a></th><td>Source of calcium oxide in batches</td><td class="num">92</td></tr>
<tr><th scope="row"><a href="../../industries/flue-gas/">Flue gas treatment</a></th><td>Removing SO<sub>2</sub> and HCl from exhaust gas</td><td class="num">85, 90</td></tr>
<tr><th scope="row"><a href="../../industries/construction/">Construction</a></th><td>Lime plaster, mortar, putty, soil stabilisation</td><td class="num">80, 85</td></tr>
<tr><th scope="row"><a href="../../industries/steel/">Steel</a></th><td>Flux, slag conditioning, pickling acid neutralisation</td><td class="num">80, 85</td></tr>
<tr><th scope="row"><a href="../../industries/paper-leather/">Leather and paper</a></th><td>Unhairing hides, causticising</td><td class="num">85, 80</td></tr>
<tr><th scope="row"><a href="../../industries/agriculture/">Agriculture</a></th><td>Correcting acidic soil, shed hygiene</td><td class="num">80, 85</td></tr>
<tr><th scope="row"><a href="../../industries/mining/">Mining</a></th><td>pH control in flotation and leaching, acid mine water</td><td class="num">85, 90</td></tr>
</tbody></table></div>
<p>The grade is a starting point. The <a href="../hydrated-lime-grades-explained/">grades guide</a> explains what each number means, and a sample in your own process gives the final answer.</p>"""),
            ("not", "Where it is not the right choice", """
<ul>
<li><b>Food and pharmaceutical use</b> needs food-grade or pharmacopoeia-grade calcium hydroxide made and certified for that purpose. Industrial grades are not.</li>
<li><b>Processes that need the heat of slaking</b> use quicklime instead. See <a href="../hydrated-lime-vs-quicklime/">hydrated lime vs quicklime</a>.</li>
</ul>"""),
        ],
        "faq": [
            ("Is calcium hydroxide the same as hydrated lime?", "Yes. Calcium hydroxide, hydrated lime, slaked lime and chuna are names for the same chemical, Ca(OH)2."),
            ("What is the most common industrial use of calcium hydroxide?", "Water and wastewater treatment, construction and steel are among the largest users. In water and effluent plants it raises pH, neutralises acid and precipitates metals."),
            ("Which grade should I buy?", "Grade 92 for drinking water, chemicals and glass; 90 or 85 for effluent, sugar and flue gas; 80 for construction, steel and soil. Ask for a sample to confirm in your process."),
        ],
        "related": ["hydrated-lime-grades-explained", "hydrated-lime-vs-quicklime", "lime-dosage-calculator"],
    },
    {
        "slug": "lime-in-sugar-industry",
        "h1": "Lime in the sugar industry: what it does and which grade to use",
        "seo": "Lime in Sugar Industry: Juice Clarification and Grade",
        "desc": "How sugar mills use lime to clarify cane juice by defecation and double sulphitation, what milk of lime needs from hydrated lime, and how lime quality affects scale, mud and sugar colour.",
        "answer": "Sugar mills add lime, as milk of lime, to raw cane juice to raise its pH to near neutral. The lime neutralises the juice's natural acids and forms calcium salts that settle out with mud, fibre and colour, leaving clear juice. In Indian plantation white sugar mills this is usually done together with sulphur dioxide (sulphitation). Mills use high-purity, low-silica lime, usually grade 90 or 92.",
        "lede": "Liming is the first chemical step after the mill. Good lime gives clear juice, less scale in the evaporators and whiter sugar; poor lime adds grit, mud and scale.",
        "min": 5,
        "sections": [
            ("why", "Why juice needs lime", """
<p>Fresh cane juice is acidic and cloudy. It carries fine fibre, soil, waxes, proteins, gums and colour. Left acidic and hot, sucrose slowly breaks down (inversion) and is lost.</p>
<p>Adding lime does three things at once: it brings the pH up to near neutral, which protects the sucrose; it reacts with the phosphate already in the juice to form calcium phosphate, which traps impurities as it settles; and the calcium helps fine particles flock together into mud that the clarifier can remove.</p>"""),
            ("methods", "Defecation and double sulphitation", """
<dl class="g-dl">
<dt>Defecation</dt><dd>Lime only. Juice is limed, heated and settled in a clarifier. This is the usual route for raw sugar and for jaggery-style products.</dd>
<dt>Double sulphitation</dt><dd>Lime and sulphur dioxide. Juice is limed and sulphited, then heated and settled; syrup is sulphited again later. The calcium sulphite that forms carries more colour out, giving the plantation white sugar most Indian mills make.</dd>
<dt>Carbonation</dt><dd>Lime and carbon dioxide, used by a few mills and refineries. It uses much more lime, as the calcium carbonate formed does the cleaning.</dd>
</dl>
<p>In every method the lime is fed as milk of lime: hydrated lime mixed with water to a set density and kept stirred.</p>"""),
            ("quality", "What a sugar mill should ask of its lime", """
<ul>
<li><b>High available lime.</b> More Ca(OH)<sub>2</sub> per bag means a steadier dose and less inert solids in the mud. Grade 90 or 92 is the usual choice.</li>
<li><b>Low silica and acid insolubles.</b> Silica dissolves at high temperature and forms hard scale in evaporators that is costly to remove. Grit also wears pumps and the milk of lime system.</li>
<li><b>Low magnesium.</b> Magnesium adds to evaporator scale.</li>
<li><b>Fine and consistent.</b> Fine lime slakes into a smooth milk of lime that stays suspended and doses evenly, so juice pH does not swing.</li>
<li><b>Dry and fresh.</b> Old or damp lime has partly turned back into carbonate and dissolves poorly. See <a href="../storing-hydrated-lime/">storing hydrated lime</a>.</li>
</ul>"""),
            ("buy", "Buying for a crushing season", """
<p>Mills crush for a few months a year, so most buy lime in a season contract. Agree the grade and a specification on a sample before the season, ask for a Certificate of Analysis with each lot, and plan deliveries so stock does not sit in the godown for months. Our <a href="../../industries/sugar/">sugar industry page</a> has the grades we supply to mills.</p>"""),
        ],
        "faq": [
            ("Why is lime added to sugarcane juice?", "To neutralise the juice's acids so sucrose is not lost, and to form calcium salts that settle out with mud, fibre and colour, leaving clear juice."),
            ("Which grade of hydrated lime is used in sugar mills?", "Usually grade 90 or 92, with low silica, because silica forms scale in the evaporators."),
            ("What is milk of lime?", "A suspension of hydrated lime in water, made up to a set density and kept stirred, so lime can be pumped and dosed evenly into juice."),
        ],
        "related": ["hydrated-lime-grades-explained", "reading-a-hydrated-lime-coa", "storing-hydrated-lime"],
    },
    {
        "slug": "hydroxyapatite-formula",
        "h1": "Hydroxyapatite formula, structure and properties",
        "seo": "Hydroxyapatite Formula Ca10(PO4)6(OH)2: Structure, Properties",
        "desc": "The chemical formula of hydroxyapatite, Ca10(PO4)6(OH)2 or Ca5(PO4)3(OH), with its molar mass, Ca/P ratio, crystal structure, key properties and how it is made.",
        "answer": "The chemical formula of hydroxyapatite is Ca<sub>10</sub>(PO<sub>4</sub>)<sub>6</sub>(OH)<sub>2</sub>, often written Ca<sub>5</sub>(PO<sub>4</sub>)<sub>3</sub>(OH) for half the unit cell. Its molar mass is 1004.6 g/mol for the full formula (502.3 g/mol for the half formula), its calcium to phosphorus molar ratio is 1.67, and its CAS number is 1306-06-5.",
        "lede": "Hydroxyapatite is the calcium phosphate mineral that makes up most of tooth enamel and much of bone. Here is what its formula means and the properties that matter when you buy it.",
        "min": 4,
        "sections": [
            ("formula", "Reading the formula", """
<ul>
<li><b>Ca<sub>10</sub></b>: ten calcium ions</li>
<li><b>(PO<sub>4</sub>)<sub>6</sub></b>: six phosphate groups</li>
<li><b>(OH)<sub>2</sub></b>: two hydroxide groups, which give hydroxyapatite its name</li>
</ul>
<p>Ten calcium to six phosphorus gives the Ca/P molar ratio of 10 ÷ 6 = 1.67. A measured ratio close to 1.67 is one sign that a powder is pure hydroxyapatite rather than a mix with other calcium phosphates.</p>
<p>The apatite family shares this pattern. Swap the hydroxide for fluoride and you get fluorapatite, Ca<sub>10</sub>(PO<sub>4</sub>)<sub>6</sub>F<sub>2</sub>; in enamel and bone, some phosphate is replaced by carbonate.</p>"""),
            ("props", "Key properties", """
<div class="table-box"><table style="min-width:0"><tbody>
<tr><th scope="row">Formula</th><td>Ca<sub>10</sub>(PO<sub>4</sub>)<sub>6</sub>(OH)<sub>2</sub></td></tr>
<tr><th scope="row">Molar mass</th><td class="num">1004.6 g/mol</td></tr>
<tr><th scope="row">Ca/P molar ratio</th><td class="num">1.67</td></tr>
<tr><th scope="row">CAS number</th><td class="num">1306-06-5</td></tr>
<tr><th scope="row">Crystal system</th><td>Hexagonal</td></tr>
<tr><th scope="row">Appearance</th><td>White powder</td></tr>
<tr><th scope="row">Solubility in water</th><td>Practically insoluble; dissolves in acids</td></tr>
<tr><th scope="row">Other names</th><td>Hydroxylapatite, HAp, HA, calcium hydroxyapatite</td></tr>
</tbody></table></div>"""),
            ("made", "How synthetic hydroxyapatite is made", """
<p>Commercial hydroxyapatite is made synthetically, by wet chemistry under tightly controlled conditions. The conditions decide the crystal size and purity, and phase purity is checked by X-ray diffraction (XRD). See our <a href="../../hydroxyapatite/#spec">specification</a> for what we test on every lot.</p>"""),
            ("uses", "Where it is used", """
<ul>
<li>Toothpaste and tooth powder, as a polishing and remineralising ingredient. See <a href="../hydroxyapatite-for-toothpaste/">hydroxyapatite for toothpaste</a>.</li>
<li>Tablets and supplements, as a source of calcium and phosphorus</li>
<li>Cosmetics and personal care</li>
<li>Laboratory research and chromatography</li>
<li>Medical implants and bone grafts, which need medical-grade material made under a device licence</li>
</ul>"""),
        ],
        "faq": [
            ("What is the chemical formula of hydroxyapatite?", "Ca10(PO4)6(OH)2, also written Ca5(PO4)3(OH) for half the unit cell."),
            ("What is the molar mass of hydroxyapatite?", "1004.6 g/mol for Ca10(PO4)6(OH)2, or 502.3 g/mol for Ca5(PO4)3(OH)."),
            ("Why is the Ca/P ratio of hydroxyapatite 1.67?", "Its formula has ten calcium ions for six phosphate groups, and 10 divided by 6 is 1.67."),
            ("Is hydroxyapatite the same as calcium phosphate?", "It is one kind of calcium phosphate. Others include tricalcium phosphate and dicalcium phosphate, which have different formulas and Ca/P ratios."),
        ],
        "related": ["what-is-hydroxyapatite", "hydroxyapatite-for-toothpaste"],
        "product": "hydroxyapatite",
    },
    {
        "slug": "hydroxyapatite-for-toothpaste",
        "h1": "Hydroxyapatite for toothpaste: what formulators check",
        "seo": "Hydroxyapatite for Toothpaste: Micro vs Nano, Specs to Check",
        "desc": "A buyer's guide to hydroxyapatite for oral care: micro vs nano, Ca/P ratio, phase purity, heavy metals, microbiology, source, and the 2025 EU safety opinion on nano HAP.",
        "lede": "Hydroxyapatite is the mineral that makes up most of tooth enamel. If you are adding it to toothpaste or tooth powder, these are the specifications that decide whether a supply works for you.",
        "min": 6,
        "sections": [
            ("what", "What hydroxyapatite is", """
<p>Hydroxyapatite (HAP), Ca<sub>10</sub>(PO<sub>4</sub>)<sub>6</sub>(OH)<sub>2</sub>, is a calcium phosphate. Synthetic HAP for oral care is made under tightly controlled conditions so the right crystal forms. In toothpaste it is used as a mild polishing agent and is studied as a remineralising ingredient, including as a fluoride-free option.</p>"""),
            ("specs", "Specifications to check", """
<dl class="g-dl">
<dt>Phase purity (XRD)</dt><dd>How much of the powder is actually hydroxyapatite and not other calcium phosphates such as β-TCP. Ask for an X-ray diffraction result.</dd>
<dt>Ca/P molar ratio</dt><dd>Pure HAP is 1.67. A value close to this supports phase purity.</dd>
<dt>Particle size</dt><dd>Micro grades (a few µm) and nano grades (under 100 nm) behave and are regulated differently. Ask for the full size distribution, not just one figure.</dd>
<dt>Heavy metals and fluoride</dt><dd>Lead, arsenic, cadmium and mercury limits matter for anything that goes in the mouth.</dd>
<dt>Microbiology</dt><dd>Total plate count, yeast and mould, and absence of pathogens.</dd>
<dt>Source</dt><dd>Synthetic and animal-free, or derived from bone or fish. This matters for vegan, halal and kosher claims.</dd>
</dl>"""),
            ("nano", "Micro or nano?", """
<p>Nano HAP is used for its small, enamel-like crystals. In the EU, nanomaterials in cosmetics face extra rules and must be labelled as nano. In June 2025 the EU Scientific Committee on Consumer Safety concluded that one specific type of nano HAP is safe in toothpaste up to 29.5 % and in mouthwash up to 10 %: rod-shaped particles within set length-to-width limits, without coating. Other nano types need their own assessment.</p>
<p>Micro HAP avoids most nano questions and suits tooth powders, polishing and many toothpaste formulas. Which you need depends on your product claims and the markets you sell in, so check with your regulatory adviser.</p>"""),
            ("ours", "Our hydroxyapatite", """
<p>We make synthetic, animal-free hydroxyapatite in our own plant in Jodhpur. The micro grade (D50 3 to 8 µm) is available for samples now, and a rod-shaped nano grade is in development. See the <a href="../../hydroxyapatite/#spec">full specification</a>.</p>"""),
        ],
        "faq": [
            ("Is synthetic hydroxyapatite vegan?", "Synthetic HAP is made from mineral raw materials and uses no animal material. Ours is made this way."),
            ("Can hydroxyapatite replace fluoride?", "It is studied and sold as a fluoride-free remineralising ingredient. Whether a product can claim to replace fluoride depends on its own clinical evidence and the rules in your market."),
            ("What sample size can I get?", "We send 250 g of the micro grade with its Certificate of Analysis."),
        ],
        "related": ["hydroxyapatite-vs-fluoride-toothpaste", "what-is-hydroxyapatite"],
        "product": "hydroxyapatite",
    },
]

from guide_hap import GUIDE as _HAP
from guide_hap_vs import GUIDE as _HVF
GUIDES.insert(next(i for i, g in enumerate(GUIDES) if g["slug"] == "hydroxyapatite-formula"), _HAP)
GUIDES.insert(GUIDES.index(_HAP) + 1, _HVF)

BY_SLUG = {g["slug"]: g for g in GUIDES}


def _calc():
    return """<form class="g-calc" id="gcalc" onsubmit="return false">
<div class="field"><label for="gc-kind">What are you neutralising?</label><select id="gc-kind">
<option value="0.755">Sulphuric acid (H₂SO₄)</option><option value="1.016">Hydrochloric acid (HCl)</option>
<option value="0.588">Nitric acid (HNO₃)</option><option value="acid">Effluent acidity, mg/L as CaCO₃</option></select></div>
<div class="field gc-a"><label for="gc-amt">Pure acid per day, kg</label><input id="gc-amt" type="number" min="0" step="any" inputmode="decimal" value="100"></div>
<div class="field gc-a"><label for="gc-conc">Acid strength, %</label><input id="gc-conc" type="number" min="0" max="100" step="any" inputmode="decimal" value="98"></div>
<div class="field gc-b" hidden><label for="gc-acy">Acidity, mg/L as CaCO₃</label><input id="gc-acy" type="number" min="0" step="any" inputmode="decimal" value="500"></div>
<div class="field gc-b" hidden><label for="gc-flow">Flow, m³ per day</label><input id="gc-flow" type="number" min="0" step="any" inputmode="decimal" value="200"></div>
<fieldset><legend>Lime grade</legend><div class="qchips">""" + "".join(
        f'<label class="qchip"><input type="radio" name="gc-g" value="{g}"{" checked" if g == "90" else ""}><span>{g}</span></label>' for g in ["92", "90", "85", "80"]) + """</div></fieldset>
<output class="gc-out" for="gc-amt gc-conc gc-acy gc-flow" aria-live="polite"><span class="gc-num" id="gc-res">–</span><span id="gc-sub">kg hydrated lime per day, theoretical</span><span id="gc-month"></span></output>
<a class="btn btn-wa" id="gc-wa" href="#">Ask for a sample for a jar test</a>
</form>
<script>
(function(){var f=document.getElementById("gcalc");if(!f)return;var $=function(i){return document.getElementById(i)};
function n(i){var v=parseFloat($(i).value);return isFinite(v)&&v>0?v:0}
function run(){var k=$("gc-kind").value,ac=k==="acid";f.querySelectorAll(".gc-a").forEach(function(e){e.hidden=ac});f.querySelectorAll(".gc-b").forEach(function(e){e.hidden=!ac});
var g=parseFloat(f.querySelector('input[name="gc-g"]:checked').value)/100,ca;
if(ac){ca=n("gc-acy")*n("gc-flow")/1000*0.740}else{ca=n("gc-amt")*n("gc-conc")/100*parseFloat(k)}
var lime=ca/g;$("gc-res").textContent=lime>=100?Math.round(lime).toLocaleString("en-IN"):lime.toFixed(1);
$("gc-month").textContent=lime>0?"≈ "+(lime*30/1000).toFixed(lime*30<10000?2:1)+" tonnes a month of grade "+Math.round(g*100):"";
var t="Hello Akshay, I need hydrated lime to neutralise "+$("gc-kind").selectedOptions[0].text+". The calculator says about "+$("gc-res").textContent+" kg a day of grade "+Math.round(g*100)+". Please send a sample for a jar test.";
$("gc-wa").href="https://wa.me/919892727068?text="+encodeURIComponent(t)}
f.addEventListener("input",run);f.addEventListener("change",run);run()})();
</script>"""


def _grade_table(B):
    rows = "".join(f'<tr><th scope="row">{g}</th><td>{lab}</td><td class="num">{ca}</td><td class="num">{cao}</td><td class="num">{m}</td><td class="num">{ai}</td><td class="num">{f}</td></tr>'
                   for g, lab, ca, cao, m, ai, f in B.GRADES)
    return ('<div class="table-box"><table><thead><tr><th scope="col">Grade</th><th scope="col">Type</th><th scope="col">Ca(OH)<sub>2</sub> min</th>'
            '<th scope="col">CaO equiv.</th><th scope="col">Moisture max</th><th scope="col">Acid insoluble max</th><th scope="col">Passing 200 mesh</th></tr></thead>'
            f'<tbody>{rows}</tbody></table></div>')


def build(B):
    lic, href = B.lic, B.href

    def card(g, root):
        return (f'<a class="nextup-card g-card" href="{href(root, "guides/" + g["slug"])}"><span class="g-min">{g["min"]} min read</span>'
                f'<h3>{g["h1"]}</h3><p>{g["lede"]}</p><span class="go">Read the article</span></a>')

    # index
    root = "../"
    groups = [("Choosing lime", ["hydrated-lime-grades-explained", "hydrated-lime-vs-quicklime", "calcium-hydroxide-uses", "lime-in-sugar-industry"]),
              ("Buying it", ["hydrated-lime-price-india", "reading-a-hydrated-lime-coa"]),
              ("Using and storing it", ["lime-dosage-calculator", "storing-hydrated-lime"]),
              ("Hydroxyapatite", ["what-is-hydroxyapatite", "hydroxyapatite-vs-fluoride-toothpaste", "hydroxyapatite-formula", "hydroxyapatite-for-toothpaste"])]
    assert sorted(s for _t, ss in groups for s in ss) == sorted(BY_SLUG)   # every guide is listed
    cards = "".join(f'<section class="gl"><h2>{t}</h2><ul>' + "".join(
        f'<li><a href="{href(root, "guides/" + s)}"><b>{BY_SLUG[s]["h1"]}</b><span>{BY_SLUG[s]["lede"]}</span><small>{BY_SLUG[s]["min"]} min</small></a></li>' for s in ss) + "</ul></section>" for t, ss in groups)
    newest = "".join(card(g, root) for g in sorted((g for g in GUIDES if g.get("date")), key=lambda g: g["date"], reverse=True)[:2])
    body = f'''
<section class="page-head"><div class="wrap">
{B.crumbs(root, "Articles")}
<div class="prose" style="gap:14px;max-width:760px">
<h1>Articles and buyer guides</h1>
<p class="lede">Straight answers to the questions buyers ask us about hydrated lime and hydroxyapatite, from choosing a grade to reading a Certificate of Analysis. Written by our chemical engineer.</p>
</div>
</div></section>
<section class="section" style="padding-bottom:0"><div class="wrap"><h2 style="margin-bottom:16px">Newest</h2><div class="nextup g-grid g-two">{newest}</div></div></section>
<section class="section"><div class="wrap">{cards}</div></section>
{B.cta_band(root)}'''
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Articles and buyer guides", "url": B.SITE + "/guides/",
          "hasPart": [{"@type": "Article", "headline": g["h1"], "url": f'{B.SITE}/guides/{g["slug"]}/'} for g in GUIDES]}
    B.page("guides", root, "guides", "Hydrated Lime & Hydroxyapatite Articles | Calvara Labs",
           "Articles on hydrated lime and hydroxyapatite: toothpaste and fluoride, hydrated lime vs quicklime, grades, price factors in India, dosage calculator, CoA, storage and HAP for toothpaste.",
           body, ld, og_image="og-lime.png")

    # articles
    root = "../../"
    author = B.AUTHOR_LD
    for g in GUIDES:
        secs = ""
        for sid, h2, html in g["sections"]:
            html = html.replace("__GRADE_TABLE__", _grade_table(B)).replace("__CALC__", _calc())
            secs += f'<section id="{sid}" class="g-sec"><h2>{h2}</h2>{html}</section>'
        toc = "".join(f'<li><a href="#{sid}">{h2}</a></li>' for sid, h2, _ in g["sections"])
        faq = ""
        if g["faq"]:
            faq = ('<section id="faq" class="g-sec"><h2>Questions buyers ask</h2><div class="faq">' +
                   "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in g["faq"]) + "</div></section>")
            toc += '<li><a href="#faq">Questions buyers ask</a></li>'
        after = ""
        if g.get("after"):
            aid, ah, ahtml = g["after"]
            after = f'<section id="{aid}" class="g-sec"><h2>{ah}</h2>{ahtml}</section>'
            toc += f'<li><a href="#{aid}">{ah}</a></li>'
        upd = g.get("date", UPDATED)
        rel = [BY_SLUG[s] for s in g["related"]] or [x for x in GUIDES if x["slug"] != g["slug"]][:3]
        related = "".join(card(r, root) for r in rel)
        hap = g.get("product") == "hydroxyapatite"
        cta_side = (f'<a class="btn btn-solid" href="{href(root, "hydroxyapatite")}#quote">Ask for a 250 g sample</a>' if hap else
                    f'<a class="btn btn-solid" href="{href(root, "contact")}">Ask for a sample</a>')
        body = f'''
<section class="page-head g-head"><div class="wrap">
<nav class="crumbs" aria-label="You are here"><a href="{href(root, '')}">Home</a> / <a href="{href(root, 'guides')}">Articles</a> / <span aria-current="page">{g["h1"].split(":")[0]}</span></nav>
<div class="prose" style="gap:14px;max-width:780px">
<h1>{g["h1"]}</h1>
<p class="lede">{g["lede"]}</p>
<p class="g-by">By <b><a href="{href(root, 'about/akshay-khadav')}" rel="author">Akshay Khadav</a></b>, chemical engineer (IIT Bombay) · Updated {datetime.date.fromisoformat(upd).strftime("%-d %B %Y")} · {g["min"]} min read</p>
</div>
</div></section>
<div class="section"><div class="wrap g-layout">
<aside class="g-side"><nav class="g-toc" aria-label="On this page"><h2>On this page</h2><ol>{toc}</ol></nav>
<div class="g-ask"><p>Have a question about your process?</p>{cta_side}<a class="btn btn-wa" href="{B.wa("Hello Akshay, I read your guide " + chr(34) + g["h1"] + chr(34) + " and have a question: ")}">{lic("message-circle")}WhatsApp Akshay</a></div></aside>
<article class="g-body prose">{('<div class="g-answer"><b>Short answer</b><p>' + g["answer"] + '</p></div>') if g.get("answer") else ""}{secs}{faq}{after}</article>
</div></div>
<section class="section section-tint"><div class="wrap">
<div class="section-head"><h2>Keep reading</h2></div>
<div class="nextup g-grid{" g-two" if len(rel) == 2 else ""}">{related}</div>
</div></section>
{B.cta_band(root, product="hydroxyapatite") if hap else B.cta_band(root)}'''
        art = {"@context": "https://schema.org", "@type": "Article", "headline": g["h1"], "description": g["desc"],
               "author": author, "publisher": {"@type": "Organization", "name": "Calvara Labs & Minerals", "url": B.SITE,
                                                "logo": {"@type": "ImageObject", "url": B.SITE + "/assets/brand/calvara-logo-2000.png"}},
               "datePublished": upd, "dateModified": upd, "inLanguage": "en-IN",
               "mainEntityOfPage": f'{B.SITE}/guides/{g["slug"]}/', "image": B.SITE + ("/assets/og-hap.png" if hap else "/assets/og-lime.png")}
        if g.get("image"):
            art["image"] = [B.SITE + g["image"], art["image"]]
        if g.get("about"):
            art["about"] = {"@type": "Thing", "name": g["about"], "sameAs": "https://en.wikipedia.org/wiki/Hydroxyapatite"}
        if g.get("citation"):
            art["citation"] = g["citation"]
        lds = [art]
        if g["faq"]:
            lds.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in g["faq"]]})
        B.page(f'guides/{g["slug"]}', root, "guides", g["seo"] + (" | Calvara Labs" if len(g["seo"]) <= 50 else ""), g["desc"], body, lds,
               og_image="og-hap.png" if hap else "og-lime.png")
    return ["guides/"] + [f'guides/{g["slug"]}/' for g in GUIDES]

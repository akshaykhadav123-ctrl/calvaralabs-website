#!/usr/bin/env python3
"""Builds the Calvara Labs & Minerals static site.

  python3 build.py live     -> dist/     (clean URLs, for calvaralabs.com)
  python3 build.py preview  -> preview/  (links end in index.html, for file previews)

Content follows the Calvara Hydrated Lime Brochure (2026). Plant photos are optional:
drop them into src/photos/ with the names in PHOTOS and rebuild.
"""
import datetime, json, re, shutil, sys
from pathlib import Path
from urllib.parse import quote
from html import escape as html_escape
sys.path.insert(0, str(Path(__file__).parent / "tools"))
from logo_parts import lockup, mark_svg

ROOT = Path(__file__).parent
SITE = "https://calvaralabs.com"
MODE = sys.argv[1] if len(sys.argv) > 1 else "live"
OUT = ROOT / ("dist" if MODE == "live" else "preview")

PHONE_DISPLAY = "+91 98927 27068"
PHONE_TEL = "+919892727068"
WHATSAPP = "https://wa.me/919892727068?text=Hello%20Calvara%2C%20I%20would%20like%20to%20ask%20about%20hydrated%20lime."
EMAIL = "akshaykhadav123@gmail.com"
# Enquiry log: Google Apps Script web-app URL (see tools/enquiry-log.gs). Empty = logging off.
LOG_URL = "https://script.google.com/macros/s/AKfycbwYzj1wyqzpThGc3z7qytT6tjOkUOjp6gHbqKECsrldlyrpWpXs1wqo8OkgGxIA7UCl/exec"
# Visitor stats: Cloudflare Web Analytics token (no cookies, no personal data). Empty = off.
CF_BEACON_TOKEN = "f048cc9ae2604bbdb4b2fbd74435211c"
AUTORESPONSE = ("Thank you for contacting Calvara Labs & Minerals. Akshay Khadav, our chemical engineer, has your enquiry "
                "and will reply with price, specification and lead time, usually the same day.\n\n"
                "While you wait, our brochures:\n"
                "Hydrated lime: https://calvaralabs.com/brochures/Calvara-Hydrated-Lime-Brochure-2026.pdf\n"
                "Hydroxyapatite: https://calvaralabs.com/brochures/Calvara-Hydroxyapatite-Brochure-2026.pdf\n\n"
                "For a faster reply, WhatsApp +91 98927 27068.\n\n"
                "Calvara Labs & Minerals, Jodhpur, Rajasthan, India · calvaralabs.com")
MAPS = "https://www.google.com/maps/search/?api=1&query=Calvara+Labs+and+Minerals+Jodhpur"
OFFICE = "54 Patrakar Colony, Section 7 Extension, New Power House Road, Jodhpur, Rajasthan 342003, India"
WORKS = "Ransigaon, Tehsil Bilara, District Jodhpur, Rajasthan, India"

# Real business facts for the LocalBusiness schema. Left unset (None) so nothing
# is invented: set them to real values, then rebuild and the fields appear on
# every page's JSON-LD automatically.
OFFICE_HOURS = ((["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], "10:00", "20:00"),)  # e.g. (("Monday", "Friday", "09:30", "18:30"),)  -> openingHoursSpecification
PLANT_GEO = None       # e.g. (26.42, 73.56) lat/long of the Ransigaon plant  -> geo

# grade, label, Ca(OH)2 min, CaO eq, moisture max, acid insoluble max, passing 200 mesh min
GRADES = [
    ("92", "High purity", "92 %", "~69.5 %", "0.8 %", "1.06 %", "98.5 %"),
    ("90", "Standard", "90 %", "~68 %", "1.0 %", "3 %", "98 %"),
    ("85", "Standard", "85 %", "~64 %", "1.5 %", "5 %", "95 %"),
    ("80", "Bulk value", "80 %", "~60 %", "2.0 %", "8 %", "90 %"),
]
GRADE_USES = {
    "92": "Chemicals, ceramics and glass, drinking water, sugar refining",
    "90": "Water and wastewater, sugar, flue gas, chemicals",
    "85": "Water and wastewater, sugar, flue gas, chemicals",
    "80": "Construction, steel, agriculture, paper, leather",
}
INDUSTRIES = [
    ("Water and wastewater", "pH correction, softening, heavy-metal and phosphate removal", ["92", "90", "85"]),
    ("Chemicals", "Calcium salts, bleaching powder, caustic soda production", ["92", "90"]),
    ("Sugar industry", "Juice clarification and purification", ["90", "92", "85"]),
    ("Ceramics and glass", "Raw material and process additive", ["92", "90"]),
    ("Flue gas treatment", "Scrubbing and neutralisation of SO<sub>2</sub> and HCl", ["85", "90"]),
    ("Construction", "Lime plaster, mortar, putty, soil stabilisation, AAC blocks", ["80", "85"]),
    ("Steel and metallurgy", "Flux, slag conditioning, acid neutralisation", ["80", "85"]),
    ("Paper, leather and textile", "Causticising, unhairing, dyeing and finishing", ["85", "80"]),
    ("Agriculture", "Soil pH correction, fertiliser preparation, shed and manure treatment", ["80", "85"]),
    ("Mining and mineral processing", "pH control in flotation and leaching, acid mine water neutralisation", ["85", "92", "80"]),
]
PLANT_STEPS = [
    ("kiln", "Kiln", "Limestone is burnt to quicklime (CaO) and drawn out onto the conveyor."),
    ("stock", "Raw material stock", "Quicklime from the kiln is stocked under cover and fed to the hydrators by conveyor."),
    ("hydrators", "Hydrators", "Quicklime is slaked with measured water into dry Ca(OH)<sub>2</sub> powder."),
    ("classifier", "Classifier", "Separates fine powder from grit to reach each grade's fineness."),
    ("smallbag", "Small bag packing", "Powder is fed from hoppers and filled in 25, 30, 35 or 40 kg bags."),
    ("jumbo", "Jumbo-bag packing", "900 kg bags filled under a bag-filter dust collector."),
]

# ---------- one page per industry application ----------
# Buyers search "hydrated lime for X" before they search a supplier. Each entry
# becomes /industries/<slug>/ : which grade to use, why, and the typical use.
IND_CONTENT = {
    "water-treatment": {
        "name": "Water and wastewater", "title": "Hydrated lime for water treatment",
        "h1": "Hydrated lime for water treatment",
        "lede": "pH correction, softening and hardness control in drinking water plants and process water. The grade you need is the one that leaves the least residue in your water.",
        "grade": "92",
        "why": [
            "In water, you are paying for purity, not just alkalinity. The 92 grade carries the least silica and inert matter of all our grades, so less undissolved residue settles out of your dosing line and less sludge forms downstream.",
            "Fineness matters for dosing: up to 98.5 % of the 92 grade passes 200 mesh, which feeds and dissolves smoothly at the low concentrations water plants dose at.",
            "Plants that run on a value budget can move to the 90 grade for softening where a little higher inert matter is acceptable; tell us your process and we will confirm with a sample before you commit."],
        "use": [
            "Hydrated lime is dosed as a slurry or dry powder to raise pH, soften water (lime-soda process) and condition it against corrosion. In softening it also precipitates phosphorus and some dissolved metals, which settle out with the sludge. Fine, consistent powder keeps dosing pumps and feeders stable.",
            "We supply the grade to your dosing method, with a Certificate of Analysis for every lot so your water quality records can reference each delivery."],
    },
    "effluent-treatment": {
        "name": "Water and wastewater", "title": "Hydrated lime for effluent treatment",
        "h1": "Hydrated lime for effluent treatment",
        "lede": "pH neutralisation, heavy-metal and phosphate precipitation in ETPs, CETPs and on-site treatment plants. Usually a step below drinking-water purity, and a step down in cost.",
        "grade": "90",
        "why": [
            "For precipitation work the 90 grade is the usual starting point: enough purity that your metal hydroxides and phosphates precipitate cleanly, without paying for the extra fineness that drinking water requires.",
            "Where your ETP runs heavy volumes and cost per tonne decides, the 85 grade is the standard range answer. It handles pH correction and bulk precipitation the same way; we match the grade to your influent, not to a label.",
            "Tell us your pH targets and what you are precipitating, and Akshay will recommend a grade and a sample with its CoA so you can test in your own plant first."],
        "use": [
            "In effluent plants, lime neutralises acidic streams, precipitates heavy metals as hydroxides and co-precipitates phosphates in biological treatment. It is dosed at the reaction tank or as part of a lime-soda softening step, and it conditions the sludge so it dewaters better on filter and belt presses.",
            "Because dosing is heavier than in water treatment, most ETP buyers pack in 25 to 40 kg bags or 900 kg jumbo bags and value the same fineness lot after lot more than the highest possible grade."],
    },
    "sugar": {
        "name": "Sugar industry", "title": "Hydrated lime for sugar",
        "h1": "Hydrated lime for sugar",
        "lede": "Clarification and purification of cane juice and beet liquor: pH control, impurity precipitation and colour protection, run every day of the crushing season.",
        "grade": "90",
        "why": [
            "Sugar mills usually start on the 90 grade: it clarifies juice at normal doses with low residue, and it is cheaper than the drinking-water 92 without the extra fineness a mill does not need.",
            "Mills running a high clarity spec or a continuous purification plant can step up to the 92 grade; its lower silica keeps undissolved grit out of your juice.",
            "Crushing season is when supply matters most: plan your season's volume with us before it starts, and every lot ships with its CoA so your mill lab can verify it on receipt."],
        "use": [
            "Lime is dosed into the juice to raise pH, where it binds impurities, waxes and colour bodies, and precipitates them out. In the purification step it also contributes to ash removal and stabilises the process.",
            "Mills dose it as a milk-of-lime slurry or directly as fine powder. A consistent fineness keeps the milk of lime even and the clarification steady."],
    },
    "chemicals": {
        "name": "Chemicals", "title": "Hydrated lime for chemicals",
        "h1": "Hydrated lime for chemical manufacturing",
        "lede": "As a reagent and a process material: calcium salts, bleaching powder, caustic soda and other calcium-based chemistry. Here the grade is part of your product quality.",
        "grade": "92",
        "why": [
            "Chemical buyers start on the 92 grade: the lowest silica of the range keeps inert matter out of your reaction and out of the finished product, and the 98.5 % through 200 mesh fineness keeps the reagent behaving consistently.",
            "For caustic soda by the lime-soda route, lime reacts with soda ash to give caustic soda and a calcium carbonate mud; the same purity logic applies. Where the chemistry is sensitive, tell us your spec or standard and we will confirm which grade meets it, sample first."],
        "use": [
            "Hydrated lime serves as a direct reagent in calcium salt manufacture (calcium chloride, calcium peroxide, precipitated calcium carbonate), as the reagent in bleaching powder and calcium hypochlorite production, and in the causticising step of soda-lime processes.",
            "Send us your incoming specification and we will tell you which grade meets it. Every lot ships with a Certificate of Analysis your quality team can check on receipt."],
    },
    "ceramics-glass": {
        "name": "Ceramics and glass", "title": "Hydrated lime for ceramics and glass",
        "h1": "Hydrated lime for ceramics and glass",
        "lede": "As a raw material and process additive in ceramic bodies, glazes and glass batches, where low impurities and even fineness keep your batch chemistry steady.",
        "grade": "92",
        "why": [
            "Ceramic and glass buyers run on the 92 grade because the batch chemistry is theirs to defend: the lowest silica cap of our range and the highest fineness mean the lime you add is doing what you planned, nothing else.",
            "The 90 grade works for batches where a slightly higher inert fraction is acceptable; we will confirm against your raw-material specification and a sample before you change suppliers."],
        "use": [
            "In ceramics, hydrated lime acts as a flux and plasticiser in bodies and as a glaze additive. In glass it enters the batch as a source of calcium oxide, which makes the glass harder and more durable in water.",
            "Because batches are weighed in tonnes and reworked slowly, most ceramic and glass plants value a supplier who can hold one grade consistently; ours ships with a CoA that states the measured result for every lot."],
    },
    "flue-gas": {
        "name": "Flue gas treatment", "title": "Hydrated lime for flue gas treatment",
        "h1": "Hydrated lime for flue gas treatment",
        "lede": "Scrubbing and neutralisation of SO₂ and HCl in flue-gas scrubbers, on solid fuel, waste-to-energy and process vents. Dosing is heavy, so the grade is a cost decision.",
        "grade": "85",
        "why": [
            "Scrubbing is a volume game: you dose a lot of lime against a lot of gas, so the 85 grade is the usual starting point and the 80 for cost-critical lines. Lower grades simply carry more inert matter, so you dose a little more; the grade number mostly sets your cost per tonne.",
            "Fineness still helps: a finer powder neutralises faster and leaves less undigested grit in the scrubber slurry. If your scrubber runs tight, step up one grade and we will show you the CoA for both before you decide.",
            "Tell Akshay your gas composition and scrubber type; he will suggest the grade and the packing that keeps your landed cost down."],
        "use": [
            "Hydrated lime is injected dry into the gas duct or fed as a slurry to spray-dryer and wet scrubbers. It neutralises SO₂ and HCl and turns them into calcium sulphite, gypsum and calcium chloride, which leave with the scrubber solids.",
            "Plants dose from large day tanks, so most flue-gas buyers pack in 900 kg jumbo bags and value steady, dry powder that slurry-mixes without lumps."],
    },
    "construction": {
        "name": "Construction", "title": "Hydrated lime for construction",
        "h1": "Hydrated lime for construction",
        "lede": "Plaster, mortar, lime putty, soil stabilisation and AAC blocks: the everyday, value-priced side of the lime business, where the 80 grade does the work.",
        "grade": "80",
        "why": [
            "Construction work is dosed in bulk, so the 80 grade is the right one: 80 % minimum Ca(OH)₂ at the lowest price point of our range, with moisture at or below 2.0 % so it mixes clean in mortar and stabilisation mixes.",
            "For AAC blocks and putty, where fineness and reactivity show up in the product, the 85 grade is the common step up. We will confirm the split with your mix design before you lock a contract."],
        "use": [
            "In plaster and mortar, hydrated lime improves workability and finish. In soil stabilisation it dries and stiffens high-plasticity clay subgrades for roads and foundations. In AAC blocks it is a calcium source that reacts with fly ash or silica in the autoclave to form the calcium silicate hydrate that gives the block its strength.",
            "Builders and block plants usually pack in 25 to 40 kg bags on or off pallets, and store them dry, off the ground and under cover."],
    },
    "steel": {
        "name": "Steel and metallurgy", "title": "Hydrated lime for steel and metallurgy",
        "h1": "Hydrated lime for steel and metallurgy",
        "lede": "Flux, slag conditioning and acid neutralisation in steel and non-ferrous shops, where the grade is chosen on price and on what your slag chemistry allows.",
        "grade": "80",
        "why": [
            "Steel plants generally start on the 80 grade for bulk flux and neutralisation work: the alkalinity is what the process uses, and the cost per tonne is what the process is priced against.",
            "Where your slag or dust treatment has a tighter impurity limit, the 85 grade is the usual step up. Send us the position lime holds in your process and we will suggest the grade and the sample to test it with."],
        "use": [
            "In metal plants hydrated lime neutralises spent pickling acid and acidic off-gas, treats plant effluent, and is used as a coating carrier in wire drawing. Where it is used as flux, it helps form the slag that carries sulphur and phosphorus out of the melt.",
            "Most metal shops take it in jumbo bags for bulk dosing, or in 40 kg bags for smaller lines, and check each delivery against the CoA we ship with it."],
    },
    "paper-leather": {
        "name": "Paper, leather and textile", "title": "Hydrated lime for paper, leather and textiles",
        "h1": "Hydrated lime for paper, leather and textiles",
        "lede": "Causticising, leather unhairing and the dye and finishing baths of textile plants: steady, fine lime in a process you run every day.",
        "grade": "85",
        "why": [
            "The 85 grade is the usual choice here: fine enough for even causticising, priced in the standard range, and stable batch to batch, which matters when your vats run on a recipe.",
            "For tanneries working unhairing limes, the 80 grade is the value answer; for paper mills causticising in larger lines, the 90 covers lines where your caustic spec is tight. Akshay will confirm against your recipe with a sample first."],
        "use": [
            "Paper plants use lime in the recovery cycle and in causticising. Tanneries dose it in unhairing limes to loosen and remove hide hair. Textile plants use it in dyeing, scouring and finishing baths where a stable alkali keeps the shade even.",
            "All three run on fine, free-flowing powder, so we match the fineness of the grade to your dosing method, from small bag to jumbo."],
    },
    "agriculture": {
        "name": "Agriculture", "title": "Hydrated lime for agriculture",
        "h1": "Hydrated lime for agriculture",
        "lede": "Soil pH correction and fertiliser preparation: the bulk, value side of the range, where the 80 grade is the working grade across most crops.",
        "grade": "80",
        "why": [
            "Field application is a volume, price decision, so the 80 grade is the standard agricultural choice: 80 % minimum Ca(OH)₂ at the lowest cost per tonne of our range.",
            "For soil amendments blended into fertilisers or applied on sensitive crops, some buyers step up to the 85 for a cleaner product; we will confirm the split against your soil report before you commit."],
        "use": [
            "Hydrated lime raises acidic soil pH, improves nutrient availability and conditions the profile for better root growth. It is also used in the preparation of lime-based fertilisers, and on farms to disinfect poultry and cattle sheds and to treat manure and litter.",
            "Agricultural buyers usually take 25 to 40 kg bags; tell us your season's volume early so the order is ready when you need it."],
    },
    "mining": {
        "name": "Mining and mineral processing", "title": "Hydrated lime for mining and mineral processing",
        "h1": "Hydrated lime for mining and mineral processing",
        "lede": "The pH reagent of the concentrator: flotation, cyanide leaching, and neutralising acid mine water and tailings. The grade sets how much lime you dose per tonne of ore.",
        "grade": "85",
        "why": [
            "Most circuits start on the 85 grade: pH controllers dose by alkalinity, so a steady Ca(OH)₂ content keeps your pH loop steady, at a standard-range price.",
            "Step up to the 92 grade where reagent consumption is costed tightly or inert grit upsets the circuit: more active lime per tonne means less lime dosed and less silica carried into the pulp.",
            "For bulk neutralisation of acid mine water and tailings, the 80 grade does the job at the lowest cost per tonne. Tell us your circuit and ore, and we will send a sample with its CoA to test first."],
        "use": [
            "In flotation, lime raises the pulp pH and depresses pyrite, so copper, lead and zinc minerals float selectively. In gold cyanide leaching it keeps the pH high, so cyanide stays in solution instead of escaping as HCN gas.",
            "Lime also neutralises acid mine drainage and acidic tailings and precipitates dissolved metals such as iron, copper and zinc as hydroxides. Plants slake or slurry it in a day tank, so most mining buyers take 900 kg jumbo bags."],
    },
}
IND_SEO_TITLE = {'water-treatment': 'Hydrated Lime for Water Treatment | Calvara Labs, Jodhpur', 'effluent-treatment': 'Hydrated Lime for Effluent Treatment (ETP) | Calvara Labs', 'sugar': 'Hydrated Lime for Sugar Mills | Calvara Labs, Jodhpur', 'chemicals': 'Hydrated Lime for Chemical Manufacturing | Calvara Labs', 'ceramics-glass': 'Hydrated Lime for Ceramics and Glass | Calvara Labs', 'flue-gas': 'Hydrated Lime for Flue Gas Treatment (FGD) | Calvara Labs', 'construction': 'Hydrated Lime for Construction | Calvara Labs, Jodhpur', 'steel': 'Hydrated Lime for Steel and Metallurgy | Calvara Labs', 'paper-leather': 'Hydrated Lime for Paper, Leather, Textiles | Calvara Labs', 'agriculture': 'Hydrated Lime for Agriculture | Calvara Labs, Jodhpur', 'mining': 'Hydrated Lime for Mining and Minerals | Calvara Labs'}
IND_ORDER = ["water-treatment", "effluent-treatment", "sugar", "chemicals", "ceramics-glass",
            "flue-gas", "construction", "steel", "paper-leather", "agriculture", "mining"]


def industry(slug):
    c = IND_CONTENT[slug]
    root = "../../"  # page lives at /industries/<slug>/ — two levels deep
    g = next(row for row in GRADES if row[0] == c["grade"])
    others = "".join(
        f'<a class="nextup-card" href="{href(root, "industries/" + s)}"><h3>{IND_CONTENT[s]["title"]}</h3><p>{IND_CONTENT[s]["lede"]}</p><span class="go">See the page</span></a>'
        for s in IND_ORDER if s != slug)
    body = f'''
<section class="page-head"><div class="wrap">
<nav class="crumbs" aria-label="You are here"><a href="{href(root, '')}">Home</a> / <a href="{href(root, 'hydrated-lime')}#industries">Industries</a> / <span aria-current="page">{c["name"]}</span></nav>
<div class="page-head-grid">
<div class="prose" style="gap:16px">
<h1>{c["h1"]}</h1>
<p class="lede">{c["lede"]}</p>
<div class="btn-row"><a class="btn btn-solid" href="#quote">Get a price</a><a class="btn btn-line" href="{href(root, 'hydrated-lime')}#spec">Compare all grades</a></div>
</div>
<div class="mini-tile"><span class="formula">Grade {c["grade"]}</span><span class="meta">Suggested starting grade for {c["name"].lower()}</span><span class="meta">Ca(OH)<sub>2</sub> {g[2]} minimum · silica ≤ {g[5]}</span></div>
</div>
</div></section>

<section class="section"><div class="wrap">
<div class="section-head"><h2>Which grade, and why</h2><p class="lede">We start you on the grade below, then confirm it against your process with a sample.</p></div>
<div class="prose" style="max-width:760px">{"".join(f"<p>{p}</p>" for p in c["why"])}</div>
<p style="margin-top:18px"><a class="btn btn-line" href="{href(root, 'hydrated-lime')}#spec">Full grade-by-grade specification</a></p>
</div></section>

<section class="section section-tint"><div class="wrap">
<div class="section-head"><h2>How it is used</h2></div>
<div class="prose" style="max-width:760px">{"".join(f"<p>{p}</p>" for p in c["use"])}</div>
<p class="more-link">{('<a href="' + href(root, 'guides/lime-in-sugar-industry') + '">Lime in the sugar industry</a> · ') if slug == "sugar" else ""}<a href="{href(root, 'guides/hydrated-lime-grades-explained')}">How the grades differ</a> · <a href="{href(root, 'guides/lime-dosage-calculator')}">Lime dosage calculator</a> · <a href="{href(root, 'guides/reading-a-hydrated-lime-coa')}">Reading a CoA</a></p>
</div></section>

<section class="section"><div class="wrap">
<div class="section-head"><h2>How to start</h2><p class="lede">Three steps, sample first.</p></div>
{start_steps()}
</div></section>

<section class="section section-tint" id="quote"><div class="wrap">
{quote_builder(root, grade=c["grade"])}
</div></section>

<section class="section"><div class="wrap">
<div class="section-head"><h2>Other applications</h2></div>
<div class="nextup">{others}</div>
</div></section>

{cta_band(root)}'''
    service_ld = {"@context": "https://schema.org", "@type": "Service", "name": c["title"], "description": c["lede"],
                  "serviceType": f"hydrated lime supply, {c['name'].lower()}", "provider": {"@type": "Organization", "name": "Calvara Labs & Minerals", "url": SITE},
                  "areaServed": "IN", "url": SITE + f"/industries/{slug}/"}
    page(f"industries/{slug}", root, f"industries/{slug}", IND_SEO_TITLE.get(slug, c["title"] + " | Calvara Labs"), c["lede"], body, service_ld, alt=f"hi/industries/{slug}/", og_image="og-lime.png")


# Grade picker: one row per industry -> grade to start on, when to step, deciding factor.
GRADE_PICKER = [
    ("water-treatment", "Drinking water", "92", "90 on a value budget", "Purity: least residue in the water"),
    ("effluent-treatment", "Wastewater and effluent", "90", "85 where cost per tonne decides", "Match the influent, not the label"),
    ("flue-gas", "Flue-gas scrubbing", "85", "80 on cost-critical lines", "Cost, and dry lump-free bulk powder"),
    ("sugar", "Sugar", "90", "92 for high-clarity syrup", "Fast-mixing powder, season-long supply"),
    ("ceramics-glass", "Ceramics and glass", "92", "90 where the batch allows", "Low impurities, even fineness"),
    ("construction", "Construction and soil", "80", "85 for AAC blocks and putty", "Price and availability"),
    ("steel", "Steel and non-ferrous", "80", "85 where slag chemistry is tighter", "Price and slag chemistry"),
    ("paper-leather", "Paper, leather and textile", "85", "80 for tannery limes", "Steady fine lime in a daily process"),
    ("agriculture", "Agriculture", "80", "85 for blends and sensitive crops", "Price and your soil report"),
    ("mining", "Mining and minerals", "85", "92 for tight circuits, 80 for mine water", "pH control with a clean composition"),
    ("chemicals", "Chemicals", "92", "", "Its purity becomes your product's"),
]


def grade_picker(root, hi=None):
    """hi: optional dict slug -> (industry, step, factor) in Hindi, plus labels."""
    rows = ""
    for slug, ind, g, step, why in GRADE_PICKER:
        link = ("hi/industries/" if hi else "industries/") + slug
        if hi:
            ind, step, why = hi[slug]
        st = f'<span class="gp-step">{step}</span>' if step else '<span class="gp-step">—</span>'
        rows += f'<tr><th scope="row"><a href="{href(root, link)}">{ind}</a></th><td class="num"><b class="gp-g">{g}</b></td><td{' class="gp-empty"' if not step else ''}>{st}</td><td>{why}</td></tr>'
    hap = hi["_hap"] if hi else ("Hydroxyapatite (HAP)", "Our HAP line", "Particle size, purity, Ca/P ratio")
    rows += f'<tr class="gp-hap"><th scope="row"><a href="{href(root, "hydroxyapatite")}">{hap[0]}</a></th><td colspan="2">{hap[1]}</td><td>{hap[2]}</td></tr>'
    cap, h1, h2, h3, h4 = hi["_labels"] if hi else ("Which grade to start on, by industry", "Industry", "Start on", "Step to", "What decides it")
    return (f'<div class="table-box gp-wrap"><table class="gp"><caption>{cap}</caption><thead><tr><th scope="col">{h1}</th>'
            f'<th scope="col">{h2}</th><th scope="col">{h3}</th><th scope="col">{h4}</th></tr></thead><tbody>{rows}</tbody></table></div>')


def ind_cards():
    """cards on the industries page: water treatment is covered by effluent treatment; chemicals goes last"""
    return [s for s in IND_ORDER if s not in ("water-treatment", "chemicals")] + ["chemicals"]


def industry_index():
    root = "../"
    cards = ""
    for s in ind_cards():
        c = IND_CONTENT[s]
        icon = lic(IND_ICON.get(c["name"], "factory"), "ic ind-ic")
        cards += f'<a class="nextup-card" href="{href(root, "industries/" + s)}">{icon}<h3>{c["title"]}</h3><p>Start on grade {c["grade"]}; we confirm it with a sample.</p><span class="go">Read the page</span></a>'
    body = f'''
<section class="page-head"><div class="wrap">
<nav class="crumbs" aria-label="You are here"><a href="{href(root, '')}">Home</a> / <span aria-current="page">Industries</span></nav>
<div class="prose" style="gap:14px;max-width:760px">
<h1>Hydrated lime by industry</h1>
<p class="lede">Eleven application pages: which grade to use, why, and how it is used in your process. Start with yours, and take the grade in red into your first conversation.</p>
<div class="btn-row"><a class="btn btn-solid" href="#picker">Grade picker</a><a class="btn btn-line" href="{href(root, 'contact')}">Ask Akshay</a></div>
</div>
</div></section>

<section class="section section-tint" id="picker"><div class="wrap">
<div class="section-head"><h2>Grade picker</h2><p class="lede">Start on the grade shown, then step up or down on the factor that decides it. We confirm with a sample and its CoA before you commit.</p></div>
{grade_picker(root)}
</div></section>

<section class="section"><div class="wrap">
<div class="nextup">{cards}</div>
</div></section>

{cta_band(root)}'''
    page("industries", root, "industries", "Hydrated Lime by Industry: Water, Sugar, Steel | Calvara Labs",
         "Which hydrated lime grade suits water and effluent treatment, sugar, chemicals, ceramics, flue gas, construction, steel, paper, agriculture and mining.", body, alt="hi/industries/", og_image="og-lime.png")
PHOTOS = {  # key -> file in src/photos (optional)
    "kiln": "kiln.webp", "stock": "stock.webp", "hydrators": "hydrators.webp", "classifier": "classifier.webp",
    "smallbag": "smallbag.webp", "jumbo": "jumbo.webp", "jumbo-front": "jumbo-front.webp",
    "jumbo-vs-bags": "jumbo-vs-bags.webp", "warehouse": "warehouse.webp", "lab-titration": "lab-titration.webp",
    "lab-balance": "lab-balance.webp", "lab-hotplate": "lab-hotplate.webp", "akshay": "akshay.webp", "brochure-cover": "brochure-cover.webp", "hap-brochure-cover": "hap-brochure-cover.webp",
}


def photo(key):
    f = ROOT / "src" / "photos" / PHOTOS.get(key, "_none")
    return f"photos/{PHOTOS[key]}" if f.exists() else None


def href(root, page):
    if MODE == "live":
        return f"{root}{page + '/' if page else ''}" or "./"
    return f"{root}{page + '/' if page else ''}index.html"


# ---------- line icons (Lucide, ISC licence: src/icons/LICENSE-lucide.txt) ----------
def lic(name, cls="ic"):
    raw = (ROOT / "src" / "icons" / f"{name}.svg").read_text(encoding="utf-8")
    inner = re.search(r"<svg[^>]*>(.*)</svg>", raw, re.S).group(1)
    inner = re.sub(r"\s+", " ", inner).strip()
    return (f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{inner}</svg>')


ASK_ICON = {"Prices on your terms": "indian-rupee", "Palletised or not": "layers", "Bag type and size": "package",
            "Container quantity": "container", "MOQ, capacity and lead time": "clock", "Payment terms": "landmark",
            "Spec sheet, CoA and SDS": "file-text", "Export documents": "ship", "Supplier registration": "clipboard-check",
            "Your standard or spec": "ruler", "Samples available": "test-tube", "Plant visit or video call": "video",
            "Price per kg": "indian-rupee", "250 g sample": "test-tube", "TDS and test reports": "file-text",
            "Packs and capacity": "package", "Nano grade": "hexagon", "Regulatory documents": "shield-check"}
IND_ICON = {"Water and wastewater": "droplets", "Chemicals": "flask-conical", "Sugar industry": "candy",
            "Ceramics and glass": "amphora", "Flue gas treatment": "factory", "Construction": "building-2",
            "Steel and metallurgy": "anvil", "Paper, leather and textile": "scroll-text", "Agriculture": "sprout",
            "Mining and mineral processing": "pickaxe"}
IND_SLUG = {"Water and wastewater": "water-treatment", "Chemicals": "chemicals", "Sugar industry": "sugar",
            "Ceramics and glass": "ceramics-glass", "Flue gas treatment": "flue-gas", "Construction": "construction",
            "Steel and metallurgy": "steel", "Paper, leather and textile": "paper-leather", "Agriculture": "agriculture",
            "Mining and mineral processing": "mining"}


def ask_card(t, d, m):
    return f'<a class="askrow" href="{wa(m)}"><span><b>{t}</b><small>{d}</small></span>{lic("message-circle", "ic")}</a>'


# ---------- icons ----------
ICON = {
    "flame": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><path d="M12 3c1 4 5 5.5 5 10a5 5 0 0 1-10 0c0-2.5 1.5-3.5 2.5-5 .5 1.5 1.5 2 2.5 2-.5-2.5-.5-4.5 0-7z"/></svg>',
    "pile": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" aria-hidden="true"><path d="M2 19l6-9 4 4 3-5 7 10z"/><path d="M2 19h20"/></svg>',
    "drop": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" aria-hidden="true"><path d="M12 3s6 6.5 6 11a6 6 0 0 1-12 0c0-4.5 6-11 6-11z"/></svg>',
    "sieve": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true"><path d="M3 8h18l-3 7H6z"/><path d="M8 18v1M12 18v2M16 18v1"/></svg>',
    "bag": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" aria-hidden="true"><path d="M6 4h12l1 16H5z"/><path d="M8 4c0 2 1.5 3 4 3s4-1 4-3"/></svg>',
    "jumbo": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" aria-hidden="true"><rect x="4" y="7" width="16" height="13" rx="2"/><path d="M8 7V4M16 7V4"/></svg>',
    "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" aria-hidden="true"><path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 5a2 2 0 0 1 2-2z"/></svg>',
    "wa": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" aria-hidden="true"><path d="M4 20l1.3-3.9A8 8 0 1 1 8 19z"/></svg>',
}
STEP_ICON = {"kiln": "flame", "stock": "pile", "hydrators": "drop", "classifier": "sieve", "smallbag": "bag", "jumbo": "jumbo"}


# ---------- shared pieces ----------
def brand(root, dark=False):
    svg = lockup(letters="#FFFFFF", v="#D9342D", outline="#D9342D", core="#FFFFFF", rule="#D9342D", sub="#E7EAEE", label="") if dark else lockup(label="")
    return f'<a class="brand" href="{href(root, "")}" aria-label="Calvara Labs &amp; Minerals, home">{svg}</a>'


NAV = [("Products", [("hydrated-lime", "Hydrated lime"), ("hydroxyapatite", "Hydroxyapatite")]),
       ("industries", "Industries"), ("export", "Prices &amp; export"), ("guides", "Articles"),
       ("Company", [("about", "About &amp; quality"), ("documents", "Documents"), ("calendar", "2027 calendar"), ("contact", "Contact")])]


def nav_links(root, current, nav, attr=lambda p: ""):
    """Desktop nav (groups become small dropdowns) and the flat list for the phone menu."""
    cur = ' aria-current="page"'
    def a(p, t):
        return f'<a href="{href(root, p)}"{cur if p == current else ""}{attr(p)}>{t}</a>'
    desk, mob = "", ""
    for i, (k, v) in enumerate(nav):
        if isinstance(v, list):
            on = any(p == current for p, _ in v)
            items = "".join(a(p, t) for p, t in v)
            desk += (f'<div class="dd{" on" if on else ""}"><button type="button" class="dd-b" aria-expanded="false" aria-controls="dd{i}">{k}{lic("chevron-down", "ic dd-i")}</button>'
                     f'<div class="dd-m" id="dd{i}">{items}</div></div>')
            mob += f'<p class="menu-h">{k}</p>{items}'
        else:
            desk += a(k, v); mob += a(k, v)
    return desk, mob
GUIDE_URLS = []
HINDI_READY = True  # switch on once the Hindi pages are complete
GSTIN = "08ETMPK7731R1ZN"
# Documents page. Only real documents supplied by Akshay; files live in src/documents/.
DOCUMENTS = [
    {"title": "GST registration certificate", "file": "Calvara-GST-Registration-Certificate.pdf", "thumb": "doc-gst",
     "what": f"Form GST REG-06, Government of India. GSTIN {GSTIN}, trade name Calvara Labs and Minerals, Jodhpur, Rajasthan. Issued 28 October 2026.",
     "meta": "1 page · PDF · 0.3 MB",
     "verify": ("Verify on the GST portal: Search Taxpayer › Search by GSTIN/UIN", "https://www.gst.gov.in/")},
    {"title": "Udyam registration certificate (MSME)", "file": "Calvara-Udyam-Registration-Certificate.pdf", "thumb": "doc-udyam",
     "what": "Ministry of Micro, Small and Medium Enterprises, Government of India. UDYAM-RJ-22-0227773, Calvara Labs and Minerals, micro enterprise, manufacturing. "
             "Activities: manufacture of quicklime and slaked (hydrated) lime, and of cosmetics and toiletries. Registered 30 October 2026.",
     "meta": "2 pages · PDF · 1 MB",
     "verify": ("Verify on the Udyam Registration portal", "https://udyamregistration.gov.in")},
]
LAB_REPORTS = [
    {"title": "Hydrated lime test report RKC/742", "file": "Calvara-Hydrated-Lime-Test-Report-RKC-742.pdf", "thumb": "doc-rk742",
     "what": "Tested by R.K. Consultants (Chemical Analysis Division), Jodhpur. Report RKC/2026-27/742, 14 November 2026. "
             "Page 1, with the lab's NABL mark and ULR number: insoluble matter including SiO<sub>2</sub>, Ca(OH)<sub>2</sub>, MgO and free water (IS 1514:1990). "
             "Page 2: fineness at 75 and 600 micron, basicity factor (ASTM C400) and heavy metals.",
     "meta": "2 pages · scanned PDF · 0.8 MB"},
    {"title": "Hydrated lime test report RKC/745", "file": "Calvara-Hydrated-Lime-Test-Report-RKC-745.pdf", "thumb": "doc-rk745",
     "what": "Tested by R.K. Consultants (Chemical Analysis Division), Jodhpur. Report RKC/2026-27/745, 19 November 2026: appearance and nickel.",
     "meta": "1 page · scanned PDF · 0.8 MB"},
]
DOCS_ON_REQUEST = [
    ("Technical data sheet (TDS)", "Specification for each hydrated lime grade and for hydroxyapatite.", "Hello Akshay, please send the TDS for ___."),
    ("Safety data sheet (SDS)", "Handling, storage and transport safety information.", "Hello Akshay, please send the SDS for hydrated lime."),
    ("Sample Certificate of Analysis", "The CoA format that ships with every lot, with measured values.", "Hello Akshay, please send a sample CoA for grade ___."),
    ("Importer-Exporter Code (IEC)", "Our DGFT Importer-Exporter Code certificate, for export and customs paperwork.", "Hello Akshay, please send your IEC certificate."),
]


# Announcement bar: edit this list to change the rotating messages (tag, text, link page, link label).
# link page: a site page key ('', 'export', 'hydroxyapatite', ...) optionally with #anchor, or a full https:// URL.
ANNOUNCEMENTS = [
    ("Samples available", "Samples of every grade, with their Certificate of Analysis.", "export#quote", "Ask now"),
    ("Export", "CIF and CFR quotes to your port, palletised or non-palletised.", "export#quote", "Get a price"),
    ("Ready stock", "Four grades, 80 to 92 % Ca(OH)₂, in 25, 30, 35 or 40 kg bags, palletised or non-palletised.", "hydrated-lime", "See grades"),
    ("New", "Hydroxyapatite micro grade: 250 g samples now open.", "hydroxyapatite#quote", "Request"),
    ("Free 2027 calendar", "Hindi and English, with festivals, vrats and bank holidays.", "calendar", "View or download"),
]


def announce_bar(root):
    def link(target):
        if target.startswith("http"):
            return target
        pg, _, anchor = target.partition("#")
        return href(root, pg) + (f"#{anchor}" if anchor else "")
    items = "".join(
        f'<a class="announce-item{" is-on" if i == 0 else ""}" href="{link(t)}"><b>{tag}</b><span>{txt}</span><i>{lbl}</i></a>'
        for i, (tag, txt, t, lbl) in enumerate(ANNOUNCEMENTS))
    pause = '<svg viewBox="0 0 14 14" aria-hidden="true"><rect x="3" y="2" width="3" height="10" fill="currentColor"/><rect x="8" y="2" width="3" height="10" fill="currentColor"/></svg>'
    return f'''<div class="announce" role="region" aria-label="Announcements"><div class="wrap">
<div class="announce-track">{items}</div>
<button class="announce-btn" type="button" aria-label="Pause announcements" data-paused="false">{pause}</button>
</div></div>
<script>
(function(){{var it=document.querySelectorAll(".announce-item"),b=document.querySelector(".announce-btn");if(it.length<2){{if(b)b.hidden=true;return;}}
var i=0,t=null,reduce=window.matchMedia&&matchMedia("(prefers-reduced-motion: reduce)").matches;
var P='<svg viewBox="0 0 14 14" aria-hidden="true"><rect x="3" y="2" width="3" height="10" fill="currentColor"/><rect x="8" y="2" width="3" height="10" fill="currentColor"/></svg>',
    G='<svg viewBox="0 0 14 14" aria-hidden="true"><path d="M3 2l9 5-9 5z" fill="currentColor"/></svg>';
function show(n){{it[i].classList.remove("is-on");i=(n+it.length)%it.length;it[i].classList.add("is-on");}}
function play(){{stop();t=setInterval(function(){{show(i+1);}},5000);b.dataset.paused="false";b.setAttribute("aria-label","Pause announcements");b.innerHTML=P;}}
function stop(){{if(t)clearInterval(t);t=null;}}
function pause(){{stop();b.dataset.paused="true";b.setAttribute("aria-label","Play announcements");b.innerHTML=G;}}
b.addEventListener("click",function(){{b.dataset.paused==="true"?play():pause();}});
var r=document.querySelector(".announce");r.addEventListener("mouseenter",function(){{if(b.dataset.paused!=="true")stop();}});
r.addEventListener("mouseleave",function(){{if(b.dataset.paused!=="true")play();}});
r.addEventListener("focusin",function(){{if(b.dataset.paused!=="true")stop();}});
if(reduce)pause();else play();}})();
</script>'''


def header(root, current, alt=None):
    cur = ' aria-current="page"'
    links, mlinks = nav_links(root, current, NAV)
    burger = lic("menu")
    return f'''<a class="skip" href="#main">Skip to content</a>
<div class="site-top">
{ticker(root)}
<header class="site-head">
<div class="wrap head-row">
{brand(root)}
<nav class="nav" aria-label="Main">{links}{f'<a class="lang-switch" href="{root}{alt or "hi/"}" hreflang="hi" lang="hi">हिंदी</a>' if HINDI_READY else ''}<a class="btn btn-solid" href="{href(root, 'contact')}">Request a quote</a></nav>
{f'<a class="lang-switch lang-mob" href="{root}{alt or "hi/"}" hreflang="hi" lang="hi">हिंदी</a>' if HINDI_READY else ''}
<details class="menu"><summary aria-label="Open menu">{burger}Menu</summary><nav class="menu-panel" aria-label="Menu">
<a href="{href(root, '')}"{cur if current in ('', 'home') else ''}>Home</a>{mlinks}<a href="{brochure_href(root, 'lime')}" download>Brochure (PDF)</a>
<div class="menu-contact"><a class="btn btn-line" href="tel:{PHONE_TEL}">{lic("phone")}Call</a><a class="btn btn-wa" href="{WHATSAPP}">{lic("message-circle")}WhatsApp</a></div>
<a class="btn btn-solid" href="{href(root, 'contact')}">Request a quote</a></nav></details>
</div>
</header>
</div>'''


def foot_compact(root, brand_html, links, wa_label, address):
    """one short footer for both languages: brand, main pages, contact, one legal line"""
    nav = "".join(f'<a href="{u}">{t}</a>' for t, u in links)
    return f'''<footer class="site-foot"><div class="wrap ft">
<div class="ft-top">{brand_html}<nav class="ft-nav" aria-label="Footer">{nav}</nav></div>
<div class="ft-end"><p><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a><a href="{WHATSAPP}">{wa_label}</a><a href="mailto:{EMAIL}">{EMAIL}</a></p>
<p class="ft-legal">© 2026 Calvara Labs &amp; Minerals · {address} · GSTIN {GSTIN}</p></div>
</div></footer>'''


def footer(root):
    links = [("Hydrated lime", href(root, "hydrated-lime")), ("Hydroxyapatite", href(root, "hydroxyapatite")), ("Industries", href(root, "industries")),
             ("Prices &amp; export", href(root, "export")), ("Articles", href(root, "guides")), ("Documents", href(root, "documents")),
             ("About", href(root, "about")), ("2027 calendar", href(root, "calendar")), ("Contact", href(root, "contact"))]
    return foot_compact(root, brand(root, dark=True), links, "WhatsApp", OFFICE)


def guides_strip(root, slugs, title="Buyer guides"):
    import guides as _g
    cards = "".join(f'<a class="nextup-card g-card" href="{href(root, "guides/" + k)}"><span class="g-min">{_g.BY_SLUG[k]["min"]} min read</span><h3>{_g.BY_SLUG[k]["h1"]}</h3><span class="go">Read the guide</span></a>' for k in slugs)
    return f'''<section class="section"><div class="wrap">
<div class="section-head"><h2>{title}</h2><p class="lede">Straight answers from our engineer. <a href="{href(root, 'guides')}">All guides</a></p></div>
<div class="nextup g-grid">{cards}</div>
</div></section>'''


def subnav(items, label="On this page"):
    links = "".join(f'<a href="#{i}">{t}</a>' for i, t in items)
    return f'''<nav class="subnav" aria-label="{label}"><div class="wrap subnav-in">{links}</div></nav>
<script>
addEventListener('DOMContentLoaded',function(){{
  var nav=document.querySelector('.subnav'); if(!nav||!('IntersectionObserver' in window)) return;
  var links=[].slice.call(nav.querySelectorAll('a')), map={{}}, vis={{}};
  links.forEach(function(a){{ var t=document.getElementById(a.hash.slice(1)); if(t) map[t.id]=a; }});
  function mark(id){{ links.forEach(function(a){{ var on=a===map[id]; a.classList.toggle('on',on); if(on){{ a.setAttribute('aria-current','true'); var r=a.getBoundingClientRect(), n=nav.querySelector('.subnav-in'); if(r.left<0||r.right>innerWidth) n.scrollTo({{left:a.offsetLeft-16,behavior:'smooth'}}); }} else a.removeAttribute('aria-current'); }}); }}
  var io=new IntersectionObserver(function(es){{ es.forEach(function(e){{ vis[e.target.id]=e.isIntersecting; }});
    var ids=Object.keys(map), cur=null; ids.forEach(function(id){{ if(vis[id]&&!cur) cur=id; }}); if(cur) mark(cur); }},{{rootMargin:'-35% 0px -55% 0px'}});
  Object.keys(map).forEach(function(id){{ io.observe(document.getElementById(id)); }});
}});
</script>'''


def cta_band(root, title="Ask for a sample of the grade you want", text="Tell us your use, monthly volume and the grade you have in mind. Our engineer replies with a sample.", product=""):
    # product pre-selects the dropdown on the contact form via its ?product= reader
    # a #hash, not ?query: Google treats ?product= as a separate page and indexed it instead of /contact/
    contact = href(root, 'contact') + (f"#product={quote(product)}" if product else "")
    return f'''<section class="cta-band"><div class="wrap cta-grid">
<div><h2>{title}</h2><p>{text}</p></div>
<div class="btn-row"><a class="btn btn-red" href="{contact}">Request a quote</a><a class="btn btn-wa" href="{WHATSAPP}">WhatsApp us</a></div>
</div></section>'''


ORG_LD = {
    "@context": "https://schema.org", "@type": "Organization", "name": "Calvara Labs & Minerals", "foundingDate": "2026", "founder": {"@type": "Person", "name": "Akshay Khadav", "url": "https://calvaralabs.com/about/akshay-khadav/"},
    "url": SITE + "/", "logo": SITE + "/assets/logo-512.png", "email": EMAIL, "telephone": PHONE_TEL,
    "address": {"@type": "PostalAddress", "streetAddress": "54 Patrakar Colony, Section 7 Extension, New Power House Road",
                "addressLocality": "Jodhpur", "addressRegion": "Rajasthan", "postalCode": "342003", "addressCountry": "IN"},
    "hasMap": MAPS,
    "description": "Hydrated lime (calcium hydroxide) in four grades, 80 to 92% Ca(OH)2, made at Ransigaon, Jodhpur, Rajasthan, India.",
}

# LocalBusiness entity (Jodhpur manufacturer) — attached to every page alongside ORG_LD
LOCAL_BUSINESS_LD = {
    "@context": "https://schema.org", "@type": "LocalBusiness",
    "name": "Calvara Labs & Minerals",
    "legalName": "Calvara Labs and Minerals",
    "url": SITE + "/", "telephone": PHONE_TEL, "email": EMAIL,
    "image": SITE + "/assets/logo-512.png",
    "address": {"@type": "PostalAddress", "streetAddress": "54 Patrakar Colony, Section 7 Extension, New Power House Road",
                "addressLocality": "Jodhpur", "addressRegion": "Rajasthan", "postalCode": "342003", "addressCountry": "IN"},
    "areaServed": "IN",
    "taxId": GSTIN,
    "description": "Manufacturer of hydrated lime (calcium hydroxide, CAS 1305-62-0, HSN 2522) and hydroxyapatite at its own plant in Ransigaon, Jodhpur, Rajasthan, India.",
    "foundingDate": "2026",
    "slogan": "Hydrated lime and hydroxyapatite, made in Jodhpur.",
}
if OFFICE_HOURS:
    # e.g. OFFICE_HOURS = (("Monday", "Friday", "09:30", "18:30"),)
    LOCAL_BUSINESS_LD["openingHoursSpecification"] = [
        {"@type": "OpeningHoursSpecification", "dayOfWeek": [d for d in days],
         "opens": o, "closes": c} for days, o, c in OFFICE_HOURS]
if PLANT_GEO:
    # e.g. PLANT_GEO = (26.42, 73.56)
    lat, lon = PLANT_GEO
    LOCAL_BUSINESS_LD["geo"] = {"@type": "GeoCoordinates", "latitude": lat, "longitude": lon}


def video_ld():
    """VideoObject for the plant clips shown on the home page."""
    clips = [
        ("plant-tour", "Inside the plant: kiln to lab", "Walk-through of the plant at Ransigaon, Jodhpur: kiln, raw-material stock, hydrators, classifier, bag and jumbo-bag packing and the plant lab.", "plant-tour-poster.jpg", 22),
        ("packing-dispatch", "Packing and dispatch", "Packing and dispatch at our Ransigaon plant: 25 to 40 kg bags and 900 kg jumbo bags, ready stock.", "packing-dispatch-poster.jpg", 14),
    ]
    return [
        {"@context": "https://schema.org", "@type": "VideoObject", "name": name, "description": desc,
         "thumbnailUrl": SITE + f"/assets/media/{poster}", "uploadDate": "2026-11-20",
         "duration": f"PT{sec}S", "contentUrl": SITE + f"/assets/media/{key}.mp4",
         "embedUrl": SITE + "/", "publisher": {"@type": "Organization", "name": "Calvara Labs & Minerals", "url": SITE + "/"}}
        for key, name, desc, poster, sec in clips]


def hero_preload(root):
    return ""   # the hero is an inline SVG scene now: nothing to preload


ISO_JS = """<script>
(function(){
var h=document.querySelector('.hero-iso'); if(!h) return;
var svg=h.querySelector('svg.iso'), tip=h.querySelector('.iso-tip'), world=h.querySelector('.hero-world');
var T=JSON.parse(h.getAttribute('data-tips'));
if(matchMedia('(prefers-reduced-motion: reduce)').matches && svg.pauseAnimations) svg.pauseAnimations();
function bump(el,c){ if(!el) return; el.classList.remove(c); requestAnimationFrame(function(){ requestAnimationFrame(function(){ el.classList.add(c); }); }); setTimeout(function(){el.classList.remove(c)},1000); }
var hideT;
function show(el,html){ var wr=world.getBoundingClientRect(), b=el.getBoundingClientRect(); tip.innerHTML=html; tip.hidden=false;
  var half=Math.min(tip.offsetWidth/2, wr.width/2), cx=b.left+b.width/2-wr.left, l=Math.max(half+4,Math.min(wr.width-half-4,cx));
  tip.style.left=l+'px'; tip.style.top=(b.top-wr.top)+'px'; tip.style.setProperty('--ar',(50+(cx-l)/tip.offsetWidth*100)+'%');
  clearTimeout(hideT); hideT=setTimeout(function(){tip.hidden=true},6500); }
var V=[].map.call(svg.querySelectorAll('.veh'),function(g){ var d=g.dataset; return {g:g,k:d.kind,ax:+d.ax,ay:+d.ay,bx:+d.bx,by:+d.by,off:+d.off,px:+d.px,py:+d.py,
  bed:g.querySelector('.tbed'),it:[].slice.call(g.querySelectorAll('.ld')),wh:[].slice.call(g.querySelectorAll('.wheel')),ex:g.querySelector('.exh'),hop:d.hop?svg.querySelector('.dust.'+d.hop):null,dist:0,lx:+d.ax,ly:+d.ay,st:''}; });
var CM=svg.querySelector('.crane-move'), crane=function(){};
if(CM){ var num=function(a){ return CM.dataset[a].split(',').map(Number); }, CB=num('b'), EX=num('ex'), EY=num('ey'), EZ=num('ez'), CZ=+CM.dataset.cz, PKk=num('pk');
  var boom=CM.querySelector('.cr-boom'), tipP=CM.querySelector('.cr-tip'), head=CM.querySelector('.cr-head'), hk=CM.querySelector('.cr-hook'), cb=CM.querySelector('.cr-cable'), bag=CM.querySelector('.cr-bag'), ready=svg.querySelector('.cr-ready'), PV=num('pv');
  var quad=function(a,b,w0,w1){ var dx=b[0]-a[0], dy=b[1]-a[1], l=Math.hypot(dx,dy)||1, nx=-dy/l, ny=dx/l; return 'M'+[[a[0]+nx*w0,a[1]+ny*w0],[b[0]+nx*w1,b[1]+ny*w1],[b[0]-nx*w1,b[1]-ny*w1],[a[0]-nx*w0,a[1]-ny*w0]].map(function(p){ return p[0].toFixed(1)+' '+p[1].toFixed(1); }).join('L')+'Z'; };
  var W=function(x,y,z){ x-=14; return [CB[0]+x*EX[0]+y*EY[0]+z*EZ[0], CB[1]+x*EX[1]+y*EY[1]+z*EZ[1]]; };
  var tf=function(e,q){ e.setAttribute('transform','translate('+q[0].toFixed(1)+' '+q[1].toFixed(1)+')'); };
  var DROP=[[13.11,3.35],[13.92,3.35]], ZR=2.3, ZP=.82+.02, ZD=.97+.81;
  crane=function(t,on){ var x=PKk[0], y=PKk[1], z=ZR, carry=false, rdy=1;
    if(on){ var i=Math.min(1,Math.floor(t/3.6)), u=(t-i*3.6)/3.6, d=DROP[i];
      if(u<.12){ z=ZR+(ZP-ZR)*E(u/.12); }
      else if(u<.18){ z=ZP; carry=true; rdy=0; }
      else if(u<.32){ z=ZP+(ZR-ZP)*E((u-.18)/.14); carry=true; rdy=0; }
      else if(u<.58){ var k=E((u-.32)/.26); x=PKk[0]+(d[0]-PKk[0])*k; y=PKk[1]+(d[1]-PKk[1])*k; carry=true; rdy=0; }
      else if(u<.72){ x=d[0]; y=d[1]; z=ZR+(ZD-ZR)*E((u-.58)/.14); carry=true; rdy=0; }
      else if(u<.86){ x=d[0]; y=d[1]; z=ZD+(ZR-ZD)*E((u-.72)/.14); rdy=u>.8?C((u-.8)/.06):0; }
      else { var k2=E((u-.86)/.14); x=d[0]+(PKk[0]-d[0])*k2; y=d[1]+(PKk[1]-d[1])*k2; } }
    var tip=W(x,y,CZ), hp=W(x,y,z), mid=[PV[0]+(tip[0]-PV[0])*.76, PV[1]+(tip[1]-PV[1])*.76];
    boom.setAttribute('d',quad(PV,mid,6.5,5)); tipP.setAttribute('d',quad(mid,tip,5.5,5)); tf(head,tip); tf(hk,hp); tf(bag,hp);
    cb.setAttribute('d','M'+tip[0].toFixed(1)+' '+(tip[1]+3).toFixed(1)+'L'+hp[0].toFixed(1)+' '+(hp[1]-2).toFixed(1));
    bag.style.opacity=carry?1:0; ready.style.opacity=rdy; };
}
var arm=svg.querySelector('.exc-arm'), pour=svg.querySelector('.pour'), FX={}; [].forEach.call(svg.querySelectorAll('.fx'),function(e){ FX[e.getAttribute('class').split(' ')[1]]=e; });
function pop(n){ var e=FX[n]; if(!e) return; e.classList.remove('pop'); void e.getBoundingClientRect(); e.classList.add('pop'); }
function E(t){ return t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2; } function C(v){ return v<0?0:v>1?1:v; }
function place(v,x,y,mv,now){ var bob=mv?Math.sin(now/55)*.6:Math.sin(now/120)*.35; v.dist+=Math.hypot(x-v.lx,y-v.ly); v.lx=x; v.ly=y;
  v.g.setAttribute('transform','translate('+x.toFixed(1)+' '+(y+bob).toFixed(1)+')'); var r=(v.dist*7)%360; v.wh.forEach(function(w){ w.setAttribute('transform','rotate('+r.toFixed(0)+')'); }); v.ex.style.opacity=mv?1:0; }
function items(v,f){ v.it.forEach(function(e,i){ var o=f(i); e.style.opacity=o[0]; e.style.transform='translate('+o[1]+'px,'+o[2]+'px)'; }); }
function tilt(v,a){ v.bed.setAttribute('transform','rotate('+a.toFixed(1)+' '+v.px+' '+v.py+')'); }
function flag(v,s,fn){ if(v.st!==s){ v.st=s; fn&&fn(); } }
function step(now){
  var T=now/1000;
  V.forEach(function(v){ var t=(T+v.off)%12, n=v.it.length;
    if(v.k==='bags'){ t=(T+v.off)%14;
      if(t<7.2){ place(v,v.ax,v.ay,false,now); v.g.style.opacity=1; tilt(v,0); items(v,function(i){ return [t>i*3.6+2.66?1:0,0,0]; }); flag(v,'load'); crane(t,true); }
      else if(t<10.8){ var k=Math.pow(C((t-7.2)/3.6),1.7); place(v,v.ax+(v.bx-v.ax)*k,v.ay+(v.by-v.ay)*k,true,now); v.g.style.opacity=k>.8?C(1-(k-.8)/.2):1; items(v,function(){return [1,0,0]}); flag(v,'go',function(){pop('fx-zoom')}); crane(0,false); }
      else if(t<12.4){ v.g.style.opacity=0; place(v,v.ax,v.ay,false,now); items(v,function(){return [0,0,0]}); flag(v,'gone'); crane(0,false); }
      else { v.g.style.opacity=C((t-12.4)/1.2); place(v,v.ax,v.ay,false,now); items(v,function(){return [0,0,0]}); flag(v,'back'); crane(0,false); }
      return; }
    var loadT=2.2;
    if(t<loadT){ place(v,v.ax,v.ay,false,now); tilt(v,0); items(v,function(i){ var a=.3+i*.48, d=C((t-a)/.25); return [d,0,(1-d)*-14]; });
      flag(v,'load',function(){ if(v.k==='stone'&&arm) arm.classList.add('scoop'); if(v.k==='lime'&&pour) pour.classList.add('on'); }); }
    else if(t<4.4){ var k=E((t-loadT)/2.2); place(v,v.ax+(v.bx-v.ax)*k,v.ay+(v.by-v.ay)*k,true,now); tilt(v,0); items(v,function(){return [1,0,0]});
      flag(v,'drive',function(){ if(arm&&v.k==='stone') arm.classList.remove('scoop'); if(pour&&v.k==='lime') pour.classList.remove('on'); if(v.k==='stone') pop('fx-vroom'); }); }
    else if(t<6.4){ var u=t-4.4; place(v,v.bx,v.by,false,now); tilt(v,u<.6?-30*E(u/.6):u<1.4?-30:-30*(1-E((u-1.4)/.6)));
      items(v,function(i){ var f=C((u-.55-i*.08)/.7); return [1-f,-16*f,-10*f]; });
      flag(v,'tip',function(){ setTimeout(function(){ if(v.hop){ v.hop.classList.remove('on'); void v.hop.getBoundingClientRect(); v.hop.classList.add('on'); } pop(v.k==='stone'?'fx-thud1':'fx-thud2'); },650); }); }
    else if(t<8.8){ var k2=E((t-6.4)/2.4); place(v,v.bx+(v.ax-v.bx)*k2,v.by+(v.ay-v.by)*k2,true,now); tilt(v,0); items(v,function(){return [0,0,0]}); flag(v,'back'); }
    else { place(v,v.ax,v.ay,false,now); items(v,function(){return [0,0,0]}); flag(v,'idle'); }
  });
  if(!heroVis){ heroRun=false; return; }
  if(!document.hidden) requestAnimationFrame(step); else setTimeout(function(){ requestAnimationFrame(step); },500);
}
/* start the film after the page has painted and settled, and run it only while the scene is on screen */
var heroVis=true, heroRun=false, heroReady=false;
function heroGo(){ if(heroReady && heroVis && !heroRun){ heroRun=true; requestAnimationFrame(step); } }
if('IntersectionObserver' in window){ new IntersectionObserver(function(es){ heroVis=es[0].isIntersecting; heroGo(); }).observe(h); }
if(!matchMedia('(prefers-reduced-motion: reduce)').matches){
  var heroStart=function(){ heroReady=true; heroGo(); };
  var heroIdle=function(){ ('requestIdleCallback' in window)?requestIdleCallback(heroStart,{timeout:1500}):setTimeout(heroStart,600); };
  if(document.readyState==='complete') heroIdle(); else addEventListener('load',heroIdle,{once:true});
}
else { V.forEach(function(v){ v.it.forEach(function(e){ e.style.opacity=1; }); }); }
var pan=h.querySelector('.scene-pan');
h._held=0;
if(pan && !matchMedia('(prefers-reduced-motion: reduce)').matches){ var mine=false, t0=performance.now();
  var hold=function(){ if(h._held!==Infinity) h._held=performance.now()+7000; }; ['touchstart','pointerdown','wheel'].forEach(function(ev){ pan.addEventListener(ev,hold,{passive:true}); });
  pan.addEventListener('scroll',function(){ if(!mine) hold(); },{passive:true});
  (function glide(now){ var m=pan.scrollWidth-pan.clientWidth;
    if(m>4 && now>h._held){ var x=(1-Math.cos((now-t0)/22000*2*Math.PI))/2*m; mine=true; pan.scrollLeft=x; requestAnimationFrame(function(){ mine=false; }); }
    else if(now<=h._held && h._held!==Infinity){ t0=now - Math.acos(1-2*(pan.scrollLeft/(m||1)))/(2*Math.PI)*22000; }
    requestAnimationFrame(glide); })(t0);
}
var rm=matchMedia('(prefers-reduced-motion: reduce)').matches;
var det=h.querySelector('.detail'), hint=h.querySelector('.iso-hint'), ORDER=['mine','kilns','hydrator','bagging','lab'], cur=-1, vbRaf=0;
function phone(){ return matchMedia('(max-width:899px)').matches; }
var wrap=svg.parentNode, zoomZ=1;
svg.style.transformOrigin='0 0';
function camTo(c,first){ if(rm){ svg.style.transition='none'; } else { svg.style.transition='transform '+(first?'.8s':'.7s')+' cubic-bezier(.2,0,0,1)'; }
  svg.style.transform=c?'translate('+c[0].toFixed(1)+'px,'+c[1].toFixed(1)+'px) scale('+c[2]+')':''; }
function target(st){ var g=svg.querySelector('.stn[data-st="'+st+'"][data-cx]'), v=svg.viewBox.baseVal, P=phone(), Z=P?1.9:1.9,
  W=svg.clientWidth, H=svg.clientHeight, k=W/v.width, px=(+g.dataset.cx-v.x)*k, py=(+g.dataset.cy-v.y)*k, cx=W*(P?.5:.3), cy=H*(P?.36:.5);
  return [cx-Z*px, cy-Z*py, Z]; }
function setPane(st,dir){ [].forEach.call(det.querySelectorAll('.dt-pane'),function(p){ var on=p.dataset.st===st; p.classList.toggle('on',on); p.classList.remove('in');
    if(on){ p.style.setProperty('--dx',(dir||0)*40+'px'); void p.offsetWidth; p.classList.add('in'); } });
  [].forEach.call(det.querySelectorAll('.dt-dots i'),function(d){ d.classList.toggle('on',d.dataset.st===st); });
  det.querySelector('.dt-prev').disabled=st===ORDER[0]; det.querySelector('.dt-next').disabled=st===ORDER[ORDER.length-1]; }
function openSt(st,ev){ tip.hidden=true; var i=ORDER.indexOf(st), first=cur<0, dir=first?0:(i>cur?1:-1); if(i===cur) return; cur=i;
  h._held=Infinity; h.classList.add('zoomed'); if(hint) hint.classList.add('gone');
  setPane(st,dir); camTo(target(st),first);
  if(first){ det.hidden=false; var r=det.getBoundingClientRect(), ox=ev&&ev.clientX?ev.clientX-r.left:r.width/2, oy=ev&&ev.clientY?ev.clientY-r.top:r.height/2;
    det.style.setProperty('--ox',ox+'px'); det.style.setProperty('--oy',oy+'px');
    requestAnimationFrame(function(){ requestAnimationFrame(function(){ det.classList.add('open'); }); }); }
  var g=svg.querySelector('.stn[data-st="'+st+'"]');
  if(st==='kilns'||st==='hydrator') bump(g,'burst'); if(st==='mine') bump(svg.querySelector('.exc-arm'),'dig'); if(st==='lab') bump(svg.querySelector('.crystal-tw'),'twirl'); }
function closeSt(){ if(cur<0) return; cur=-1; det.classList.remove('open'); h.classList.remove('zoomed'); camTo(null);
  setTimeout(function(){ if(cur<0) det.hidden=true; },520); h._held=performance.now()+2500; }
det.querySelector('.dt-x').addEventListener('click',closeSt);
det.querySelector('.dt-prev').addEventListener('click',function(){ if(cur>0) openSt(ORDER[cur-1]); });
det.querySelector('.dt-next').addEventListener('click',function(){ if(cur<ORDER.length-1) openSt(ORDER[cur+1]); });
document.addEventListener('keydown',function(e){ if(cur<0) return; if(e.key==='Escape') closeSt(); else if(e.key==='ArrowRight'&&cur<ORDER.length-1) openSt(ORDER[cur+1]); else if(e.key==='ArrowLeft'&&cur>0) openSt(ORDER[cur-1]); });
var tx=null, ty=null; det.addEventListener('touchstart',function(e){ tx=e.touches[0].clientX; ty=e.touches[0].clientY; },{passive:true});
det.addEventListener('touchend',function(e){ if(tx===null) return; var dx=e.changedTouches[0].clientX-tx, dy=e.changedTouches[0].clientY-ty; tx=null;
  if(dy>70&&Math.abs(dx)<50) closeSt(); else if(Math.abs(dx)>60&&Math.abs(dy)<50){ if(dx<0&&cur<ORDER.length-1) openSt(ORDER[cur+1]); if(dx>0&&cur>0) openSt(ORDER[cur-1]); } },{passive:true});
addEventListener('resize',function(){ if(cur>=0){ var s=svg.style.transition; camTo(target(ORDER[cur])); } });
h.addEventListener('click',function(e){ if(e.target.closest('.detail')) return;
  var gt=e.target.closest('.gtile'); if(gt){ bump(gt,'hop'); show(gt,T.g[gt.dataset.g]+' <a href="'+T.gl+'">'+T.gt+'</a>'); return; }
  var s=e.target.closest('.stn,.st-label'); if(s&&s.dataset.st){ openSt(s.dataset.st,e); return; }
  if(!e.target.closest('.iso-tip')) tip.hidden=true;
  if(cur>=0&&e.target.closest('svg.iso')) closeSt(); });
h.addEventListener('keydown',function(e){ if(e.key==='Enter'||e.key===' '){ var s=e.target.closest('.stn'); if(s&&s.dataset.st){ e.preventDefault(); openSt(s.dataset.st); } } });
if(!matchMedia('(prefers-reduced-motion: reduce)').matches && matchMedia('(pointer:fine)').matches){ var mt=false; h.addEventListener('pointermove',function(e){ if(mt) return; mt=true; requestAnimationFrame(function(){ mt=false;
  svg.style.setProperty('--mx',(e.clientX/innerWidth-.5).toFixed(3)); svg.style.setProperty('--my',(e.clientY/innerHeight-.5).toFixed(3)); }); }); }
})();
</script>"""


def iso_hero(copy_html, tips):
    """light hero with the looping supply-chain scene; copy_html is the inner markup of .hero-copy"""
    sys.path.insert(0, str(ROOT / "tools"))
    from iso_scene import chain_scene
    import iso_detail as D
    import html as _h
    tiles = "".join(f'<button type="button" class="gtile g{g}" data-g="{g}">{g}</button>' for g in ("92", "90", "85", "80"))
    return (f'<section class="hero hero-iso" data-tips="{_h.escape(json.dumps(tips, ensure_ascii=False))}"><div class="iso-pin"><div class="wrap hero-grid">'
            f'<div class="hero-copy">{copy_html}</div>'
            f'<div class="hero-world"><div class="scene-pan">{chain_scene(tips["st"])}</div>{D.panel(D.DET_HI if tips.get("lang") == "hi" else D.DET_EN, D.UI_HI if tips.get("lang") == "hi" else D.UI_EN)}<div class="grade-legend"><span>{tips["gh"]}</span>{tiles}</div><div class="iso-tip" hidden></div></div>'
            f'</div></div></section>{ISO_JS}')


ISO_TIPS_EN = {
    "st": {"mine": "Mine", "kilns": "Kilns", "hydrator": "Hydrator", "bagging": "Bagging &amp; dispatch", "lab": "Hydroxyapatite reactor", "fx": {"thud": "Thud!", "vroom": "Vroom!", "zoom": "Zoom!"}},
    "gh": "Four grades",
    "g": {"92": "<b>Grade 92</b>: at least 92 % Ca(OH)<sub>2</sub>, silica up to 1.06 %.",
          "90": "<b>Grade 90</b>: at least 90 % Ca(OH)<sub>2</sub>, silica up to 3 %.",
          "85": "<b>Grade 85</b>: at least 85 % Ca(OH)<sub>2</sub>, silica up to 5 %.",
          "80": "<b>Grade 80</b>: at least 80 % Ca(OH)<sub>2</sub>, silica up to 8 %."},
    "gl": "hydrated-lime/", "gt": "See all grades",
    "mine": "<b>1 Mine</b>: limestone is quarried and trucked to the plant.",
    "kiln": "<b>2 Kilns</b>: our kilns at Ransigaon burn the limestone into quicklime.",
    "hyd": "<b>3 Hydrator</b>: quicklime meets a measured dose of water and becomes hydrated lime, then it is milled and tested.",
    "cr": "<b>Hydroxyapatite reactor</b>: our second product, made in our own plant.", "crl": "hydroxyapatite/", "crt": "Read more",
}


HI_ALT = {"": "hi/", "hydrated-lime": "hi/hydrated-lime/", "contact": "hi/contact/", "hydroxyapatite": "hi/hydroxyapatite/", "export": "hi/export/", "about": "hi/about/", "calendar": "hi/calendar/"}  # English page -> Hindi page


def cal_sticker(root, lang, path):
    """flashy round sticker for the free 2027 calendar (all pages except the calendar page)"""
    if path in ("calendar", "hi/calendar") or path.endswith(".html"):
        return ""
    hi = lang == "hi"
    ring = ("मुफ़्त 2027 कैलेंडर ✦ हिंदी + English ✦" if hi else "FREE 2027 CALENDAR ✦ HINDI + ENGLISH ✦")
    t_title = "Calvara 2027 कैलेंडर" if hi else "Calvara 2027 calendar"
    t_sub = "हिंदी और English दोनों में। त्योहार, व्रत, पूर्णिमा और छुट्टियाँ।" if hi else "In Hindi and English. Festivals, vrats, purnima and holidays."
    t_view = "ऑनलाइन देखें" if hi else "View online"
    t_dl = "PDF डाउनलोड करें" if hi else "Download PDF"
    t_open = "मुफ़्त 2027 कैलेंडर" if hi else "Free 2027 calendar"
    t_close = "बंद करें" if hi else "Close"
    cal = f"{root}{'hi/' if hi else ''}calendar/"
    return f'''<div class="cal-stk" hidden>
<button type="button" class="cal-stk-btn" aria-expanded="false" aria-label="{t_open}">
<svg viewBox="0 0 120 120" aria-hidden="true"><defs><path id="stkr" d="M60 60m-45 0a45 45 0 1 1 90 0a45 45 0 1 1-90 0"/></defs>
<circle cx="63" cy="63" r="56" fill="#13202E"/><circle cx="60" cy="60" r="56" fill="#D9342D" stroke="#13202E" stroke-width="3"/>
<g class="stk-spin"><text font-size="12" font-weight="800" fill="#fff" font-family="Jost,Hind,system-ui,sans-serif"><textPath href="#stkr" textLength="280" lengthAdjust="spacingAndGlyphs">{ring}</textPath></text></g>
<circle cx="60" cy="60" r="31" fill="#FFF0A8" stroke="#13202E" stroke-width="2.5"/>
<rect x="44" y="44" width="32" height="30" rx="4" fill="#fff" stroke="#13202E" stroke-width="2"/><rect x="44" y="44" width="32" height="9" rx="3" fill="#13202E"/>
<path d="M51 40v8M69 40v8" stroke="#13202E" stroke-width="2.5" stroke-linecap="round"/>
<text x="60" y="68.5" text-anchor="middle" font-size="12" font-weight="800" fill="#D9342D" font-family="Jost,system-ui,sans-serif">2027</text></svg>
</button>
<div class="cal-stk-card" role="dialog" aria-label="{t_title}">
<button type="button" class="cal-stk-x" aria-label="{t_close}">&#215;</button>
<a class="cal-stk-thumb" href="{cal}"><img src="{root}calendar/cover-s.webp" alt="" width="420" height="594" loading="lazy"></a>
<div><b>{t_title}</b><p>{t_sub}</p>
<div class="cal-stk-acts"><a class="cal-stk-view" href="{cal}">{t_view}</a><a class="cal-stk-dl" href="{root}calendar/Calvara-Calendar-2027-A4.pdf" download>{lic("download")}{t_dl}</a></div></div>
</div></div>
<script>
(function(){{var s=document.querySelector('.cal-stk'); if(!s) return; var k='calstk-off', now=Date.now();
try{{ if(+localStorage.getItem(k)>now) return; }}catch(e){{}}
s.hidden=false; requestAnimationFrame(function(){{ s.classList.add('in'); }});
var b=s.querySelector('.cal-stk-btn');
b.addEventListener('click',function(){{ var o=!s.classList.contains('open'); s.classList.toggle('open',o); b.setAttribute('aria-expanded',o); }});
s.querySelector('.cal-stk-x').addEventListener('click',function(){{ s.classList.remove('open'); s.classList.add('gone'); try{{ localStorage.setItem(k, now+3*864e5); }}catch(e){{}} setTimeout(function(){{ s.hidden=true; }},400); }});
document.addEventListener('click',function(e){{ if(!s.contains(e.target)) {{ s.classList.remove('open'); b.setAttribute('aria-expanded',false); }} }});
}})();
</script>'''


WEBSITE_LD = {"@context": "https://schema.org", "@type": "WebSite", "name": "Calvara Labs & Minerals",
              "alternateName": ["Calvara Labs", "Calvara"], "url": SITE + "/", "inLanguage": ["en", "hi"]}


def meta_desc(s, n=160):
    """keep meta descriptions within what Google shows: whole sentences if they fit, else cut at a word"""
    import re as _re, html as _h
    plain = _h.unescape(_re.sub(r"<[^>]+>", "", s)).strip()
    if len(plain) <= n:
        return s
    out = ""
    for sent in _re.split(r"(?<=[.!?।])\s+", plain):
        if len(out) + len(sent) + (1 if out else 0) <= n:
            out = (out + " " + sent).strip()
        else:
            break
    if len(out) < 90:
        out = plain[:n - 1].rsplit(" ", 1)[0].rstrip(",;:—-") + "…"
    return _h.escape(out, quote=True)


def page(path, root, current, title, desc, body, extra_ld=None, noindex=False, lang="en", alt=None, head_html=None, foot_html=None, ui=None, og_image=None, head_extra=""):

    if 'class="page-head-grid"' in body and '<div class="mini-tile">' in body:
        n = path.count("industries/") and sum(map(ord, path)) % 4
        key = {"hydrated-lime": "stock", "hi/hydrated-lime": "stock", "hydroxyapatite": "lab-hotplate", "hi/hydroxyapatite": "lab-hotplate"}.get(path) or ("warehouse", "jumbo", "hydrators", "smallbag")[n]
        cap = {"stock": "Quicklime stock", "lab-hotplate": "Plant lab", "warehouse": "Packed stock", "jumbo": "Jumbo-bag line", "hydrators": "Hydrators", "smallbag": "Bag packing"}[key]
        if lang == "hi": cap = {"stock": "क्विकलाइम स्टॉक", "lab-hotplate": "प्लांट लैब", "warehouse": "तैयार स्टॉक", "jumbo": "जंबो बैग लाइन", "hydrators": "हाइड्रेटर", "smallbag": "बैग पैकिंग"}[key]
        body = re.sub(r'(<div class="mini-tile">.*?</div>)', lambda m: f'<div class="head-side">{m.group(1)}<figure><img src="{photo(key)}" alt="{cap}, {"रणसीगांव" if lang == "hi" else "Ransigaon plant"}" width="{img_size(key)[0]}" height="{img_size(key)[1]}" loading="lazy"><figcaption>{cap}, {"रणसीगांव" if lang == "hi" else "Ransigaon"}</figcaption></figure></div>', body, count=1, flags=re.S)
    canonical = SITE + "/" + (path + "/" if path and not path.endswith(".html") else "")
    ui = ui or {"wa": "Chat with Akshay on WhatsApp", "top": "Top", "top_label": "Back to top", "quote": "Quote", "quote_label": "Jump to the quote form"}
    if lang == "en" and alt is None and path in HI_ALT and HINDI_READY:
        alt = HI_ALT[path]
    if alt is not None and not noindex:
        # alt = the counterpart page's path (for EN pages the /hi/ path, for HI pages the EN path)
        en_url = (SITE + "/" + (path + "/" if path else "")) if lang == "en" else (SITE + "/" + alt if alt else SITE + "/")
        hi_url = SITE + "/" + alt if lang == "en" else canonical
        alts = (f'<link rel="alternate" hreflang="en" href="{en_url}">\n<link rel="alternate" hreflang="hi" href="{hi_url}">\n'
                f'<link rel="alternate" hreflang="x-default" href="{en_url}">')
    else:
        alts = ""
    desc = meta_desc(desc)
    ld = [ORG_LD, LOCAL_BUSINESS_LD] + ([WEBSITE_LD] if path == "" and lang == "en" else []) + (extra_ld if isinstance(extra_ld, list) else [extra_ld] if extra_ld else [])
    if path and path not in ("hi",) and not path.endswith(".html") and not noindex:
        # BreadcrumbList: Home > (Industries >) page, in the page's own language
        import html as _hm
        if lang == "hi":
            home_n, home_u, ind_n, ind_u = "मुख्य पृष्ठ", SITE + "/hi/", "उद्योग", SITE + "/hi/industries/"
            own = _hm.unescape(title.split("|")[0]).strip()
        else:
            home_n, home_u, ind_n, ind_u = "Home", SITE + "/", "Industries", SITE + "/industries/"
            known = {"hydrated-lime": "Hydrated lime", "export": "Prices & export", "hydroxyapatite": "Hydroxyapatite",
                     "documents": "Documents", "about": "About & quality", "contact": "Contact", "calendar": "2027 calendar",
                     "industries": "Industries", "guides": "Articles", "about/akshay-khadav": "Akshay Khadav"}
            slug = path.rsplit("/", 1)[-1]
            own = IND_CONTENT[slug]["title"] if path.startswith("industries/") and slug in IND_CONTENT else known.get(path, path.title())
            if path.startswith("guides/"):
                import guides as _g
                own = _g.BY_SLUG[slug]["h1"].split(":")[0]
        items = [(home_n, home_u)]
        if "industries/" in path:
            items.append((ind_n, ind_u))
        if path.startswith("guides/"):
            items.append(("Articles", SITE + "/guides/"))
        items.append((own, SITE + "/" + path + "/"))
        ld.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i, "name": n, "item": u} for i, (n, u) in enumerate(items, 1)]})
    html = f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canonical}">
{alts}
{'<meta name="robots" content="noindex">' if noindex else ''}
<meta property="og:type" content="website">
<meta property="og:site_name" content="Calvara Labs &amp; Minerals">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{SITE}/assets/{og_image or 'og.png'}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#13202E">
<meta name="format-detection" content="telephone=yes">
<link rel="icon" href="{root}favicon.svg" type="image/svg+xml">
<link rel="icon" href="{root}favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="{root}apple-touch-icon.png">
{head_extra}<link rel="preload" href="{root}assets/fonts/jost.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="{root}assets/fonts/plex-sans-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{root}assets/site.css">
<script type="speculationrules">{{"prefetch":[{{"where":{{"and":[{{"href_matches":"/*"}},{{"not":{{"href_matches":"/*.pdf"}}}}]}},"eagerness":"moderate"}}]}}</script>
<script type="application/ld+json">{json.dumps(ld if len(ld) > 1 else ld[0], ensure_ascii=False)}</script>
{f"""<script type="module" src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='{{"token": "{CF_BEACON_TOKEN}"}}'></script>""" if CF_BEACON_TOKEN else ""}
</head>
<body>
{head_html or header(root, current, alt)}
<main id="main">
{body}
</main>
{foot_html or footer(root)}
<a class="wa-float" href="{WHATSAPP}" aria-label="{ui['wa']}">{lic("message-circle")}</a>
{action_bar(root, lang, body)}
{helpers_js(lang)}
{wa_helper(lang)}
<script>
(function(){{
  var top=document.querySelector('.site-top'), menu=document.querySelector('.menu');
  var dds=[].slice.call(document.querySelectorAll('.nav .dd'));
  function ddClose(x){{ dds.forEach(function(d){{ if(d!==x){{ d.classList.remove('open'); d.querySelector('.dd-b').setAttribute('aria-expanded','false'); }} }}); }}
  dds.forEach(function(d){{ var b=d.querySelector('.dd-b');
    b.addEventListener('click',function(){{ var o=!d.classList.contains('open'); ddClose(d); d.classList.toggle('open',o); b.setAttribute('aria-expanded',o); }});
    d.addEventListener('keydown',function(e){{ if(e.key==='Escape'){{ ddClose(); b.focus(); }} }});
    d.addEventListener('focusout',function(e){{ if(!d.contains(e.relatedTarget)) ddClose(); }}); }});
  document.addEventListener('click',function(e){{ if(!e.target.closest('.nav .dd')) ddClose(); }});
  var t=document.querySelector('.ticker');
  if(t){{ var tb=t.querySelector('.ticker-btn');
    function tset(p){{ t.classList.toggle('is-paused',p); document.documentElement.classList.toggle('motion-paused',p); document.querySelectorAll('video.hero-bg').forEach(function(v){{ if(p) v.pause(); else if(v.dataset.ok) v.play().catch(function(){{}}); }}); tb.classList.toggle('is-paused',p); tb.setAttribute('aria-pressed',p); tb.setAttribute('aria-label',p?'Play moving text':'Pause moving text'); }}
    tb.addEventListener('click',function(){{ tset(!t.classList.contains('is-paused')); }});
    if(matchMedia('(prefers-reduced-motion: reduce)').matches) tset(true);
  }}
  var smooth=!matchMedia('(prefers-reduced-motion: reduce)').matches;
  function pad(){{ if(top){{ document.documentElement.style.scrollPaddingTop=(top.offsetHeight+12+(document.querySelector('.subnav')?56:0))+'px'; document.documentElement.style.setProperty('--toph', top.offsetHeight+'px'); }} }}
  pad(); addEventListener('resize',pad);
  var hv=document.querySelector('video.hero-bg');
  var cn=navigator.connection||{{}};
  if(hv && innerWidth>=900 && !matchMedia('(prefers-reduced-motion: reduce)').matches && !cn.saveData && !/(^|slow-)2g|3g/.test(cn.effectiveType||'')){{
    hv.dataset.ok='1'; if(hv.dataset.poster) hv.poster=hv.dataset.poster;
    var go=function(){{ hv.preload='auto'; hv.play().catch(function(){{}}); }};
    if(document.readyState==='complete') setTimeout(go,1500); else addEventListener('load',function(){{ setTimeout(go,1500); }});
    if('IntersectionObserver' in window) new IntersectionObserver(function(es){{ if(document.documentElement.classList.contains('motion-paused')) return; es[0].isIntersecting ? hv.play().catch(function(){{}}) : hv.pause(); }}).observe(hv);
    hv.addEventListener('playing',function(){{ hv.classList.add('is-on'); }});
  }}
  if(menu){{
    menu.addEventListener('click',function(e){{ if(e.target.closest('.menu-panel a')) menu.open=false; }});
    document.addEventListener('click',function(e){{ if(menu.open && !menu.contains(e.target)) menu.open=false; }});
    document.addEventListener('keydown',function(e){{ if(e.key==='Escape' && menu.open){{ menu.open=false; menu.querySelector('summary').focus(); }} }});
  }}
}})();
</script>
<script>
(function(){{
  if(matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  document.querySelectorAll('.broch').forEach(function(c,idx){{
    if(!c.querySelector('.book')) return;
    var hold=false, vis=false, timer=null, OPEN=3200, SHUT=1900;
    function cycle(open){{ clearTimeout(timer); if(!vis||hold) return;
      c.classList.toggle('is-open',open); timer=setTimeout(function(){{ cycle(!open); }}, open?OPEN:SHUT); }}
    function enter(){{ hold=true; clearTimeout(timer); c.classList.add('is-open'); }}
    function leave(){{ hold=false; cycle(false); }}
    c.querySelectorAll('a, .book').forEach(function(el){{
      el.addEventListener('mouseenter',enter); el.addEventListener('mouseleave',leave);
      el.addEventListener('focus',enter); el.addEventListener('blur',leave); }});
    if('IntersectionObserver' in window){{
      new IntersectionObserver(function(es){{ vis=es[0].isIntersecting; if(vis) timer=setTimeout(function(){{ cycle(true); }}, 400+idx*900); else {{ clearTimeout(timer); c.classList.remove('is-open'); }} }},{{threshold:.4}}).observe(c);
    }}
    document.addEventListener('visibilitychange',function(){{ if(document.hidden){{ clearTimeout(timer); }} else if(vis) cycle(true); }});
  }});
}})();
</script>
<script>
(function(){{
  var LOG='{LOG_URL}';
  function logE(o){{ if(!LOG) return; try{{ o.page=location.pathname; o.lang=document.documentElement.lang||'en';
    var b=new URLSearchParams(o); if(navigator.sendBeacon) navigator.sendBeacon(LOG,b); else fetch(LOG,{{method:'POST',body:b,mode:'no-cors',keepalive:true}}); }}catch(e){{}} }}
  document.addEventListener('click',function(e){{
    var a=e.target.closest && e.target.closest('a'); if(!a) return; var h=a.getAttribute('href')||'';
    var isWa=h.indexOf('wa.me/')>-1, isMail=h.indexOf('mailto:')===0; if(!isWa && !isMail) return;
    var m=''; try{{ m=decodeURIComponent(((h.split(/[?&](?:text|body)=/)[1])||'').split('&')[0]); }}catch(_){{}}
    var where=a.id||a.className||'link'; logE({{source:(isWa?'WhatsApp click':'Email click')+' · '+where, message:m}});
  }});
  document.querySelectorAll('form.form').forEach(function(f){{
    var hi=document.documentElement.lang==='hi', b=f.querySelector('button[type=submit]'), bt=b.textContent, busy=false;
    function failed(o){{
      var L=[hi?'नमस्ते अक्षय जी, मेरी पूछताछ:':'Hello Akshay, my enquiry:']; ['name','company','phone','email','product','grade','request','quantity','application','delivery','message'].forEach(function(k){{ if(o[k]) L.push(k.charAt(0).toUpperCase()+k.slice(1)+': '+o[k]); }});
      var t=encodeURIComponent(L.join('\\n')), n=f.querySelector('.qsent'); if(!n){{ n=document.createElement('div'); n.className='qsent full'; n.setAttribute('role','alert'); n.innerHTML='<b></b><p></p><div class="btn-row"><a class="btn btn-wa" target="_blank" rel="noopener"></a><a class="btn btn-line" target="_blank" rel="noopener"></a></div>'; f.appendChild(n); }}
      n.querySelector('b').textContent=hi?'पूछताछ नहीं भेजी जा सकी।':'We could not send that.'; n.querySelector('p').textContent=hi?'आपकी जानकारी यहीं है। इसे व्हाट्सऐप या Gmail से भेजें।':'Nothing you typed is lost. Send it on WhatsApp or Gmail instead.';
      var k=n.querySelectorAll('a'); k[0].textContent=hi?'व्हाट्सऐप पर भेजें':'Send on WhatsApp'; k[0].href='https://wa.me/{WA_NUM}?text='+t; k[1].textContent=hi?'Gmail में खोलें':'Open in Gmail'; k[1].href='https://mail.google.com/mail/?view=cm&fs=1&to={EMAIL}&su='+encodeURIComponent('Enquiry from calvaralabs.com')+'&body='+t;
      busy=false; b.disabled=false; b.textContent=bt; n.scrollIntoView({{block:'center'}});
    }}
    f.addEventListener('submit',function(e){{ e.preventDefault(); if(busy) return; var o={{source:'Contact form'}}, next='/thanks/', bot=false;
      new FormData(f).forEach(function(v,k){{ if(k==='_next') next=new URL(v).pathname; else if(k==='_honey') bot=!!v; else o[k]=v; }}); if(bot) return;
      busy=true; b.disabled=true; b.textContent=hi?'भेज रहे हैं…':'Sending…'; o.page=location.pathname; o.lang=document.documentElement.lang||'en';
      var c=new AbortController(), tm=setTimeout(function(){{ c.abort(); }},20000);
      fetch(LOG,{{method:'POST',body:new URLSearchParams(o),signal:c.signal}}).then(function(x){{ return x.text(); }}).then(function(x){{ clearTimeout(tm); if(x.trim()!=='ok') throw 0; location.href=next; }}).catch(function(){{ clearTimeout(tm); failed(o); }});
    }});
  }});
}})();
</script>
</body>
</html>
'''
    if path.endswith(".html"):
        dest = OUT / path
    elif path:
        dest = OUT / path / "index.html"
    else:
        dest = OUT / "index.html"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(html.replace('src="photos/', f'src="{root}assets/photos/'), encoding="utf-8")


def crumbs(root, name):
    return f'<nav class="crumbs" aria-label="Breadcrumb"><a href="{href(root, "")}">Home</a> / <span aria-current="page">{name}</span></nav>'


# ---------- building blocks ----------
def ladder():
    rows = ""
    for g, label, ca, _, _, si, _ in GRADES:
        pct = (int(g) - 70) / 22 * 100
        rows += f'<li><span class="g">{g}</span><span class="bar" aria-hidden="true"><i style="width:{pct:.0f}%;--row:{len(rows) and rows.count("<li>")}"></i></span><span class="si">silica ≤ {si}</span></li>'
    return f'''<div class="ladder" role="group" aria-label="Four hydrated lime grades">
<div class="ladder-head">Four grades<span>min. % Ca(OH)<sub>2</sub></span></div>
<ol>{rows}</ol>
<div class="ladder-foot">A higher grade means more active lime and less silica, so you dose less.</div>
</div>'''


def stats():
    return '''<div class="stats">
<div><b>4</b><span>purity grades, 80 to 92 %</span></div>
<div><b>92 %</b><span>top purity, Ca(OH)<sub>2</sub> min.</span></div>
<div><b>98.5 %</b><span>passes 200 mesh (92 grade)</span></div>
<div><b>25–40 kg</b><span>bags: 25, 30, 35 or 40 kg, palletised or non-palletised</span></div>
</div>'''


def helpers_js(lang):
    t = ({"sent": "WhatsApp खुल गया? बस भेजें दबाएँ।", "next": "अक्षय आमतौर पर उसी दिन जवाब देते हैं, सोमवार से शनिवार, सुबह 10 से रात 8 बजे।", "copy": "मैसेज कॉपी करें", "copied": "कॉपी हो गया", "msent": "क्या ईमेल ऐप खुला?", "mnext": "कुछ नहीं खुला तो इस डिवाइस में ईमेल ऐप सेट नहीं है। Gmail में खोलें, या मैसेज कॉपी करके akshaykhadav123@gmail.com पर भेजें।", "gmail": "Gmail में खोलें"} if lang == "hi" else
         {"sent": "WhatsApp open? Just press send there.", "next": "Akshay usually replies the same day, Monday to Saturday, 10 am to 8 pm. Nothing opened? Copy the message and send it any way you like.", "copy": "Copy message", "copied": "Copied",
          "msent": "Did your email app open?", "mnext": "If nothing happened, this device has no email app set up. Open it in Gmail, or copy the message and send it to akshaykhadav123@gmail.com.", "gmail": "Open in Gmail"})
    return """<script>
(function(){
  var T=__T__, K='calvara', d={}; try{ d=JSON.parse(localStorage.getItem(K)||'{}')||{}; }catch(e){}
  function save(){ try{ localStorage.setItem(K,JSON.stringify(d)); }catch(e){} }
  var G=['92','90','85','80'], CITY=['qb-port','qbh-where','wq-c','f-where'], QTY=['qb-qty','wq-q','f-qty'];
  function each(ids,f){ ids.forEach(function(i){ var e=document.getElementById(i); if(e) f(e); }); }
  function fire(e){ e.dispatchEvent(new Event('change',{bubbles:true})); }
  function setGrade(g,from){ if(G.indexOf(g)<0) return; d.g=g; save();
    document.querySelectorAll('input[name=grade][value="'+g+'"],input[name=wq-g][value="'+g+'"]').forEach(function(e){ if(e!==from&&!e.checked){ e.checked=true; fire(e); } });
    var s=document.getElementById('f-grade'); if(s&&s!==from) [].forEach.call(s.options,function(o){ if(o.text.indexOf(g)>-1&&s.value!==o.value) s.value=o.value; }); }
  function fill(ids,v,from){ each(ids,function(e){ if(e!==from&&(!e.value||from)){ e.value=v; if(!from) e.dispatchEvent(new Event('input',{bubbles:true})); } }); }
  if(d.g) setGrade(d.g); if(d.c) fill(CITY,d.c); if(d.q) fill(QTY,d.q);
  var busy=false;
  document.addEventListener('change',function(e){ if(busy) return; var t=e.target; if((t.name==='grade'||t.name==='wq-g')&&G.indexOf(t.value)>-1){ busy=true; setGrade(t.value,t); busy=false; }
    if(CITY.indexOf(t.id)>-1){ d.c=t.value.trim(); save(); } if(QTY.indexOf(t.id)>-1&&t.id!=='qbh-qty'){ d.q=t.value.trim(); save(); } });
  function copy(s,b){ var l=b.querySelector('span')||b, o=l.textContent; function ok(){ l.textContent=T.copied; b.classList.add('ok'); setTimeout(function(){ l.textContent=o; b.classList.remove('ok'); },1800); }
    if(navigator.clipboard&&isSecureContext) navigator.clipboard.writeText(s).then(ok,function(){}); else { var a=document.createElement('textarea'); a.value=s; document.body.appendChild(a); a.select(); try{ document.execCommand('copy'); ok(); }catch(e){} a.remove(); } }
  document.addEventListener('click',function(e){
    var g=e.target.closest('[data-grade]'); if(g) setGrade(g.dataset.grade);
    var c=e.target.closest('.copy-spec'); if(c){ var tb=document.querySelector('.spec-wide'); copy([].map.call(tb.rows,function(r){ return [].map.call(r.cells,function(x){ return x.textContent.replace(/[^!-~¡-￿]+/g,' ').trim(); }).join(String.fromCharCode(9)); }).join(String.fromCharCode(10)),c); }
    var w=e.target.closest('#qb-wa,#qbh-wa,#qb-mail,#qbh-mail'); if(w){ var m=w.id.indexOf('mail')>0, f=w.closest('form'), n=f.querySelector('.qsent'); if(!n){ n=document.createElement('div'); n.className='qsent'; n.setAttribute('role','status'); n.innerHTML='<b></b><p></p><div class="btn-row"><a class="btn btn-line" target="_blank" rel="noopener"></a><button type="button" class="btn btn-line"></button></div>'; n.querySelector('button').addEventListener('click',function(){ copy(n.msg,this); }); f.appendChild(n); }
      var u=new URL(w.href), k=n.querySelector('a'), q=u.searchParams; n.msg=q.get(m?'body':'text')||''; n.children[0].textContent=m?T.msent:T.sent; n.children[1].textContent=m?T.mnext:T.next; n.querySelector('button').textContent=T.copy; k.textContent=T.gmail; k.hidden=!m; k.style.display=m?'':'none';
      if(m) k.href='https://mail.google.com/mail/?view=cm&fs=1&to='+u.pathname+'&su='+encodeURIComponent(q.get('subject')||'')+'&body='+encodeURIComponent(n.msg); } });
})();
</script>""".replace("__T__", json.dumps(t, ensure_ascii=False))


def action_bar(root, lang, body):
    """phones only: Price, WhatsApp and Call in one slim bar (replaces the floating circle there)"""
    hi = lang == "hi"
    price = "#quote" if 'id="quote"' in body else (href(root, "hi/contact") if hi else href(root, "export") + "#quote")
    t = ("भाव पूछें", "व्हाट्सऐप", "कॉल करें", "जल्दी संपर्क") if hi else ("Get price", "WhatsApp", "Call", "Quick contact")
    return (f'<nav class="mbar" aria-label="{t[3]}"><a class="mb-p" href="{price}">{lic("indian-rupee")}{t[0]}</a>'
            f'<a class="mb-w" href="{WHATSAPP}">{lic("message-circle")}{t[1]}</a><a class="mb-c" href="tel:{PHONE_TEL}">{lic("phone")}{t[2]}</a></nav>')


def person_strip(hi=False):
    img = photo("akshay")
    t = (("अक्षय खदाव", "केमिकल इंजीनियर, IIT Bombay", "आमतौर पर उसी दिन जवाब। सोमवार से शनिवार, सुबह 10 से रात 8 बजे।") if hi else
         ("You’ll be talking to Akshay Khadav", "Chemical engineer, IIT Bombay", "Usually replies the same day. Monday to Saturday, 10 am to 8 pm."))
    return f'<div class="person"><img src="{img}" alt="Akshay Khadav" width="64" height="64"><p><b>{t[0]}</b><span>{t[1]}</span><span>{t[2]}</span></p></div>' if img else ""


def engineer(root, short=False):
    img = photo("akshay")
    av = f'<img class="avatar" src="{img}" alt="Akshay Khadav" loading="lazy" width="84" height="84" style="padding:0">' if img else '<span class="avatar" aria-hidden="true">AK</span>'
    more = "" if short else "<p>I am a chemical engineer from IIT&nbsp;Bombay and I lead Calvara Labs &amp; Minerals. When you write to us, you speak directly with me about chemistry, grades and dispatch, not with a call centre.</p>"
    return f'''<div class="engineer">{av}<div>
<blockquote>“Tell me about your process. I'll suggest the grade that fits, and send you a sample to prove it.”</blockquote>
<p class="eng-name"><b><a href="{root}about/akshay-khadav/">Akshay Khadav</a></b></p>
<p class="eng-cred">B.Tech Chemical Engineering, IIT Bombay</p>

{more}
<div class="btn-row"><a class="btn btn-wa" href="{WHATSAPP}">WhatsApp Akshay</a><a class="btn btn-ghost-light" href="tel:{PHONE_TEL}">Call {PHONE_DISPLAY}</a></div>
</div></div>'''


FILM_HI = {"kiln": ("भट्टी", "चूना पत्थर यहाँ क्विकलाइम बनता है।"), "stock": ("कच्चा माल", "क्विकलाइम छत के नीचे रखा जाता है।"),
           "hydrators": ("हाइड्रेटर", "नपे-तुले पानी से सूखा Ca(OH)<sub>2</sub> पाउडर बनता है।"), "classifier": ("क्लासिफ़ायर", "महीन पाउडर अलग, गिट्टी अलग।"),
           "smallbag": ("बैग पैकिंग", "25, 30, 35 या 40 किलो के बैग।"), "jumbo": ("जंबो बैग", "900 किलो के बैग, डस्ट कलेक्टर के नीचे।"),
           "warehouse": ("गोदाम", "छत के नीचे तैयार स्टॉक।")}


def plant_film(root, hi=False):
    """real plant photos as one wide strip you drag, swipe or step through; no autoplay"""
    items = [(k, t, d) for k, t, d in PLANT_STEPS] + [("warehouse", "Warehouse", "Packed lots under cover, waiting for a truck.")]
    li = ""
    for k, t, d in items:
        if hi: t, d = FILM_HI[k]
        w, h = img_size(k)
        li += f'<li><figure><img src="{photo(k)}" alt="{t}, {"रणसीगांव प्लांट" if hi else "Ransigaon plant"}" loading="lazy" width="{w}" height="{h}" draggable="false"><figcaption><b>{t}</b><span>{d}</span></figcaption></figure></li>'
    t = (("हमारा प्लांट, जैसा है वैसा", "रणसीगांव, जोधपुर में हमारे प्लांट की असली तस्वीरें। भट्टी से गोदाम तक।", "पिछली तस्वीर", "अगली तस्वीर") if hi else
         ("This is the plant", "Our own photos from Ransigaon, Jodhpur. Dusty, loud and working. Follow the lime from the kiln to the warehouse.", "Previous photo", "Next photo"))
    return f'''<section class="film" id="plant" aria-label="{t[0]}"><div class="wrap film-top"><div><h2>{t[0]}</h2><p>{t[1]}</p></div>
<div class="film-ctl"><button type="button" aria-label="{t[2]}" data-d="-1">{lic("chevron-left")}</button><button type="button" aria-label="{t[3]}" data-d="1">{lic("chevron-right")}</button></div></div>
<ol class="film-in" tabindex="0">{li}</ol><div class="wrap"><div class="film-bar" aria-hidden="true"><i></i></div></div></section>
<script>
(function(){{
  var s=document.querySelector('.film-in'); if(!s) return; var bar=document.querySelector('.film-bar i'), bs=document.querySelectorAll('.film-ctl button'), down=false, x0=0, l0=0;
  function upd(){{ var m=s.scrollWidth-s.clientWidth, f=s.clientWidth/s.scrollWidth, p=m>0?s.scrollLeft/m:0; bar.style.width=(f*100)+'%'; bar.style.transform='translateX('+(p*(1/f-1)*100)+'%)'; bs[0].disabled=s.scrollLeft<4; bs[1].disabled=s.scrollLeft>m-4; }}
  [].forEach.call(bs,function(b){{ b.addEventListener('click',function(){{ s.scrollBy({{left:b.dataset.d*(s.children[0].offsetWidth+14),behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'}}); }}); }});
  s.addEventListener('pointerdown',function(e){{ if(e.pointerType!=='mouse') return; down=true; x0=e.clientX; l0=s.scrollLeft; s.classList.add('drag'); }});
  addEventListener('pointermove',function(e){{ if(down) s.scrollLeft=l0-(e.clientX-x0); }});
  addEventListener('pointerup',function(){{ if(down){{ down=false; s.classList.remove('drag'); }} }});
  s.addEventListener('scroll',upd,{{passive:true}}); addEventListener('resize',upd); upd();
}})();
</script>'''


def quote_compare():
    """two quotes on a balance: price per tonne of useful Ca(OH)2. Numbers are the visitor's own; nothing about our price is implied."""
    def side(k, name):
        return (f'<fieldset class="qc-s"><legend>{name}</legend><div class="field"><label for="qc-p{k}"><span>Delivered price, ₹ per tonne</span></label><input id="qc-p{k}" type="text" inputmode="decimal" autocomplete="off"></div>'
                f'<div class="field"><label for="qc-g{k}"><span>Ca(OH)<sub>2</sub> on its certificate, %</span></label><input id="qc-g{k}" type="text" inputmode="decimal" autocomplete="off"></div><p class="qc-r" id="qc-r{k}"></p></fieldset>')
    return f'''<div class="qc" id="qc">{side("a", "Quote A")}
<div class="qc-m"><svg viewBox="0 0 220 150" aria-hidden="true"><path d="M110 34V132M78 138H142" class="qc-post"/><g class="qc-beam"><path d="M30 34H190" class="qc-bar"/><circle cx="110" cy="34" r="6" class="qc-hub"/>
<g class="qc-pan" style="transform-origin:30px 34px"><path d="M30 34L10 82M30 34L50 82" class="qc-str"/><path d="M6 82H54Q50 98 30 98Q10 98 6 82Z" class="qc-dish"/><path d="M17 82L20 58H40L43 82Z" class="qc-bag"/><text x="30" y="76">A</text></g>
<g class="qc-pan" style="transform-origin:190px 34px"><path d="M190 34L170 82M190 34L210 82" class="qc-str"/><path d="M166 82H214Q210 98 190 98Q170 98 166 82Z" class="qc-dish"/><path d="M177 82L180 58H200L203 82Z" class="qc-bag"/><text x="190" y="76">B</text></g></g></svg>
<p class="qc-v" aria-live="polite">Type in two quotes. The heavier side costs you more for the same work.</p><button type="button" class="qc-ex">Try it with made-up numbers</button></div>
{side("b", "Quote B")}</div>
<script>
(function(){{
  var q=document.getElementById('qc'); if(!q) return; var $=function(i){{ return document.getElementById(i); }}, V=q.querySelector('.qc-v'), start=V.textContent, inr=new Intl.NumberFormat('en-IN',{{maximumFractionDigits:0}});
  function num(i){{ return parseFloat($(i).value.replace(/[^0-9.]/g,'')); }}
  function tilt(a){{ q.style.setProperty('--tilt',a+'deg'); }}
  function calc(){{ var u={{}}, bad=false;
    ['a','b'].forEach(function(k){{ var p=num('qc-p'+k), g=num('qc-g'+k); u[k]=p>0&&g>0&&g<=100?p/(g/100):0; if(g>100) bad=true; $('qc-r'+k).innerHTML=u[k]?'<b>₹'+inr.format(u[k])+'</b> per tonne of Ca(OH)<sub>2</sub>':''; }});
    q.classList.remove('wa','wb'); if(!u.a||!u.b){{ tilt(0); V.textContent=bad?'Ca(OH)₂ can’t be more than 100 %.':start; return; }}
    var hi=Math.max(u.a,u.b), lo=Math.min(u.a,u.b), d=(hi-lo)/hi*100, w=u.a<u.b?'A':'B', l=w==='A'?'B':'A';
    if(d<.5){{ tilt(0); V.textContent='Level. Both cost about the same for the work they do.'; return; }}
    tilt((u.a>u.b?-1:1)*Math.min(4+d*.9,16)); q.classList.add(w==='A'?'wa':'wb');
    var lowTicket=num('qc-p'+w.toLowerCase())<=num('qc-p'+l.toLowerCase());
    V.innerHTML='<b>Quote '+w+' is '+d.toFixed(1)+' % cheaper</b> for the same work'+(lowTicket?'.':', even though its price per tonne is higher.'); }}
  q.addEventListener('input',calc);
  q.querySelector('.qc-ex').addEventListener('click',function(){{ $('qc-pa').value='10,000'; $('qc-ga').value='80'; $('qc-pb').value='11,000'; $('qc-gb').value='92'; calc(); }});
}})();
</script>'''


def plant_rail():
    items = ""
    for n, (key, title, text) in enumerate(PLANT_STEPS, 1):
        img = photo(key)
        media = f'<img src="{img}" alt="{title} at our Ransigaon plant" loading="lazy" width="452" height="460">' if img else ICON[STEP_ICON[key]]
        items += f'<li><div class="ph{"" if img else " ph-icon"}">{media}</div><h3><span class="n">{n}</span>{title}</h3><p>{text}</p></li>'
    return f'<ol class="rail">{items}</ol><p class="swipe-hint">Swipe to see all six steps.</p>'


def problems():
    rows = [
        ("Purity lower than promised", "You pay for 90 % and dose for 80 %, so consumption goes up.",
         "The grade is a guaranteed minimum", "The grade number is the minimum Ca(OH)<sub>2</sub> content, and every lot ships with a Certificate of Analysis."),
        ("Grit and silica", "Inert matter wears pumps and dosing lines and adds sludge.",
         "Silica capped for every grade", "Acid insoluble is held to 1.06 % in the 92 grade and capped for every grade, and fineness is up to 98.5 % through 200 mesh."),
        ("Lumps and moisture", "Damp lime cakes, blocks feeders and loses strength.",
         "Dry powder, sealed bags", "Moisture is limited to 0.5 to 2.0 % by grade, and the packing date is printed on every lot."),
        ("Every truck is different", "One good lot, then the next one upsets your process.",
         "Supplied to your approved sample", "We agree the specification against the sample you approved, and every lot is traceable by lot number."),
        ("Nobody to call", "A trader can't answer technical questions or fix a problem.",
         "A chemical engineer on the phone", "Akshay Khadav (IIT&nbsp;Bombay) answers technical questions directly."),
    ]
    out = "".join(f'<div class="pf-row"><div class="bad"><h3>{a}</h3><p>{b}</p></div><div class="good"><h3>{c}</h3><p>{d}</p></div></div>' for a, b, c, d in rows)
    return f'''<div class="pf">{out}</div>
<div class="promise"><b>CoA</b><p>Our promise: what the certificate says is what you get. If a lot does not meet the agreed specification, tell us. We will test it, explain it and put it right.</p></div>'''


def ranges():
    return '''<div class="ranges">
<div><span class="nums">92</span><h3>High-purity range</h3><p>Chemicals, ceramics and glass, drinking water and sugar refining.</p></div>
<div><span class="nums">90 · 85</span><h3>Standard range</h3><p>Water and wastewater, sugar, flue gas and chemicals.</p></div>
<div><span class="nums">80</span><h3>Bulk value</h3><p>Construction, steel, agriculture, paper and leather.</p></div>
</div>'''


def industries(root="../"):
    out = ""
    for name, use, gs in INDUSTRIES:
        chips = "".join(f'<li class="chip{" first" if i == 0 else ""}">{g}</li>' for i, g in enumerate(gs))
        out += f'<div>{lic(IND_ICON.get(name, "factory"), "ic ind-ic")}<h3>{name}</h3><p>{use}</p><ul class="chips" aria-label="Suggested grades, first is the starting grade">{chips}</ul><a class="ind-link" href="{href(root, "industries/" + IND_SLUG[name])}">Grade page for {name.lower()} →</a></div>'
    return f'<div class="inds">{out}</div>'


def spec_table():
    head = "".join(f'<th scope="col"><span class="gn">{g}</span>grade</th>' for g, *_ in GRADES)
    rows_def = [("Ca(OH)<sub>2</sub> content, min.", 2), ("Equivalent CaO (calculated)", 3), ("Moisture, max.", 4),
                ("Acid insoluble (silica), max.", 5), ("Passing 200 mesh (75 µm), min.", 6)]
    body = "".join(f'<tr><th scope="row">{label}</th>' + "".join(f'<td class="num">{g[i]}</td>' for g in GRADES) + "</tr>" for label, i in rows_def)
    table = f'<div class="table-box spec-table-wrap"><table class="spec-wide"><caption>Typical specification by grade</caption><thead><tr><th scope="col">Parameter</th>{head}</tr></thead><tbody>{body}</tbody></table></div>'
    cards = ""
    for g, label, ca, cao, moist, si, mesh in GRADES:
        cards += f'''<article class="gcard"><div class="gcard-top"><b>{g}</b><span>{label} grade</span></div>
<dl><div><dt>Ca(OH)<sub>2</sub>, min.</dt><dd>{ca}</dd></div><div><dt>Equivalent CaO</dt><dd>{cao}</dd></div><div><dt>Moisture, max.</dt><dd>{moist}</dd></div><div><dt>Silica (acid insoluble), max.</dt><dd>{si}</dd></div><div><dt>Passing 200 mesh, min.</dt><dd>{mesh}</dd></div></dl>
<p class="uses-line">{GRADE_USES[g]}</p></article>'''
    return table + f'<div class="grade-cards" aria-label="Grade specifications, swipe for more">{cards}</div><p class="swipe-hint">Swipe across to compare all four grades.</p>'


def common_props():
    return '''<div class="table-box"><table style="min-width:0"><caption>Same across all grades</caption><tbody>
<tr><th scope="row">Appearance</th><td>White to off-white</td></tr>
<tr><th scope="row">Form</th><td>Free-flowing powder</td></tr>
<tr><th scope="row">Bulk density (loose)</th><td class="num">450 to 550 kg/m³</td></tr>
<tr><th scope="row">pH, saturated, 25 °C</th><td class="num">approx. 12.4</td></tr>
<tr><th scope="row">Solubility in water, 20 °C</th><td class="num">approx. 1.7 g/L</td></tr>
<tr><th scope="row">CAS / HSN</th><td class="num">1305-62-0 / 2522</td></tr>
</tbody></table></div>'''


# Example results only: they show the format. Every view of the card says so. Never present them as a real lot.
COA_EXAMPLE = {   # grade: Ca(OH)2, equivalent CaO (= Ca(OH)2 x 0.757), moisture, acid insoluble, passing 200 mesh
    "92": ("92.8", "70.2", "0.5", "0.86", "99.1"),
    "90": ("91.2", "69.0", "0.7", "2.10", "98.6"),
    "85": ("86.4", "65.4", "1.1", "3.90", "96.3"),
    "80": ("81.5", "61.7", "1.4", "6.60", "92.4"),
}


def coa_sample():
    """Example certificate: grade tabs on top, results roll to the chosen grade; cycles by itself while on screen."""
    spec = {g: (f"≥ {ca}", cao, f"≤ {mo}", f"≤ {si}", f"≥ {me}") for g, _l, ca, cao, mo, si, me in GRADES}
    rows = ("Ca(OH)<sub>2</sub> content", "Equivalent CaO", "Moisture", "Acid insoluble", "Passing 200 mesh")
    first = GRADES[0][0]
    tabs = "".join(f'<button type="button" role="tab" class="coa-t g{g}" data-g="{g}" aria-selected="{"true" if g == first else "false"}" aria-label="Grade {g}">{g}</button>' for g, *_ in GRADES)
    body = "".join(f'<tr><th scope="row">{n}</th><td class="num coa-s">{spec[first][i]}</td><td class="num coa-r"><b>{COA_EXAMPLE[first][i]}</b> %{lic("check", "ic coa-ok")}</td></tr>' for i, n in enumerate(rows))
    data = html_escape(json.dumps({g: {"s": spec[g], "r": COA_EXAMPLE[g]} for g in spec}, ensure_ascii=False))
    return f'''<div class="coa coa-live" data-coa="{data}">
<div class="coa-head"><div class="coa-hd"><b>Certificate of Analysis</b><em>Example</em></div><span>Hydrated lime · Grade <i class="coa-g">{first}</i></span></div>
<div class="coa-bar"><div class="coa-tabs" role="tablist" aria-label="Choose a grade">{tabs}</div><button type="button" class="coa-p" aria-label="Pause">{lic("pause", "ic i-pause")}{lic("play", "ic i-play")}</button></div>
<div class="coa-prog" aria-hidden="true"><i></i></div>
<table><thead><tr><th scope="col">Parameter</th><th scope="col">Specification</th><th scope="col">Result</th></tr></thead><tbody>{body}</tbody></table>
<a class="coa-ask" data-far="../export/#quote" data-grade="{first}" href="#quote">Ask for grade <i class="coa-g">{first}</i></a>
<p class="coa-note">Example values, to show the format. Your lot ships with its own measured results.</p></div>
<script>
(function(){{
  var c=document.querySelector('.coa-live'); if(!c) return;
  var D=JSON.parse(c.dataset.coa), T=[].slice.call(c.querySelectorAll('.coa-t')), S=c.querySelectorAll('.coa-s'), R=c.querySelectorAll('.coa-r b'), bar=c.querySelector('.coa-prog i'), P=c.querySelector('.coa-p');
  var still=matchMedia('(prefers-reduced-motion: reduce)').matches, on=!still, seen=false, k=0, tm=0, raf=0;
  function show(i){{ k=(i+T.length)%T.length; var g=T[k].dataset.g, d=D[g];
    T.forEach(function(t,j){{ t.setAttribute('aria-selected', j===k); t.tabIndex=j===k?0:-1; }});
    [].forEach.call(c.querySelectorAll('.coa-g'),function(e){{ e.textContent=g; }}); var ak=c.querySelector('.coa-ask'); ak.dataset.grade=g; ak.setAttribute('href', document.getElementById('quote')?'#quote':ak.getAttribute('data-far')); c.style.setProperty('--gc', getComputedStyle(T[k]).getPropertyValue('--gc'));
    [].forEach.call(S,function(e,j){{ e.textContent=d.s[j]; }});
    var from=[].map.call(R,function(e){{ return parseFloat(e.textContent); }}), t0=performance.now(); cancelAnimationFrame(raf);
    if(still){{ [].forEach.call(R,function(e,j){{ e.textContent=d.r[j]; }}); return; }}
    c.classList.remove('hit');
    (function f(n){{ var u=Math.min((n-t0)/600,1), z=1-Math.pow(1-u,3);
      [].forEach.call(R,function(e,j){{ var q=(d.r[j].split('.')[1]||'').length; e.textContent=u<1?(from[j]+(parseFloat(d.r[j])-from[j])*z).toFixed(q):d.r[j]; }});
      if(u<1) raf=requestAnimationFrame(f); else c.classList.add('hit'); }})(t0); }}
  function run(){{ clearTimeout(tm); bar.style.animation='none'; if(!on||!seen||document.hidden) return; void bar.offsetWidth; bar.style.animation='coaBar 4.2s linear forwards'; tm=setTimeout(function(){{ show(k+1); run(); }},4200); }}
  function set(v){{ on=v; c.classList.toggle('paused',!v); P.setAttribute('aria-label',v?'Pause':'Play'); run(); }}
  T.forEach(function(t,i){{ t.addEventListener('click',function(){{ show(i); set(false); }});
    t.addEventListener('keydown',function(e){{ var s=e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0; if(!s) return; e.preventDefault(); show(i+s); set(false); T[k].focus(); }}); }});
  P.addEventListener('click',function(){{ set(!on); }});
  document.addEventListener('visibilitychange',run);
  if('IntersectionObserver' in window) new IntersectionObserver(function(e){{ seen=e[0].isIntersecting; run(); }},{{threshold:.4}}).observe(c); else seen=true;
  c.classList.add('hit'); set(on);
}})();
</script>'''


def bags():
    items = "".join(f'<li><b>{k} kg</b><span>Bag, liner, laminated</span></li>' for k in (25, 30, 35, 40))
    return f'<ul class="bags">{items}<li class="jumbo"><b>Pallets</b><span>Palletised or non-palletised</span></li></ul>'


# ---------- container load calculator ----------
# EXPORT BUYERS' FIRST QUESTION: "how many tonnes fit in my container?"
# No tonne figures are published until Akshay gives real measured loads. Fill LOADS with the
# real measured loads for each (box, packing) combination, then rebuild:
#   python source/build.py live
# bag_count is derived from tonnes × 1000 ÷ bag weight, so it stays right.
def container_calc(root):
    wa_base = wa("")  # base wa.me link, message appended by JS
    base = wa_base.split("?text=")[0]
    return f'''<div class="ccalc">
<div class="ccalc-ctrl">
<div class="field"><label for="cc-box">Container</label>
<select id="cc-box"><option value="20">20 ft</option><option value="40" selected>40 ft</option></select></div>
<div class="field"><label for="cc-pkg">Packing</label>
<select id="cc-pkg"><option value="bag-25">25 kg bags</option><option value="bag-30">30 kg bags</option>
<option value="bag-35">35 kg bags</option><option value="bag-40">40 kg bags</option><option value="jumbo">900 kg jumbo bags</option></select></div>
<div class="field"><label for="cc-pal">Pallets</label>
<select id="cc-pal"><option value="pal" selected>Palletised</option><option value="loose">Non-palletised</option></select></div>
</div>
<div class="ccalc-out">
<div><span class="ccalc-t" id="cc-t">–</span><small>approx. tonnes in the box</small></div>
<div><span class="ccalc-b" id="cc-b">–</span><small>approx. bags / jumbos</small></div>
<p class="ccalc-note" id="cc-note">Pick your container and packing, then send it on WhatsApp. Akshay confirms the exact load and your CIF price.</p>
</div>
<div class="ccalc-act"><a class="btn btn-wa" id="cc-wa" href="{base}">{lic("message-circle")}Get CIF price</a></div>
</div>
<script>
(function(){{
  // EDIT THESE with your real measured container loads (tonnes).
  // Real measured loads in tonnes go here, e.g. {{"20":{{"bags-pal":..,"bags-loose":..,"jumbo":..}},"40":{{..}}}}.
  // Until filled in, no tonnage is shown and the WhatsApp message asks Akshay to confirm the load.
  var LOADS = null;
  var BAG = {{ "bag-25": 25, "bag-30": 30, "bag-35": 35, "bag-40": 40, "jumbo": 900 }};
  var PAL = document.getElementById("cc-pal");
  function recalc(){{
    var box = document.getElementById("cc-box").value, pkg = document.getElementById("cc-pkg").value;
    var isJ = pkg === "jumbo", pal = isJ ? "pal" : PAL.value;
    var t = LOADS ? LOADS[box][isJ ? "jumbo" : ("bags-" + (pal === "pal" ? "pal" : "loose"))] : null;
    var n = t ? Math.round(t * 1000 / BAG[pkg]) : null;
    document.querySelector(".ccalc-out").classList.toggle("is-empty", !t);
    document.getElementById("cc-t").textContent = t ? t.toFixed(1) : "On request";
    document.getElementById("cc-b").textContent = t ? n + (isJ ? " jumbos" : " bags") : "Confirmed on WhatsApp";
    var msg = "Hello Akshay, please quote hydrated lime, CIF my port. "
      + "Container: " + box + " ft · Packing: " + (isJ ? "900 kg jumbo bags" : BAG[pkg] + " kg bags, " + (pal === "pal" ? "palletised" : "non-palletised"))
      + (t ? ". Estimated load: ~" + t.toFixed(1) + " t (about " + n + (isJ ? " jumbos" : " bags") + "). " : ". Please confirm how many tonnes fit. ")
      + "Grade: ___ · Port: ___ · Monthly volume: ___";
    document.getElementById("cc-wa").href = "{base}?text=" + encodeURIComponent(msg);
  }}
  ["cc-box","cc-pkg","cc-pal"].forEach(function(id){{ document.getElementById(id).addEventListener("change", recalc); }});
  document.getElementById("cc-pkg").addEventListener("change", function(){{ PAL.disabled = (this.value === "jumbo"); if(this.value==="jumbo") PAL.value="pal"; }});
  recalc();
}})();
</script>'''


def start_steps():
    return buy_steps([
        ("Tell us your use", "Share your application, monthly volume and the grade you have in mind."),
        ("Test a sample", "We send a sample and its CoA. You test it in your process or lab."),
        ("Approve and order", "We supply to the approved sample, with a CoA for every lot."),
    ])


def buy_steps(items):
    return f'<ol class="steps steps-{len(items)}">' + "".join(
        f'<li><span class="n">{n}</span><h3>{t}</h3><p>{p}</p></li>' for n, (t, p) in enumerate(items, 1)) + "</ol>"


def img_size(k):
    from PIL import Image
    with Image.open(ROOT / "src" / "photos" / PHOTOS[k]) as im:
        return im.size


def wide_photos():
    figs = [("jumbo-front", "900 kg jumbo bags in front of the processing plant"),
            ("jumbo-vs-bags", "Packed lots at the plant"),
            ("warehouse", "Covered warehouse with packed lots waiting for dispatch")]
    out = "".join(f'<figure><img src="{photo(k)}" alt="{c}" loading="lazy" width="{img_size(k)[0]}" height="{img_size(k)[1]}"><figcaption>{c}</figcaption></figure>' for k, c in figs if photo(k))
    return f'<div class="wide-photos">{out}</div>' if out else ""


def lab_photos():
    figs = [("lab-titration", "Titration: available Ca(OH)₂ content"), ("lab-balance", "Precision balance for the lime sugar test"),
            ("lab-hotplate", "Magnetic stirrer with hot plate: sample digestion and drying")]
    out = "".join(f'<figure><img src="{photo(k)}" alt="{c}" loading="lazy" width="{img_size(k)[0]}" height="{img_size(k)[1]}"><figcaption>{c}</figcaption></figure>' for k, c in figs if photo(k))
    return f'<div class="wide-photos lab-photos">{out}</div>' if out else ""


# Inserted into build.py: buyer-question components and the Prices & export page.
from urllib.parse import quote as _q

WA_NUM = "919892727068"


def wa(text):
    return f"https://wa.me/{WA_NUM}?text={_q(text)}"


WAQ_TXT = {
    "en": {"title": "Get a price on WhatsApp", "sub": "Pick what you need. We fill in the message, you press send.",
           "prod": "Product", "lime": "Hydrated lime", "hap": "Hydroxyapatite", "grade": "Grade", "unsure": "Not sure",
           "pack": "Packing", "packs": ["25 kg bags", "40 kg bags", "900 kg jumbo bags"], "hpacks": ["250 g sample", "1 kg", "5 kg", "25 kg"],
           "qty": "Quantity", "qph": "10 tonnes a month", "city": "Delivery city", "cph": "Ahmedabad", "send": "Open WhatsApp",
           "chat": "Just chat instead", "close": "Close",
           "hello": "Hello Akshay, please quote", "l_grade": "Grade", "l_pack": "Packing", "l_qty": "Quantity", "l_city": "Delivery to",
           "advise": "please advise", "tail": "Please share the price, lead time and spec sheet."},
    "hi": {"title": "व्हाट्सऐप पर भाव पाएँ", "sub": "अपनी ज़रूरत चुनें। मैसेज हम लिख देंगे, आप बस भेजें।",
           "prod": "उत्पाद", "lime": "हाइड्रेटेड लाइम", "hap": "हाइड्रॉक्सीएपेटाइट", "grade": "ग्रेड", "unsure": "पता नहीं",
           "pack": "पैकिंग", "packs": ["25 किलो बैग", "40 किलो बैग", "900 किलो जंबो बैग"], "hpacks": ["250 ग्राम सैंपल", "1 किलो", "5 किलो", "25 किलो"],
           "qty": "मात्रा", "qph": "10 टन महीना", "city": "डिलीवरी शहर", "cph": "अहमदाबाद", "send": "व्हाट्सऐप खोलें",
           "chat": "सीधे बात करें", "close": "बंद करें",
           "hello": "नमस्ते अक्षय जी, कृपया भाव बताएँ", "l_grade": "ग्रेड", "l_pack": "पैकिंग", "l_qty": "मात्रा", "l_city": "डिलीवरी",
           "advise": "आप सुझाएँ", "tail": "कृपया भाव, डिलीवरी समय और स्पेसिफ़िकेशन भेजें।"},
}


def wa_helper(lang="en"):
    t = WAQ_TXT.get(lang, WAQ_TXT["en"])
    def chips(name, opts, checked=0, cls=""):
        return f'<div class="qchips{cls}">' + "".join(
            f'<label class="qchip"><input type="radio" name="{name}" value="{o}"{" checked" if i == checked else ""}><span>{o}</span></label>'
            for i, o in enumerate(opts)) + "</div>"
    js_t = json.dumps({k: t[k] for k in ("hello", "l_grade", "l_pack", "l_qty", "l_city", "advise", "tail", "unsure", "hap")}, ensure_ascii=False)
    return f'''<dialog class="waq" id="waq" aria-labelledby="waq-h">
<form method="dialog" class="waq-in" onsubmit="return false">
<div class="waq-top"><h2 id="waq-h">{t["title"]}</h2><button class="waq-x" type="button" value="close" aria-label="{t["close"]}">{lic("x")}</button></div>
<p class="waq-sub">{t["sub"]}</p>
<fieldset><legend>{t["prod"]}</legend>{chips("wq-p", [t["lime"], t["hap"]])}</fieldset>
<fieldset class="wq-lime"><legend>{t["grade"]}</legend>{chips("wq-g", ["92", "90", "85", "80", t["unsure"]], 1)}</fieldset>
<fieldset class="wq-lime"><legend>{t["pack"]}</legend>{chips("wq-k", t["packs"])}</fieldset>
<fieldset class="wq-hap" hidden><legend>{t["pack"]}</legend>{chips("wq-h", t["hpacks"])}</fieldset>
<div class="waq-row"><div class="field"><label for="wq-q">{t["qty"]}</label><input id="wq-q" type="text" placeholder="{t["qph"]}"></div>
<div class="field"><label for="wq-c">{t["city"]}</label><input id="wq-c" type="text" autocomplete="address-level2" placeholder="{t["cph"]}"></div></div>
<a class="btn btn-wa waq-go" id="wq-go" href="{WHATSAPP}" target="_blank" rel="noopener">{lic("message-circle")}{t["send"]}</a>
<a class="waq-chat" href="{WHATSAPP}" target="_blank" rel="noopener">{t["chat"]}</a>
</form></dialog>
<script>
(function(){{var d=document.getElementById("waq"),b=document.querySelector(".wa-float");if(!d||!b||!d.showModal)return;var mb=document.querySelector(".mb-w");if(mb)mb.addEventListener("click",function(e){{e.preventDefault();b.click();}});var T={js_t};
function v(n){{var e=d.querySelector('input[name="'+n+'"]:checked');return e?e.value:""}}
function build(){{var hap=v("wq-p")===T.hap;d.querySelectorAll(".wq-lime").forEach(function(e){{e.hidden=hap}});d.querySelectorAll(".wq-hap").forEach(function(e){{e.hidden=!hap}});
var q=document.getElementById("wq-q").value.trim(),c=document.getElementById("wq-c").value.trim(),g=v("wq-g");
var P=v("wq-p");var L=[T.hello+" "+P.charAt(0).toLowerCase()+P.slice(1)+"."];if(!hap)L.push(T.l_grade+": "+(g===T.unsure?T.advise:g));L.push(T.l_pack+": "+(hap?v("wq-h"):v("wq-k")));
if(q)L.push(T.l_qty+": "+q);if(c)L.push(T.l_city+": "+c);L.push(T.tail);
document.getElementById("wq-go").href="https://wa.me/{WA_NUM}?text="+encodeURIComponent(L.join("\\n"))}}
var _rq=0;function later(){{if(_rq)return;_rq=requestAnimationFrame(function(){{_rq=0;build();}});}}d.addEventListener("input",later);d.addEventListener("change",later);build();
b.addEventListener("click",function(e){{if(e.metaKey||e.ctrlKey)return;e.preventDefault();d.showModal();d.classList.add("in")}});
function shut(){{d.classList.remove("in");setTimeout(function(){{d.close()}},180)}}
d.querySelector(".waq-x").addEventListener("click",shut);
d.addEventListener("click",function(e){{if(e.target===d)shut()}});
d.addEventListener("cancel",function(e){{e.preventDefault();shut()}});
document.getElementById("wq-go").addEventListener("click",function(){{setTimeout(shut,300)}});}})();
</script>'''


def quote_builder(root, heading=True, grade="90"):
    grades = ["92", "90", "85", "80", "Not sure"]
    def chips(name, opts, checked):
        return "".join(
            f'<label class="qchip"><input type="radio" name="{name}" value="{o}"{" checked" if o == checked else ""}><span>{o}</span></label>' for o in opts)
    head = '''<div class="section-head"><h2>Get a full quote in one message</h2><p class="lede">Tap your choices and send. Akshay replies with price, specification, container quantity, lead time and payment terms together.</p></div>''' if heading else ""
    return f'''{head}
<form class="qb" id="qb" onsubmit="return false">
<fieldset><legend>Grade</legend><div class="qchips">{chips("grade", grades, grade)}</div></fieldset>
<fieldset><legend>Packing</legend><div class="qchips">{chips("pack", ["25 kg bags", "30 kg bags", "35 kg bags", "40 kg bags", "900 kg jumbo bags"], "25 kg bags")}</div></fieldset>
<div class="qrow">
<div class="field"><label for="qb-port">Delivery city or port</label><input id="qb-port" type="text" placeholder="Surat, Kolkata or Mombasa"></div>
<div class="field"><label for="qb-qty">Quantity</label><input id="qb-qty" type="text" placeholder="20 tonnes a month"></div>
</div>
<details class="qmore"><summary>More options: pallets and price basis</summary>
<fieldset><legend>Pallets</legend><div class="qchips">{chips("pallet", ["Palletised", "Not palletised", "Not sure"], "Not sure")}</div></fieldset>
<fieldset><legend>Price basis</legend><div class="qchips">{chips("terms", ["Not sure", "Delivered in India", "Ex-works Jodhpur", "FOB India", "CFR", "CIF"], "Not sure")}</div></fieldset>
</details>
<div class="qactions">
<a class="btn btn-wa" id="qb-wa" href="{wa('Hello Akshay, please quote hydrated lime.')}">Send on WhatsApp</a>
<a class="btn btn-line" id="qb-mail" href="mailto:akshaykhadav123@gmail.com?subject=Hydrated%20lime%20quote%20request">Send by email</a>
</div>
<p class="qprev" aria-live="polite"><span>Your message:</span> <span id="qb-text"></span></p>
</form>
<script>
(function(){{var f=document.getElementById("qb");if(!f)return;
function v(n){{var e=f.querySelector('input[name="'+n+'"]:checked');return e?e.value:"";}}
function build(){{var port=document.getElementById("qb-port").value.trim(),qty=document.getElementById("qb-qty").value.trim();
var g=v("grade"),t=v("terms");var lines=["Hello Akshay, please quote hydrated lime.",
"Grade: "+(g==="Not sure"?"please advise":g),"Packing: "+v("pack")+(v("pallet")==="Not sure"?"":", "+v("pallet").toLowerCase()),
"Delivery: "+(port||"to discuss")+(t==="Not sure"?"":" ("+t+")"),"Quantity: "+(qty||"to discuss"),
"Please include container quantity, lead time, payment terms and the spec sheet."];
var msg=lines.join("\\n");document.getElementById("qb-text").textContent=lines.slice(1,5).join(" · ");
document.getElementById("qb-wa").href="https://wa.me/{WA_NUM}?text="+encodeURIComponent(msg);
document.getElementById("qb-mail").href="mailto:akshaykhadav123@gmail.com?subject="+encodeURIComponent("Hydrated lime quote: grade "+g+(port?", "+port:""))+"&body="+encodeURIComponent(msg);}}
var _rq=0;function later(){{if(_rq)return;_rq=requestAnimationFrame(function(){{_rq=0;build();}});}}f.addEventListener("change",later);f.addEventListener("input",later);build();}})();
</script>'''


ASKS = [
    ("Prices on your terms",
     "CIF or CFR to your port, FOB an Indian port, ex-works Jodhpur, or delivered to your site in India. Price per tonne for each grade.",
     "Hello Akshay, please send your price per tonne for hydrated lime, CIF my port. Grade: ___ Port: ___"),
    ("Palletised or not",
     "Bags loaded palletised and stretch-wrapped, or loose (non-palletised) for more tonnes per container. Tell us which you need.",
     "Hello Akshay, please quote hydrated lime palletised and non-palletised so I can compare. Grade: ___ Port: ___"),
    ("Bag type and size",
     "25, 30, 35 or 40 kg laminated bags with liner, PP bags or bags printed with your brand, palletised or non-palletised.",
     "Hello Akshay, which bag options do you have for hydrated lime? I need ___ kg bags."),
    ("Container quantity",
     "How many tonnes fit in a 20 ft or 40 ft container for your packing, and whether part loads are possible.",
     "Hello Akshay, how many tonnes of hydrated lime fit in a 20 ft and a 40 ft container with ___ kg bags?"),
    ("MOQ, capacity and lead time",
     "Minimum order, monthly supply we can commit to, stock on hand, production and dispatch time, and quote validity.",
     "Hello Akshay, please share MOQ, monthly capacity and lead time for hydrated lime grade ___."),
    ("Payment terms",
     "Tell us the terms you work with, such as advance TT, LC at sight or credit, and Akshay will confirm what we can offer.",
     "Hello Akshay, what payment terms do you offer for hydrated lime exports? We usually work with ___."),
    ("Spec sheet, CoA and SDS",
     "Technical data sheet for every grade, a Certificate of Analysis with each lot, and a Safety Data Sheet (MSDS).",
     "Hello Akshay, please send the TDS, a sample CoA and the SDS for hydrated lime grade ___."),
    ("Export documents",
     "Commercial invoice, packing list, certificate of origin and bill of lading, plus loading photos and the container seal number.",
     "Hello Akshay, which export documents do you provide with a hydrated lime shipment to ___?"),
    ("Supplier registration",
     "Send us your vendor or supplier registration form and we fill it in with our company and export details.",
     "Hello Akshay, we need you to complete our supplier registration form. Where should I send it?"),
    ("Your standard or spec",
     "Testing to EN 459-1, JIS R 9001 or your own spec, an independent lab report, or a finer mesh such as 325 mesh.",
     "Hello Akshay, can you supply hydrated lime to this specification: ___"),
    ("Samples available",
     "A sample of the grade you want with its CoA, sent by courier, with tracking details and sample paperwork shared.",
     "Hello Akshay, please send a sample of hydrated lime grade ___ to ___."),
    ("Plant visit or video call",
     "Visit our Ransigaon plant by appointment, or ask for a video call or recent photos of packing and loading.",
     "Hello Akshay, I would like a plant visit or video call to see your hydrated lime production."),
]


def asks_grid(limit=None):
    items = ASKS[:limit] if limit else ASKS
    cards = "".join(
        ask_card(t, d, m) for t, d, m in items)
    return f'<div class="asks">{cards}</div>'


def quote_builder_hap(root, heading=True):
    def chips(name, opts, checked, kind="radio"):
        return "".join(
            f'<label class="qchip"><input type="{kind}" name="{name}" value="{o}"{" checked" if (o in checked if isinstance(checked, list) else o == checked) else ""}><span>{o}</span></label>' for o in opts)
    head = '''<div class="section-head"><h2>Hydroxyapatite: request a sample or price</h2><p class="lede">Tap your choices and send. Akshay replies with price per kg, the TDS and sample CoA, and lead time.</p></div>''' if heading else ""
    return f'''{head}
<form class="qb" id="qbh" onsubmit="return false">
<fieldset><legend>Grade</legend><div class="qchips">{chips("hgrade", ["Micro, D50 3 to 8 µm", "Nano (in development)"], "Micro, D50 3 to 8 µm")}</div></fieldset>
<fieldset><legend>I want</legend><div class="qchips">{chips("hwant", ["250 g sample", "5 to 25 kg trial", "Regular supply", "Price only"], "250 g sample")}</div></fieldset>
<fieldset><legend>Use</legend><div class="qchips">{chips("huse", ["Toothpaste", "Tooth powder", "Tablets", "Cosmetics", "Lab / R&amp;D", "Other"], "Toothpaste")}</div></fieldset>
<fieldset><legend>Documents needed (tick any)</legend><div class="qchips">{chips("hdocs", ["TDS", "Sample CoA", "XRD", "Heavy metals", "Particle size"], ["TDS", "Sample CoA"], "checkbox")}</div></fieldset>
<div class="qrow">
<div class="field"><label for="qbh-where">City and country</label><input id="qbh-where" type="text" placeholder="Mumbai, India"></div>
<div class="field"><label for="qbh-qty">Quantity</label><input id="qbh-qty" type="text" placeholder="25 kg a month"></div>
</div>
<div class="qactions">
<a class="btn btn-wa" id="qbh-wa" href="{wa('Hello Akshay, I would like to ask about your hydroxyapatite.')}">Send on WhatsApp</a>
<a class="btn btn-line" id="qbh-mail" href="mailto:akshaykhadav123@gmail.com?subject=Hydroxyapatite%20enquiry">Send by email</a>
</div>
<p class="qprev" aria-live="polite"><span>Your message:</span> <span id="qbh-text"></span></p>
</form>
<script>
(function(){{var f=document.getElementById("qbh");if(!f)return;
function v(n){{var e=f.querySelector('input[name="'+n+'"]:checked');return e?e.value:"";}}
function all(n){{return Array.prototype.map.call(f.querySelectorAll('input[name="'+n+'"]:checked'),function(e){{return e.value;}}).join(", ");}}
function build(){{var w=document.getElementById("qbh-where").value.trim(),q=document.getElementById("qbh-qty").value.trim();
var lines=["Hello Akshay, I would like to ask about your hydroxyapatite.","Grade: "+v("hgrade"),"Request: "+v("hwant"),"Use: "+v("huse").replace("&amp;","&"),
"Documents: "+(all("hdocs")||"none yet"),"Delivery: "+(w||"to discuss"),"Quantity: "+(q||"to discuss"),"Please include price per kg and lead time."];
var msg=lines.join("\\n");document.getElementById("qbh-text").textContent=lines.slice(1,4).join(" · ");
document.getElementById("qbh-wa").href="https://wa.me/{WA_NUM}?text="+encodeURIComponent(msg);
document.getElementById("qbh-mail").href="mailto:akshaykhadav123@gmail.com?subject="+encodeURIComponent("Hydroxyapatite enquiry: "+v("hwant"))+"&body="+encodeURIComponent(msg);}}
var _rq=0;function later(){{if(_rq)return;_rq=requestAnimationFrame(function(){{_rq=0;build();}});}}f.addEventListener("change",later);f.addEventListener("input",later);build();}})();
</script>'''


HAP_ASKS = [
    ("Price per kg",
     "Prices for trial lots and regular supply, ex-works Jodhpur or delivered in India. Export prices on request.",
     "Hello Akshay, please send your hydroxyapatite price per kg for ___ kg (trial / regular)."),
    ("250 g sample",
     "A 250 g sample of the micro grade with its Certificate of Analysis, sent by courier with tracking.",
     "Hello Akshay, please send a 250 g hydroxyapatite sample to ___. Our use: ___"),
    ("TDS and test reports",
     "Technical data sheet and sample CoA. Tell us which reports you need (XRD, Ca/P, heavy metals, particle size) and Akshay confirms what is available for your lot.",
     "Hello Akshay, please send the hydroxyapatite TDS and sample CoA. We also need: ___"),
    ("Packs and capacity",
     "1, 5 and 25 kg packs. We make small lots today and scale with demand; ask for monthly capacity and lead time.",
     "Hello Akshay, what monthly hydroxyapatite quantity can you supply, and what is the lead time?"),
    ("Nano grade",
     "Nano grade (20 to 100 nm, rod-shaped, Ca/P 1.65 to 1.68, purity 99 % min) is in development. Ask Akshay for the expected timeline and to join the first sample list.",
     "Hello Akshay, please add us to the first sample list for nano hydroxyapatite. Our use: ___"),
    ("Regulatory documents",
     "Synthetic and animal-free. Tell us the documents your regulatory or QA team needs and Akshay confirms what we can provide.",
     "Hello Akshay, our QA team needs these documents for your hydroxyapatite: ___"),
]


def hap_asks_grid(short=False):  # short: leaves out what the quote form already asks
    cards = "".join(
        ask_card(t, d, m) for t, d, m in HAP_ASKS if not short or t in ("TDS and test reports", "Packs and capacity", "Regulatory documents"))
    return f'<div class="asks">{cards}</div>'


# Brochures shown at the top of the home page. Set "file" to a PDF in src/brochures/ to publish one;
# file None shows a "coming soon" card.
BROCHURES = {
    "lime": {"title": "Hydrated Lime Brochure", "file": "Calvara-Hydrated-Lime-Brochure-2026.pdf",
             "meta": "10 pages · PDF · 1.3 MB", "what": "All 4 grades and specs, plant photos, packing, export loading and CoA format."},
    "hap": {"title": "Hydroxyapatite Brochure", "file": "Calvara-Hydroxyapatite-Brochure-2026.pdf",
            "meta": "5 pages · PDF · 0.5 MB", "what": "Micro and nano grades, full specification, testing, and how to start with a 250 g sample."},
}


def brochure_href(root, key):
    f = BROCHURES[key]["file"]
    return f"{root}brochures/{f}" if f else None


def book(key, link, title, width=None, pages=7):
    """Brochure cover that opens like a book and flips through real pages (pages rendered from the PDF)."""
    p = lambda n: f"photos/book/{key}-p{n}.webp"
    n = (pages - 1) // 2  # number of leaves; the last odd page lies under them
    leaves = [(2 * k + 1, 2 * k + 2) for k in reversed(range(n))]  # bottom to top: (front, back); the cover is on top
    lv = "".join(f'<span class="leaf" style="--i:{n - 1 - i}"><img class="f" src="{p(f)}" alt="" loading="lazy"><img class="b" src="{p(b)}" alt="" loading="lazy"></span>'
                 for i, (f, b) in enumerate(leaves))
    return (f'<a class="broch-cover book" href="{link}" target="_blank" rel="noopener"{f' style="--w:{width}px"' if width else ''} aria-label="View the {title} online">'
            f'<span class="book-in"><img class="book-base" src="{p(2 * n + 1)}" alt="" loading="lazy">{lv}</span></a>')


def brochure_block(root):
    lime, hap = BROCHURES["lime"], BROCHURES["hap"]
    lh = brochure_href(root, "lime")
    hh = brochure_href(root, "hap")
    hap_btn = (f'<a class="btn btn-solid btn-view" href="{hh}" target="_blank" rel="noopener">{lic("eye")}View brochure</a><a class="btn btn-line" href="{hh}" download>{lic("download")}Download PDF</a>' if hh else
               f'<a class="btn btn-line" href="{wa("Hello Akshay, please send the hydroxyapatite TDS and a sample CoA.")}">Ask on WhatsApp</a>')
    return f'''<div class="brochures brochures-sm" aria-label="Brochures">
<div class="broch broch-main">
<div class="broch-stage">{book("lime", lh, "Hydrated Lime Brochure")}</div>
<div class="broch-body">
<p class="broch-kicker">Free download</p>
<h2 class="broch-title">{lime["title"]}</h2>
<p class="broch-what">{lime["what"]}</p>
<div class="btn-row"><a class="btn btn-red btn-view" href="{lh}" target="_blank" rel="noopener">{lic("eye")}View brochure</a><a class="btn btn-line" href="{lh}" download>{lic("download")}Download PDF</a></div>
<p class="broch-meta">{lime["meta"]}</p>
</div></div>
<div class="broch broch-hap{' broch-hap-live' if hh else ''}">
{f'<div class="broch-stage">{book("hap", hh, "Hydroxyapatite Brochure", pages=5)}</div>' if hh else ''}
<div class="broch-body">
<p class="broch-kicker">{'Free download' if hh else hap["meta"]}</p>
<h2 class="broch-title">{hap["title"]}</h2>
<p class="broch-what">{hap["what"]}</p>
<div class="btn-row">{hap_btn}</div>
{f'<p class="broch-meta">{hap["meta"]}</p>' if hh else ''}
</div></div>
</div>'''


# ---------- moving ticker and plant motion (home) ----------
TICKER_EXTRA = ["900 kg jumbo bags", "Talk directly to the engineer"]


def ticker(root):
    def link(target):
        pg, _, anchor = target.partition("#")
        return href(root, pg) + (f"#{anchor}" if anchor else "")
    items = "".join(f'<li><a href="{link(t)}"><b>{tag}</b> {txt} <span class="tk-go">{lbl}</span></a></li>'
                    for tag, txt, t, lbl in ANNOUNCEMENTS)
    items += "".join(f"<li>{t}</li>" for t in TICKER_EXTRA)
    return f'''<div class="ticker ticker-top" role="region" aria-label="Announcements">
<div class="ticker-view"><div class="ticker-track"><ul>{items}</ul><ul aria-hidden="true" inert>{items}</ul></div></div>
<button class="ticker-btn" type="button" aria-pressed="false" aria-label="Pause moving text">{lic("pause", "ic i-pause")}{lic("play", "ic i-play")}</button>
</div>'''


PROCESS_STEPS = [
    ("Kiln", "Rajasthan limestone is burnt to quicklime (CaO) and drawn out onto the conveyor."),
    ("Measured water", "Quicklime is fed to the hydrator with a metered flow of water."),
    ("Hydrator", "Quicklime is slaked into dry calcium hydroxide, Ca(OH)₂, in a rotating drum."),
    ("Classifier", "Fine powder passes on; grit and silica are dropped out, so fineness stays within the grade."),
    ("Packing", "25 to 40 kg bags and 900 kg jumbo bags, filled under a bag-filter dust collector."),
]



# ---------- home: "what are you looking for" tiles and the big process section ----------
def path_tiles(root):
    tiles = [
        ("ruler", "Grades and specs", "Compare 92, 90, 85 and 80: silica, moisture, fineness.", f"{href(root, 'hydrated-lime')}#spec"),
        ("indian-rupee", "Get a price", "Pick grade, packing and port. One message to Akshay.", "#quote"),
        ("factory", "How we make it", "From quicklime to a sealed bag, step by step.", "hydrated-lime/#process"),
        ("download", "Brochures (PDF)", "Hydrated lime and hydroxyapatite, free download.", "#brochure"),
        ("microscope", "Lab reports and certificates", "Independent test reports, GST and Udyam certificates.", href(root, "documents")),
        ("ship", "Export and containers", "CIF, CFR, FOB, palletised loading, documents.", href(root, "export")),
        ("hexagon", "Hydroxyapatite", "Animal-free HAP for toothpaste and cosmetics.", href(root, "hydroxyapatite")),
        ("message-circle", "Talk to the engineer", "WhatsApp Akshay, usually a same-day reply.", WHATSAPP),
    ]
    items = "".join(
        f'<a class="path" href="{u}">{lic(ic, "ic path-ic")}<span class="path-t">{t}</span><span class="path-d">{d}</span>{lic("arrow-right", "ic path-go")}</a>'
        for ic, t, d, u in tiles)
    return f'''<section class="paths-band" aria-labelledby="paths-h"><div class="wrap">
<h2 id="paths-h" class="paths-h">What are you looking for?</h2>
<nav class="paths" aria-label="Jump to">{items}</nav>
</div></section>'''


STORY_STEPS = [
    # title, what happens, what it means for you, spotlight box on the diagram (x, y, w, h in the 720 x 900 drawing)
    ("Quicklime from the kiln",
     "Limestone from the Jodhpur limestone belt is burnt to quicklime (CaO) and carried by conveyor to the hydrator.",
     "Good stone and a full burn set the ceiling for purity. Every grade starts here.", (70, 150, 420, 255)),
    ("Measured water",
     "Water is added in a measured amount: just enough to slake the quicklime into a dry powder, no more.",
     "Too little water leaves quicklime that heats up in your process; too much makes lumps. Moisture stays between 0.8 and 2.0 %.", (405, 145, 305, 250)),
    ("Hydrator",
     "Quicklime and water are mixed as they react. The reaction gives off heat and steam and forms calcium hydroxide.",
     "CaO + H<sub>2</sub>O → Ca(OH)<sub>2</sub> + heat. Fully hydrated lime is stable, safe to handle and easy to dose.", (15, 305, 590, 265)),
    ("Classifier",
     "Fine powder is carried on, while grit and coarse, silica-rich particles are separated out.",
     "This sets each grade's fineness (up to 98.5 % through 200 mesh) and keeps silica down to 1.06 % in grade 92.", (285, 535, 400, 205)),
    ("Packed and tested",
     "The powder is filled in 25, 30, 35 or 40 kg bags or 900 kg jumbo bags. Every lot is tested in our plant lab.",
     "You get the grade you approved, lot after lot, with a Certificate of Analysis on every dispatch.", (85, 722, 630, 175)),
]


def process_section(root):
    svg = (ROOT / "src" / "assets" / "media" / "process.svg").read_text(encoding="utf-8")
    boxes = ";".join(",".join(str(v) for v in b[3]) for b in STORY_STEPS)
    n = len(STORY_STEPS)
    slides = "".join(
        f'''<div class="sl" data-step="{i}" id="sl-{i}" role="group" aria-roledescription="slide" aria-label="Step {i} of {n}"{"" if i == 1 else " hidden"}>
<p class="sl-n">Step {i} of {n}</p><h3>{t}</h3><p>{d}</p>
<p class="sl-why"><b>What it means for you</b>{w}</p></div>'''
        for i, (t, d, w, _b) in enumerate(STORY_STEPS, 1))
    segs = "".join(f'<button type="button" class="seg" role="tab" data-go="{i}" aria-controls="sl-{i}" aria-label="Step {i}: {t}"><span>{t}</span><i><b></b></i></button>'
                   for i, (t, *_r) in enumerate(STORY_STEPS, 1))
    return f'''<section class="proc-show" id="process" aria-roledescription="carousel" aria-label="How we make your hydrated lime"><div class="wrap">
<div class="section-head"><h2>How we make your hydrated lime</h2><p class="lede">Five steps inside our plant at Ransigaon, Jodhpur. The slides play on their own; pause them or step through at your own pace.</p></div>
<div class="show" data-boxes="{boxes}">
<figure class="show-fig"><div class="show-media"><div class="show-zoom">{svg}<div class="spot" aria-hidden="true"><i class="spot-win"></i></div></div></div></figure>
<div class="show-panel">
<div class="segs" role="tablist" aria-label="Steps">{segs}</div>
<div class="slides" aria-live="off">{slides}</div>
<div class="show-ctl">
<button type="button" class="sc sc-prev" aria-label="Previous step">{lic("chevron-left")}</button>
<button type="button" class="sc sc-play" aria-label="Pause slideshow">{lic("pause", "ic i-pause")}{lic("play", "ic i-play")}<span class="sc-l">Pause</span></button>
<button type="button" class="sc sc-next" aria-label="Next step">{lic("chevron-right")}</button>
</div>
</div>
</div>
</div></section>
<script>
(function(){{
  var show=document.querySelector('.show'); if(!show) return;
  var DUR=7000, boxes=show.dataset.boxes.split(';').map(function(b){{return b.split(',').map(Number);}});
  var win=show.querySelector('.spot-win'), svg=show.querySelector('svg');
  var slides=[].slice.call(show.querySelectorAll('.sl')), segs=[].slice.call(show.querySelectorAll('.seg'));
  var live=show.querySelector('.slides'), btn=show.querySelector('.sc-play'), lab=btn.querySelector('.sc-l');
  var N=slides.length, cur=1, t0=0, elapsed=0, playing=!matchMedia('(prefers-reduced-motion: reduce)').matches, user=!playing, seen=false, hover=false, raf=0;
  function place(n){{ var p=8, b=boxes[n-1];
    win.style.left=((b[0]-p)/7.2)+'%'; win.style.top=((b[1]-p)/9)+'%'; win.style.width=((b[2]+2*p)/7.2)+'%'; win.style.height=((b[3]+2*p)/9)+'%'; win.classList.add('is-on'); zoom(); }}
  var zm=show.querySelector('.show-zoom'), mq=matchMedia('(max-width:860px)');
  function zoom(){{ if(!mq.matches){{ zm.style.transform=''; return; }} var W=zm.parentNode.clientWidth, H=zm.parentNode.clientHeight, u=W/720, b=boxes[cur-1], s=Math.min(W/(b[2]*u),H/(b[3]*u))*.93;
    var x=Math.min(0,Math.max(W-W*s,W/2-(b[0]+b[2]/2)*u*s)), y=Math.min(0,Math.max(H-900*u*s,H/2-(b[1]+b[3]/2)*u*s));
    zm.style.transform='translate('+x.toFixed(1)+'px,'+y.toFixed(1)+'px) scale('+s.toFixed(3)+')'; }}
  addEventListener('resize', zoom);
  function go(n, byUser){{ cur=(n-1+N)%N+1; elapsed=0; t0=performance.now();
    slides.forEach(function(s){{ var on=+s.dataset.step===cur; s.hidden=!on; if(on){{ s.classList.remove('in'); void s.offsetWidth; s.classList.add('in'); }} }});
    segs.forEach(function(g){{ var k=+g.dataset.go; g.classList.toggle('done', k<cur); g.classList.toggle('is-on', k===cur); g.setAttribute('aria-selected', k===cur); g.tabIndex=k===cur?0:-1; g.querySelector('b').style.transform=k<cur?'scaleX(1)':'scaleX(0)'; }});
    place(cur); if(byUser) live.setAttribute('aria-live','polite'); }}
  function running(){{ return playing && seen && !hover && !document.hidden; }}
  function tick(now){{ raf=0; if(!running()) return; var e=elapsed+(now-t0);
    var b=segs[cur-1].querySelector('b'); b.style.transform='scaleX('+Math.min(e/DUR,1)+')';
    if(e>=DUR){{ go(cur+1); }} raf=requestAnimationFrame(tick); }}
  function resume(){{ t0=performance.now(); if(!raf && running()) raf=requestAnimationFrame(tick); }}
  function hold(){{ if(raf){{ cancelAnimationFrame(raf); raf=0; elapsed+=performance.now()-t0; }} }}
  function setPlay(p){{ playing=p; show.classList.toggle('paused', !p); btn.setAttribute('aria-label', p?'Pause slideshow':'Play slideshow'); lab.textContent=p?'Pause':'Play';
    if(svg && svg.pauseAnimations){{ p?svg.unpauseAnimations():svg.pauseAnimations(); }}
    live.setAttribute('aria-live', p?'off':'polite'); p?resume():hold(); }}
  btn.addEventListener('click', function(){{ user=true; setPlay(!playing); }});
  show.querySelector('.sc-prev').addEventListener('click', function(){{ hold(); go(cur-1,1); resume(); }});
  show.querySelector('.sc-next').addEventListener('click', function(){{ hold(); go(cur+1,1); resume(); }});
  segs.forEach(function(g){{ g.addEventListener('click', function(){{ hold(); go(+g.dataset.go,1); resume(); }});
    g.addEventListener('keydown', function(e){{ var k=e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0; if(!k) return; e.preventDefault(); hold(); go(cur+k,1); resume(); segs[cur-1].focus(); }}); }});
  var panel=show.querySelector('.show-panel');
  panel.addEventListener('pointerenter', function(e){{ if(e.pointerType==='mouse'){{ hover=true; hold(); show.classList.add('hold'); }} }});
  panel.addEventListener('pointerleave', function(){{ if(hover){{ hover=false; show.classList.remove('hold'); resume(); }} }});
  var sx=0; show.addEventListener('touchstart', function(e){{ sx=e.touches[0].clientX; }}, {{passive:true}});
  show.addEventListener('touchend', function(e){{ var dx=e.changedTouches[0].clientX-sx; if(Math.abs(dx)>50){{ hold(); go(cur+(dx<0?1:-1),1); resume(); }} }}, {{passive:true}});
  document.addEventListener('visibilitychange', function(){{ document.hidden?hold():resume(); }});
  if('IntersectionObserver' in window){{ new IntersectionObserver(function(es){{ seen=es[0].isIntersecting; seen?resume():hold(); }},{{threshold:.35}}).observe(show); }} else seen=true;
  go(1); setPlay(playing);
}})();
</script>'''




def motion_section(root):
    svg = (ROOT / "src" / "assets" / "media" / "process.svg").read_text(encoding="utf-8")
    arch = (ROOT / "src" / "assets" / "jharokha.svg").read_text(encoding="utf-8").replace("<svg ", "<svg class=\"arch\" ", 1)
    steps = "".join(f'<li><span class="n">{i + 1}</span><div><h3>{t}</h3><p>{d}</p></div></li>'
                    for i, (t, d) in enumerate(PROCESS_STEPS))
    def vid(key, title, text, cls=""):
        m = f"{root}assets/media/{key}"
        return f'''<figure class="reel {cls}">
<div class="reel-media"><video muted loop playsinline preload="none" data-poster="{m}-poster.jpg" aria-label="{title}"><source src="{m}.webm" type="video/webm"><source src="{m}.mp4" type="video/mp4"></video>

<button class="reel-btn" type="button" aria-label="Pause {title.lower()}">{lic("pause", "ic i-pause")}{lic("play", "ic i-play")}</button></div>
<figcaption><b>{title}</b>{text}</figcaption></figure>'''
    return f'''<section class="section motion"><div class="wrap">
<div class="section-head"><h2>See how your lime is made</h2><p class="lede">From quicklime to a sealed bag at our plant in Ransigaon, Jodhpur. Plant visits are welcome by appointment.</p></div>
<div class="featured lattice">
<div class="featured-grid">
<div class="featured-media">
<figure class="reel reel-svg">{arch}<div class="reel-media">{svg}
<button class="reel-btn" type="button" aria-label="Pause process animation">{lic("pause", "ic i-pause")}{lic("play", "ic i-play")}</button></div>
<figcaption><b>The process</b>Quicklime and measured water become dry hydrated lime.</figcaption></figure>
</div>
<div class="featured-legend">
<h3>Five steps, one roof</h3>
<ol class="featured-steps">{steps}</ol>
<p class="featured-note"><b>Why you should care:</b> because the same plant runs the kiln, the hydrator and the lab, every lot can be tested and shipped with its own Certificate of Analysis.</p>
</div>
</div>
<div class="featured-proof reels"><b>Watch the plant run</b>
<div class="reels-duo">{vid("plant-tour", "Inside the plant", "Kiln, hydrators, classifier, packing and the plant lab.")}{vid("packing-dispatch", "Packing and dispatch", "25 to 40 kg bags and 900 kg jumbo bags, ready stock.")}</div>
</div>
</div>
</div></section>
<script>
(function(){{
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  function setBtn(b, paused){{ b.classList.toggle('is-paused', paused); b.setAttribute('aria-label', (paused ? 'Play ' : 'Pause ') + b.getAttribute('aria-label').replace(/^(Play|Pause) /,'')); }}
  document.querySelectorAll('.reel').forEach(function(r){{
    var v = r.querySelector('video'), s = r.querySelector('.reel-media > svg'), b = r.querySelector('.reel-btn'), user = false;
    if(v && v.dataset.poster){{ if('IntersectionObserver' in window){{ var po=new IntersectionObserver(function(es){{ if(es[0].isIntersecting){{ v.poster=v.dataset.poster; po.disconnect(); }} }},{{rootMargin:'600px 0px'}}); po.observe(r); }} else v.poster=v.dataset.poster; }}
    function play(){{ if(v){{ var p=v.play(); if(p&&p.catch)p.catch(function(){{}}); }} if(s) s.unpauseAnimations(); setBtn(b,false); }}
    function stop(){{ if(v) v.pause(); if(s) s.pauseAnimations(); setBtn(b,true); }}
    b.addEventListener('click', function(){{ user = true; if(b.classList.contains('is-paused')) play(); else stop(); }});
    if(reduce || (navigator.connection && navigator.connection.saveData)){{ stop(); return; }}  // honour Data Saver: stay on the poster, tap Play to run the clip
    if('IntersectionObserver' in window){{
      new IntersectionObserver(function(es){{ es.forEach(function(e){{ if(user) return; if(e.isIntersecting) play(); else stop(); }}); }}, {{threshold:.35}}).observe(r);
    }} else play();
  }});
}})();
</script>'''


# ---------- large moving text bands (decorative; the same facts are in the page text) ----------
MQ_HOME = ["Four grades", "80 to 92 % Ca(OH)<sub>2</sub>", "Tested every lot", "CoA with every dispatch", "Made in Jodhpur, Rajasthan", "Sample first"]
MQ_IND = [n for n, _, _ in INDUSTRIES]
MQ_EXPORT = ["CIF", "CFR", "FOB India", "Ex-works Jodhpur", "Delivered in India", "20 ft and 40 ft containers", "Palletised or non-palletised", "25, 30, 35 or 40 kg bags"]
MQ_HAP = ["Animal-free", "Toothpaste", "Tooth powder", "Toothpaste tablets", "Cosmetics", "Laboratory and research", "Micro grade, D50 3–8 µm", "Nano grade in development"]
MQ_ABOUT = ["Our own plant", "Ransigaon, Jodhpur", "Kiln", "Hydrators", "Classifier", "Plant lab", "CoA every lot", "Run by an engineer"]


def marquee(items, size="lg", reverse=False, speed=None):
    lis = "".join(f"<li>{t}</li>" for t in items) * 2
    cls = f"mq mq-{size}" + (" mq-rev" if reverse else "")
    sty = f' style="--d:{speed}s"' if speed else ""
    return f'<div class="{cls}" aria-hidden="true"{sty}><div class="mq-track"><ul>{lis}</ul><ul>{lis}</ul></div></div>'



def product_ld(name, desc, url, category, extra=None):
    # ChemicalSubstance, not Product: Google's product snippets require a price or reviews,
    # and without them Search Console reports an error. We sell on quote, so describe the substance.
    d = {"@context": "https://schema.org", "@type": "ChemicalSubstance", "name": name, "description": desc, "category": category,
         **({"alternateName": ["Calcium hydroxide", "Slaked lime", "Lime powder", "Chuna"], "identifier": "CAS 1305-62-0"} if name.startswith("Hydrated lime") else {}),
         "brand": {"@type": "Brand", "name": "Calvara Labs & Minerals"},
         "manufacturer": {"@type": "Organization", "name": "Calvara Labs & Minerals", "url": SITE},
         "url": f"{SITE}/{url}"}
    if extra:
        extra = dict(extra)
        if "hasVariant" in extra:
            extra["isRelatedTo"] = extra.pop("hasVariant")
        d.update(extra)
        for v in d.get("isRelatedTo", []):
            v["@type"] = "ChemicalSubstance"
    d.pop("brand", None)
    d.pop("category", None)
    d["chemicalComposition"] = "Ca(OH)2" if name.startswith("Hydrated lime") else "Ca10(PO4)6(OH)2"
    return d



def author_page():
    root = "../../"
    import guides as _g
    gl = "".join(f'<li><a href="{href(root, "guides/" + g["slug"])}">{g["h1"]}</a></li>' for g in _g.GUIDES)
    body = f'''
<section class="page-head"><div class="wrap">
<nav class="crumbs" aria-label="You are here"><a href="{href(root, '')}">Home</a> / <a href="{href(root, 'about')}">About</a> / <span aria-current="page">Akshay Khadav</span></nav>
<div class="prose" style="gap:16px;max-width:760px">
<h1>Akshay Khadav</h1>
<p class="lede">Chemical engineer (B.Tech, IIT Bombay). Leads Calvara Labs &amp; Minerals, which makes hydrated lime and hydroxyapatite at its plant in Ransigaon, Jodhpur, Rajasthan.</p>
</div>
</div></section>
<section class="section"><div class="wrap split stretch">
<div class="prose">
<h2>What he works on</h2>
<ul>
<li>Lime burning, hydration and air classification for four hydrated lime grades, 80 to 92 % Ca(OH)<sub>2</sub></li>
<li>Quality control: available lime by titration, moisture, acid insolubles and fineness on every lot</li>
<li>Matching lime grades to water treatment, sugar, chemical, steel and construction processes</li>
<li>Synthesis of hydroxyapatite</li>
</ul>
<img class="fill-img" src="{photo("lab-titration")}" alt="Titration in the plant lab" loading="lazy" width="494" height="431">
</div>
<div class="prose">
<h2>Guides he has written</h2>
<ul>{gl}</ul>
</div>
</div></section>
<section class="section section-tint"><div class="wrap">{engineer(root)}</div></section>
{cta_band(root)}'''
    ld = {"@context": "https://schema.org", "@type": "ProfilePage", "mainEntity": AUTHOR_LD, "url": f"{SITE}/about/akshay-khadav/"}
    page("about/akshay-khadav", root, "about", "Akshay Khadav, Chemical Engineer (IIT Bombay) | Calvara Labs",
         "Akshay Khadav is a chemical engineer from IIT Bombay who leads Calvara Labs & Minerals, maker of hydrated lime and hydroxyapatite in Jodhpur, Rajasthan.", body, ld)


AUTHOR_LD = {"@type": "Person", "@id": "https://calvaralabs.com/about/akshay-khadav/#person", "name": "Akshay Khadav",
             "jobTitle": "Chemical engineer", "url": "https://calvaralabs.com/about/akshay-khadav/",
             "alumniOf": {"@type": "CollegeOrUniversity", "name": "Indian Institute of Technology Bombay", "sameAs": "https://www.iitb.ac.in/"},
             "worksFor": {"@type": "Organization", "name": "Calvara Labs & Minerals", "url": "https://calvaralabs.com/"},
             "knowsAbout": ["Hydrated lime", "Calcium hydroxide", "Quicklime", "Lime kilns", "Hydroxyapatite", "Water treatment chemistry", "Chemical engineering"]}


def documents():
    root = "../"
    def doc_cards(docs):
        cards = ""
        for d in docs:
            f = f"{root}documents/{d['file']}"
            ver = f'<a class="doc-verify" href="{d["verify"][1]}" target="_blank" rel="noopener">{d["verify"][0]}</a>' if d.get("verify") else ""
            cards += f'''<article class="doc">
    <a class="doc-thumb" href="{f}" target="_blank" rel="noopener"><img src="photos/{d['thumb']}.webp" alt="{d['title']}, first page" loading="lazy" width="360" height="466"></a>
    <div class="doc-body"><h3>{d['title']}</h3><p>{d['what']}</p>
    <div class="btn-row"><a class="btn btn-solid" href="{f}" download>{lic("download")}Download PDF</a><a class="btn btn-line" href="{f}" target="_blank" rel="noopener">View</a></div>
    <p class="doc-meta">{d['meta']}</p>{ver}</div></article>'''
        return cards
    cards = doc_cards(DOCUMENTS)
    labs = doc_cards(LAB_REPORTS)
    req = "".join(f'<article class="ask">{lic("file-text", "ic ask-ic")}<h3>{t}</h3><p>{w}</p><a class="ask-cta" href="{wa(m)}">{lic("message-circle", "ic")}Ask Akshay on WhatsApp</a></article>' for t, w, m in DOCS_ON_REQUEST)
    body = f'''
<section class="page-head"><div class="wrap">
{crumbs(root, "Documents")}
<h1>Documents</h1>
<p class="lede">Company and product documents your purchase or quality team may ask for. Download them here, or ask Akshay for anything not listed.</p>
</div></section>
<section class="section"><div class="wrap">
<div class="section-head"><h2>Company registration</h2><p class="lede">Calvara Labs and Minerals is registered for GST and is a registered MSME (Udyam). We also hold an Importer-Exporter Code for export; the certificate is sent on request.</p></div>
<div class="docs">{cards}</div>
</div></section>
<section class="section section-tint" id="lab-reports"><div class="wrap">
<div class="section-head"><h2>Independent lab test reports</h2><p class="lede">Hydrated lime samples we sent to an outside laboratory in Jodhpur. Each report is shown in full, exactly as issued. The lab's contact details are printed on it if you want to confirm it with them.</p></div>
<div class="docs">{labs}</div>
<p class="doc-note">As the lab states on each report: results refer only to the sample tested, and no endorsement of products is implied. Every lot you buy ships with its own Certificate of Analysis.</p>
</div></section>
<section class="section"><div class="wrap cal-promo"><a href="{href(root, 'calendar')}"><img src="{root}calendar/cover-s.webp" alt="Calvara Labs 2027 calendar cover" width="420" height="594" loading="lazy"></a><div><h2>Calvara Labs 2027 calendar</h2><p class="lede">A free printable calendar with Hindu festivals, Marwari observances, purnima, moon phases and holidays.</p><a class="btn btn-solid" href="{href(root, 'calendar')}">See the calendar</a></div></div></section>
<section class="section"><div class="wrap">
<div class="section-head"><h2>Product documents on request</h2><p class="lede">Sent the same day on WhatsApp or email, matched to your grade.</p></div>
<div class="asks">{req}</div>
</div></section>
{cta_band(root)}'''
    page("documents", root, "documents", "Company Documents: GST, IEC, Udyam, Lab Reports | Calvara",
         f"Calvara Labs and Minerals company documents: GST registration (GSTIN {GSTIN}), Importer-Exporter Code (IEC), Udyam MSME registration and lab test reports.", body, og_image="og-documents.png")



CAL_PAGES = [("cover", "Cover"), ("2026-12", "December 2026")] + [(f"2027-{m:02d}", n + " 2027") for m, n in enumerate(
    ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"], 1)] + [("2027-glance", "2027 at a glance")]

CAL_JS = """<script>
(function(){var d=document.querySelector('.cal-view'),im=d.querySelector('img'),nm=d.querySelector('.cv-name'),T=[].slice.call(document.querySelectorAll('.cal-tile')),i=0;
function load(n){i=(n+T.length)%T.length;var t=T[i];im.src=t.dataset.big;im.alt=t.dataset.name;nm.textContent=t.dataset.name;}
function open(n){load(n);var r=T[i].getBoundingClientRect();d.style.setProperty('--fx',(r.left+r.width/2-innerWidth/2)+'px');d.style.setProperty('--fy',(r.top+r.height/2-innerHeight/2)+'px');d.style.setProperty('--fs',(r.width/Math.min(innerWidth*.92,560)).toFixed(3));d.showModal();requestAnimationFrame(function(){requestAnimationFrame(function(){d.classList.add('in');});});}
function close(){d.classList.remove('in');setTimeout(function(){d.close();},300);}
T.forEach(function(t,n){t.addEventListener('click',function(){open(n);});});
d.querySelector('.cv-x').onclick=close;d.querySelector('.cv-prev').onclick=function(){load(i-1);};d.querySelector('.cv-next').onclick=function(){load(i+1);};
d.addEventListener('click',function(e){if(e.target===d)close();});d.addEventListener('cancel',function(e){e.preventDefault();close();});
d.addEventListener('keydown',function(e){if(e.key==='ArrowRight')load(i+1);if(e.key==='ArrowLeft')load(i-1);});
var x0=null;im.addEventListener('touchstart',function(e){x0=e.touches[0].clientX;},{passive:true});im.addEventListener('touchend',function(e){if(x0===null)return;var dx=e.changedTouches[0].clientX-x0;x0=null;if(Math.abs(dx)>50)load(i+(dx<0?1:-1));},{passive:true});
})();
</script>"""



MONTH_NAMES = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]


HI_MONTHS = ["जनवरी", "फ़रवरी", "मार्च", "अप्रैल", "मई", "जून", "जुलाई", "अगस्त", "सितंबर", "अक्टूबर", "नवंबर", "दिसंबर"]
HI_WD = ["सोम", "मंगल", "बुध", "गुरु", "शुक्र", "शनि", "रवि"]


def fest_section(lang="en"):
    from cal_data import FEST, HI_NAMES
    hi = lang == "hi"
    rows = ""
    for (y, m) in sorted(FEST):
        items = []
        seen = set()
        for d, n in FEST[(y, m)]:
            if (d, n) in seen:
                continue
            seen.add((d, n))
            dt = datetime.date(y, m, d)
            wd = HI_WD[dt.weekday()] if hi else dt.strftime("%a")
            items.append(f'<li><time datetime="{y}-{m:02d}-{d:02d}"><b>{d}</b> {wd}</time><span>{HI_NAMES.get(n, n) if hi else n}</span></li>')
        rows += f'<div class="fest-m"><h3>{(HI_MONTHS if hi else MONTH_NAMES)[m-1]} {y}</h3><ul>{"".join(items)}</ul></div>'
    if hi:
        return f'''<section class="section" id="festivals"><div class="wrap">
<div class="section-head"><h2>2027 के त्योहार और छुट्टियाँ</h2><p class="lede">कैलेंडर में छपे मुख्य हिंदू त्योहार, राजस्थानी और मारवाड़ी पर्व, और राष्ट्रीय व राजपत्रित छुट्टियाँ। * वाली तारीख़ें चाँद दिखने पर निर्भर हैं।</p></div>
<div class="fest">{rows}</div>
</div></section>'''
    return f'''<section class="section" id="festivals"><div class="wrap">
<div class="section-head"><h2>Festivals and holidays in 2027</h2><p class="lede">The main Hindu festivals, Rajasthani and Marwari observances, and national and gazetted holidays printed on the calendar. Dates marked * depend on the sighting of the moon.</p></div>
<div class="fest">{rows}</div>
</div></section>'''


def fest_faq_ld():
    from cal_data import FEST
    want = ["Makar Sankranti", "Maha Shivaratri", "Holi (Dhulandi)", "Ram Navami", "Raksha Bandhan", "Janmashtami", "Ganesh Chaturthi", "Dussehra", "Karwa Chauth", "Diwali, Lakshmi Puja"]
    qa = []
    for w in want:
        for (y, m), items in sorted(FEST.items()):
            hit = [d for d, n in items if n == w and y == 2027]
            if hit:
                dt = datetime.date(y, m, hit[0])
                name = w.split(" (")[0].split(",")[0]
                qa.append({"@type": "Question", "name": f"When is {name} in 2027?",
                           "acceptedAnswer": {"@type": "Answer", "text": f"{name} falls on {dt.strftime('%A')}, {dt.day} {MONTH_NAMES[dt.month-1]} 2027, as printed in the Calvara Labs 2027 calendar (dates as per the New Delhi panchang)."}})
                break
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": qa}


def calendar_page():
    root = "../"
    tiles = ""
    for i, (k, n) in enumerate(CAL_PAGES):
        lazy = "eager" if i < 4 else "lazy"
        tiles += (f'<li><button type="button" class="cal-tile" data-big="{k}-l.webp" data-name="{n}" aria-label="Open {n}">'
                  f'<img src="{k}-s.webp" alt="Calvara Labs calendar page: {n}" width="420" height="594" loading="{lazy}"></button><span>{n}</span></li>')
    body = f"""
<section class="page-head"><div class="wrap">
{crumbs(root, "2027 Calendar")}
<h1>Hindu calendar 2027: free PDF in Hindi and English</h1>
<p class="lede">December 2026 to December 2027, with Hindu festivals and vrats, Marwari observances, purnima and amavasya, moon phases, and national and bank holidays. Black and white, made to print. Free to download.</p>
<div class="btn-row"><a class="btn btn-solid" href="Calvara-Calendar-2027-A4.pdf" download>{lic("download")}Download A4 (PDF)</a><a class="btn btn-line" href="Calvara-Calendar-2027-A3.pdf" download>{lic("download")}Download A3 wall size (PDF)</a></div>
<p class="cal-note">15 pages: cover, December 2026, January to December 2027, and the year at a glance. Print A4 at the office, or A3 at a print shop for the wall.</p>
</div></section>
<section class="section section-tint"><div class="wrap">
<ul class="cal-grid">{tiles}</ul>
<p class="cal-note">Festival dates follow the New Delhi panchang; a few local observances can differ by a day in Jodhpur. Bank holidays follow the RBI list for Rajasthan.</p>
</div></section>
<dialog class="cal-view" aria-label="Calendar page"><div class="cal-view-in"><img alt=""><div class="cal-view-bar"><button type="button" class="cv-prev" aria-label="Previous page">&#8249;</button><span class="cv-name"></span><button type="button" class="cv-next" aria-label="Next page">&#8250;</button><button type="button" class="cv-x" aria-label="Close">&#215;</button></div></div></dialog>
{CAL_JS}
{fest_section()}
{cta_band(root)}"""
    page("calendar", root, "", "Hindu Calendar 2027 PDF: Festivals, Holidays (Free) | Calvara",
         "Hindu calendar 2027 with every festival date: Makar Sankranti, Holi, Ram Navami, Raksha Bandhan, Janmashtami, Dussehra, Diwali and more. Free A4 and A3 PDF in Hindi and English.", body, [fest_faq_ld()], og_image="og-calendar.png")


# ---------- pages ----------
import hindi  # noqa: E402  (Hindi pages; uses the helpers above)
def home():
    root = ""
    hero_copy = f'''<p class="eyebrow-plain">Hydrated lime · Jodhpur, Rajasthan</p>
<h1>Hydrated lime manufacturer in Jodhpur, made to the grade you need.</h1>
<p class="lede">Four grades from 80 to 92 % Ca(OH)<sub>2</sub>, made at our own plant in Ransigaon, Jodhpur. Every lot is tested in our plant lab and ships with a Certificate of Analysis.</p>
<div class="btn-row"><a class="btn btn-solid" href="#quote">Get a price</a><a class="btn btn-line" href="{brochure_href(root, 'lime')}" download>{lic("download")}Download brochure</a></div>'''
    short = {"92": "Water, chemicals, glass", "90": "Effluent, sugar, chemicals", "85": "ETPs, flue gas, mining", "80": "Construction, steel, farms"}
    cards = "".join(f'''<a class="gcard g{g}" data-grade="{g}" href="{href(root, 'hydrated-lime')}#spec"><span class="gc-n">{g}</span><span class="gc-t"><b>{ca} Ca(OH)<sub>2</sub></b><span>{short[g]}</span></span></a>'''
                    for g, kind, ca, _cao, _m, ai, f in GRADES)
    body = f'''
{iso_hero(hero_copy, ISO_TIPS_EN)}

<section class="section" id="grades"><div class="wrap">
<div class="section-head"><h2>Four grades, one plant</h2><p class="lede">Every grade ships with a Certificate of Analysis.</p></div>
<div class="gcards">{cards}</div>
<p class="more-link"><a href="{href(root, 'hydrated-lime')}">Full specification and data table</a> · <a href="{href(root, 'industries')}#picker">Which grade for my industry?</a> · <a href="{href(root, 'hydrated-lime')}#process">See how it is made</a></p>
</div></section>

{plant_film(root)}

<section class="section section-tint" id="proof"><div class="wrap">
<div class="section-head"><h2>Tested before it leaves</h2><p class="lede">Every lot is tested in our plant lab. You get the results on a Certificate of Analysis, and we supply to the sample you approve.</p></div>
<div class="proof">
<div class="proof-photos collage">{lab_photos()}</div>
<div class="proof-coa">{coa_sample()}<p class="more-link"><a href="{href(root, 'about')}">See the plant and the lab</a> · <a href="{href(root, 'documents')}">Registrations and lab reports</a></p></div>
</div>
</div></section>

<section class="broch-band" id="brochure"><div class="wrap">
{brochure_block(root)}
</div></section>

<section class="section section-tint" id="quote"><div class="wrap">
{quote_builder(root)}
<p class="more-link"><a href="{href(root, 'export')}">Prices, packing, containers and payment terms explained</a></p>
</div></section>

<section class="section"><div class="wrap hap-band">
<div class="prose"><h2>Our second product: hydroxyapatite</h2><p>Synthetic, animal-free hydroxyapatite for toothpaste, tablets, cosmetics and labs. Micro grade samples are open now.</p>
<div class="btn-row"><a class="btn btn-solid" href="{href(root, 'hydroxyapatite')}">Hydroxyapatite specification</a><a class="btn btn-line" href="{brochure_href(root, 'hap')}" download>{lic("download")}Brochure (PDF)</a></div></div>
<div class="mini-tile"><span class="formula">Ca<sub>10</sub>(PO<sub>4</sub>)<sub>6</sub>(OH)<sub>2</sub></span><span class="meta">CAS 1306-06-5 · Ca/P 1.67 · D50 3 to 8 µm</span></div>
</div></section>

{cta_band(root)}
'''
    page("", root, "", "Calvara Labs: Hydrated Lime Manufacturer in Jodhpur, Rajasthan",
         "Hydrated lime (calcium hydroxide), 80 to 92% Ca(OH)2, from our own plant near Jodhpur, Rajasthan. Lab-tested lots with CoA, delivery across India and export.",
         body, head_extra=hero_preload(root))



def lime():
    root = "../"
    faq = [
        ("Which grade do I need?", "Find your industry above and start with the grade shown in red. Then tell us your process: we will suggest a grade and send a sample with its Certificate of Analysis so you can test it."),
        ("Is the grade number a minimum or an average?", "A minimum. The grade number is the minimum Ca(OH)2 content, and every lot ships with a CoA showing the measured result."),
        ("What is the difference between quicklime and hydrated lime?", "Quicklime is calcium oxide (CaO). Hydrated lime is quicklime slaked with measured water to form dry calcium hydroxide, Ca(OH)2. It is safer to handle and easier to dose."),
        ("Do you export?", "Yes. We pack in sealed, laminated bags and load containers by a fixed, checked method with a moisture barrier and a numbered seal. Send your port and monthly volume with your enquiry."),
        ("How long can I store hydrated lime?", "Use it within 6 months. Lime slowly absorbs CO2 and moisture from the air, which lowers its effective grade. Keep it dry, in the sealed original bags, on pallets away from walls."),
        ("Can I visit the plant?", "Yes, plant visits at Ransigaon, Jodhpur are welcome by appointment. Call or WhatsApp +91 98927 27068."),
    ]
    faqs = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faq)
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}
    body = f'''
<section class="page-head"><div class="wrap">
{crumbs(root, "Hydrated lime")}
<div class="page-head-grid">
<div class="prose" style="gap:18px">
<h1>Hydrated lime (calcium hydroxide) manufacturer in Jodhpur</h1>
<p class="lede">We manufacture calcium hydroxide, Ca(OH)<sub>2</sub>, at our own plant in Jodhpur, Rajasthan: fine, dry, high-purity hydrated lime powder in four grades, 80 to 92%. Every lot is tested and labelled, and made to the grade you need.</p>
<p class="aka">Also called slaked lime, lime powder or <span lang="hi">चूना</span> (chuna). We supply it across India and for export.</p>
<div class="btn-row"><a class="btn btn-solid" href="#quote">Get today’s price</a><a class="btn btn-line" href="{brochure_href(root, 'lime')}" download>{lic("download")}Download brochure (PDF)</a><a class="btn btn-line" href="#spec">Compare grades</a></div>
</div>
<div class="mini-tile"><span class="formula">Ca(OH)<sub>2</sub></span><span class="meta">Calcium hydroxide · CAS 1305-62-0 · HSN 2522</span><span class="meta">Grades 92 · 90 · 85 · 80</span></div>
</div>
</div></section>
{subnav([("spec", "Specs"), ("quote", "Price"), ("compare", "Compare quotes"), ("industries", "Industries"), ("process", "How it’s made"), ("packing", "Packing"), ("storage", "Storage"), ("faq", "Questions")])}

<section class="section" id="spec"><div class="wrap">
<div class="section-head"><h2>Typical specification by grade</h2><p class="lede">The grade number is the minimum Ca(OH)<sub>2</sub> content. Higher grades carry less silica and are finer.</p></div>
{spec_table()}
<details class="props"><summary>Properties every grade shares</summary>{common_props()}</details>
<p class="copyline"><button type="button" class="copy-spec">{lic("clipboard-check")}<span>Copy this table</span></button> <span>Pastes into Excel, email or WhatsApp.</span></p>
<p class="table-note">Typical, indicative values. Final specifications are confirmed against an agreed sample and the Certificate of Analysis for each lot.</p>
</div></section>


<section class="section section-tint" id="quote"><div class="wrap">
{quote_builder(root)}
</div></section>



<section class="section" id="compare"><div class="wrap">
<div class="section-head"><h2>Is the cheaper quote really cheaper?</h2><p class="lede">You pay for the whole tonne but only the Ca(OH)<sub>2</sub> does the work. Put any two suppliers on the scale, ours included.</p></div>
{quote_compare()}
</div></section>

<section class="section section-tint" id="industries"><div class="wrap">
<div class="section-head"><h2>Find your grade by industry</h2><p class="lede">Start on the grade shown, then step up or down on the factor that decides it. Each industry has its own page: grade, why and the typical use.</p></div>
{grade_picker("../")}
</div></section>

{process_section("../")}
<section class="section" id="packing"><div class="wrap">
<div class="section-head"><h2>Packed your way, delivered as agreed</h2><p class="lede">Fully sealed, laminated bags and a fixed, checked container-loading method keep your lime dry all the way to your plant, including on board ship.</p></div>
{bags()}
<div class="facts" style="margin-top:24px">
<div><b>Completely sealed</b><p>Every bag is sealed at the mouth to keep out air and moisture.</p></div>
<div><b>Laminated packing</b><p>Laminated bags with liners keep the lime dry in handling and storage.</p></div>
<div><b>Palletised or non-palletised</b><p>Pallets for faster, cleaner unloading, or loose-loaded bags for more tonnes per container.</p></div>
<div><b>Your bag, your brand</b><p>Liner, laminated, company-branded or PP bags, with other layering on request.</p></div>
</div>
{wide_photos()}
</div></section>


<section class="section section-tint" id="storage"><div class="wrap">
<div class="section-head"><h2>Storage and safe handling</h2></div>
<div class="facts facts-3">
<div><b>Keep it dry and sealed</b><p>Store in a cool, dry place in the sealed original bags. Stack on pallets, away from walls.</p></div>
<div><b>Use within 6 months</b><p>Lime slowly absorbs CO<sub>2</sub> and moisture from air, which lowers its effective grade.</p></div>
<div><b>Handle with care</b><p>Alkaline: irritates skin, eyes and lungs. Wear gloves, goggles and a dust mask. Rinse any contact with plenty of water.</p></div>
</div>
</div></section>

<section class="section"><div class="wrap">
<div class="section-head"><h2>How to start buying</h2></div>
{start_steps()}
</div></section>

<section class="section" id="faq"><div class="wrap">
<div class="section-head"><h2>Questions buyers ask</h2></div>
<div class="faq">{faqs}</div>
</div></section>

{guides_strip(root, ["hydrated-lime-grades-explained", "hydrated-lime-price-india", "lime-dosage-calculator"])}
{cta_band(root, "Get a hydrated lime quote", "Send the grade, monthly quantity and delivery city or port. You hear back directly from our engineer.", product="hydrated lime")}
'''
    page("hydrated-lime", root, "hydrated-lime", "Hydrated Lime Ca(OH)2 Manufacturer in Jodhpur | Calvara",
         "Calcium hydroxide, Ca(OH)2, made at our plant in Jodhpur, Rajasthan. Hydrated lime in 4 grades, 80 to 92%; 25 to 40 kg or 900 kg bags; CoA with each lot.",
         body, [faq_ld, product_ld("Hydrated lime (calcium hydroxide)", "Hydrated lime in four grades, 80 to 92% Ca(OH)2, made at our plant near Jodhpur, Rajasthan. Packed in 25, 30, 35 or 40 kg bags or 900 kg jumbo bags, with a Certificate of Analysis for every lot.",
                                   "hydrated-lime/", "Industrial chemicals", {"additionalProperty": [{"@type": "PropertyValue", "name": "CAS", "value": "1305-62-0"}, {"@type": "PropertyValue", "name": "HSN", "value": "2522"}, {"@type": "PropertyValue", "name": "Chemical formula", "value": "Ca(OH)2"}],
                                   "hasVariant": [{"@type": "Product", "name": f"Hydrated lime grade {g} ({kind})", "url": f"{SITE}/hydrated-lime/#spec", "additionalProperty": [
                                       {"@type": "PropertyValue", "name": "Ca(OH)2 content, min", "value": ca}, {"@type": "PropertyValue", "name": "Moisture, max", "value": m},
                                       {"@type": "PropertyValue", "name": "Acid insoluble, max", "value": ai}, {"@type": "PropertyValue", "name": "Passing 200 mesh", "value": f}]}
                                       for g, kind, ca, _cao, m, ai, f in GRADES]})], og_image="og-lime.png")


def hap():
    root = "../"
    spec = [("Hydroxyapatite content (XRD)", "95% min"), ("Free CaO", "None detected"), ("β-tricalcium phosphate", "3% max"),
            ("Ca/P molar ratio", "1.62 to 1.72"), ("Particle size, D50", "3 to 8 µm"), ("Loss on drying", "3% max"),
            ("pH (slurry)", "7 to 9.5"), ("Lead (Pb)", "2 mg/kg max"), ("Arsenic (As)", "3 mg/kg max"), ("Cadmium (Cd)", "1 mg/kg max"),
            ("Mercury (Hg)", "1 mg/kg max"), ("Fluoride (F)", "50 mg/kg max"), ("Total plate count", "100 cfu/g max"),
            ("Yeast and mould", "10 cfu/g max"), ("Pathogens", "Absent")]
    rows = "".join(f'<tr><th scope="row">{a}</th><td class="num">{b}</td></tr>' for a, b in spec)
    faq = [
        ("What is the chemical formula of hydroxyapatite?", "Hydroxyapatite is Ca10(PO4)6(OH)2, often written Ca5(PO4)3(OH) for half the unit cell. Its molar mass is 1004.6 g/mol for the full formula, its calcium to phosphorus molar ratio is 1.67, and its CAS number is 1306-06-5."),
        ("Is your hydroxyapatite animal-free?", "Yes. It is made synthetically from mineral raw materials. No bone or fish is used."),
        ("What is the difference between micro and nano hydroxyapatite?", "Nano hydroxyapatite has particles under 100 nm. Our micro grade (D50 3 to 8 µm) is available for samples now. Nano grade (20 to 100 nm, rod-shaped, Ca/P 1.65 to 1.68, purity 99 % min) is in development."),
        ("What does the Ca/P ratio tell me?", "Pure hydroxyapatite has a calcium to phosphorus molar ratio of 1.67. A ratio close to this shows the product is mostly hydroxyapatite."),
        ("Is hydroxyapatite the same as tricalcium phosphate?", "Not exactly. Hydroxyapatite is Ca10(PO4)6(OH)2, with a Ca/P molar ratio of 1.67, while beta-tricalcium phosphate is Ca3(PO4)2, with a ratio of 1.5. Pharmacopoeias list hydroxyapatite-type material as tribasic calcium phosphate (also sold as tricalcium phosphate, TCP), so pharma buyers often order it under that name. Our micro grade holds beta-tricalcium phosphate to 3% max."),
        ("Can I use your hydroxyapatite in tablets?", "Formulators use hydroxyapatite as a tablet filler and calcium source. We do not yet hold a pharmacopoeia (IP, BP or USP) certificate, so tell us which monograph you work to and we will test a sample against it and share the report before you buy."),
        ("Can I use it in a medical device or bone graft?", "No. Medical-grade hydroxyapatite needs a medical device licence, and we do not offer it."),
    ]
    faqs = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faq)
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}
    body = f'''
<section class="page-head"><div class="wrap">
{crumbs(root, "Hydroxyapatite")}
<div class="page-head-grid">
<div class="prose" style="gap:18px">
<h1>Hydroxyapatite powder, made in Jodhpur, India</h1>
<p class="lede">Synthetic, animal-free hydroxyapatite made in our own plant in Jodhpur. Micro grade samples are available now for <a href="{href(root, 'guides/hydroxyapatite-for-toothpaste')}">toothpaste</a>, tooth powder, tablets, cosmetics and research.</p>
<div class="btn-row"><a class="btn btn-solid" href="#quote">Ask for a 250 g sample</a><a class="btn btn-line" href="{brochure_href(root, 'hap')}" download>{lic("download")}Download brochure (PDF)</a><a class="btn btn-line" href="#spec">See the specification</a></div>
</div>
<div class="mini-tile"><span class="formula">Ca<sub>10</sub>(PO<sub>4</sub>)<sub>6</sub>(OH)<sub>2</sub></span><span class="meta">Hydroxyapatite (HAp) · CAS 1306-06-5</span><span class="meta">Molar mass 1004.6 g/mol · Ca/P 1.67</span></div>
</div>
</div></section>
{marquee(MQ_HAP, "lg", speed=60)}
{subnav([("grades", "Grades"), ("pharma", "Pharma"), ("spec", "Specs"), ("nano", "Nano"), ("uses", "Uses"), ("start", "How to start"), ("quote", "Price"), ("send", "Documents"), ("faq", "Questions")])}

<section class="section" id="grades"><div class="wrap">
<div class="section-head"><h2>Grades</h2></div>
<div class="table-box fit"><table style="min-width:0">
<thead><tr><th scope="col">Grade</th><th scope="col">Particle size</th><th scope="col">Status</th></tr></thead>
<tbody><tr><th scope="row">Micro</th><td class="num">D50 3 to 8 µm</td><td>Samples available now</td></tr>
<tr><th scope="row">Nano</th><td class="num">20 to 100 nm, rod-shaped</td><td>In development, <a href="#nano">target specification</a></td></tr></tbody></table></div>
</div></section>

<section class="section" id="pharma"><div class="wrap">
<div class="section-head"><h2>For pharmaceutical, nutraceutical and dental formulators</h2></div>
<div class="split"><div class="prose">
<p>Pharmacopoeias list hydroxyapatite-type material as tribasic calcium phosphate (also sold as tricalcium phosphate, TCP). Formulators use it as a tablet filler and calcium source, and in toothpaste and tooth powder as a gentle, fluoride-free remineralising ingredient. Our micro grade is made in Jodhpur, Rajasthan, and every lot is tested for phase purity by XRD, Ca/P ratio, heavy metals and microbial counts.</p>
<p>We do not yet hold a pharmacopoeia (IP, BP or USP) certificate or a food manufacturing licence. If you work to a monograph, tell us which one and we will test a sample against it and share the report before you buy.</p>

</div>
<div class="prose"><h3>Price</h3>
<p>Price per kg depends on grade, pack size and quantity. 250 g samples ship with a Certificate of Analysis. <a href="{wa("Hello Akshay, please share today's hydroxyapatite price for ___ kg.")}">WhatsApp us for today's price</a>.</p>
<p>Formulating toothpaste? Our guide covers <a href="{href(root, 'guides/hydroxyapatite-for-toothpaste')}">how much hydroxyapatite goes into toothpaste</a>, micro vs nano grades and the specs to check.</p>
<div class="btn-row"><a class="btn btn-wa" href="{wa("Hello Akshay, we work to this monograph for hydroxyapatite / tribasic calcium phosphate: ___")}">Share your monograph on WhatsApp</a></div></div>
</div></div></section>

<section class="section section-tint" id="spec"><div class="wrap">
<div class="prose spec-intro"><h2>Micro grade specification</h2>
<p>These are the limits we make the micro grade to. Each lot ships with its own Certificate of Analysis showing the measured values.</p>
<p>Heavy metals and fluoride are controlled from the start: every raw material is tested before a batch begins.</p><p>Need a TDS, sample CoA or a specific test report (XRD, Ca/P, heavy metals, particle size)? <a href="https://wa.me/919892727068?text=Hello%20Akshay%2C%20please%20send%20the%20TDS%20and%20sample%20CoA%20for%20your%20hydroxyapatite.%20We%20also%20need%3A%20___">Ask Akshay</a> and he will confirm what is available for your sample lot.</p></div>
<div class="table-box"><table class="two-up" style="min-width:0"><caption>Micro grade, target limits</caption><tbody>{rows}</tbody></table></div>
</div></section>

<section class="section" id="nano"><div class="wrap">
<div class="prose spec-intro"><h2>Nano grade: target specification</h2>
<p>We are developing nano hydroxyapatite to the limits that remineralising toothpaste makers ask us for. These are <b>target limits, not test results</b>. Development samples will ship with their own Certificate of Analysis.</p>
<p>Working to a different spec? Send it and we will develop to your numbers.</p>
<div class="btn-row"><a class="btn btn-wa" href="{wa("Hello Akshay, here is our nano hydroxyapatite specification: ___")}">Share your nano spec on WhatsApp</a></div>
</div>
<details class="props fold" id="nano-t"><summary>See the nano target limits</summary><div class="table-box"><table class="two-up" style="min-width:0"><caption>Nano grade, target limits (in development)</caption><tbody>
<tr><th scope="row">Particle size</th><td class="num">20 to 100 nm</td></tr>
<tr><th scope="row">Particle shape</th><td class="num">Rod-shaped preferred: 20 to 40 nm wide, 60 to 90 nm long</td></tr>
<tr><th scope="row">Ca/P molar ratio</th><td class="num">1.65 to 1.68 (target 1.67)</td></tr>
<tr><th scope="row">Purity</th><td class="num">99 % min</td></tr>
<tr><th scope="row">Lead (Pb)</th><td class="num">below 0.5 ppm</td></tr>
<tr><th scope="row">Arsenic (As)</th><td class="num">below 0.5 ppm</td></tr>
<tr><th scope="row">Cadmium (Cd)</th><td class="num">below 0.1 ppm</td></tr>
<tr><th scope="row">Mercury (Hg)</th><td class="num">below 0.1 ppm</td></tr>
</tbody></table></div></details><script>if(matchMedia('(min-width:861px)').matches)document.getElementById('nano-t').open=true;</script>
</div></section>

<section class="section section-tint" id="uses"><div class="wrap">
<div class="section-head"><h2>Applications</h2></div>
<div class="uses">
<div><span class="tag">Samples open</span><h3>Toothpaste</h3><p>Enamel-care and sensitivity toothpastes, often as a fluoride-free active.</p></div>
<div><span class="tag">Samples open</span><h3>Tooth powder</h3><p>Mild polishing and remineralising calcium in powder formats.</p></div>
<div><span class="tag">Samples open</span><h3>Tablets</h3><p>A calcium and phosphorus source in tablet formulations.</p></div>
<div><span class="tag">Samples open</span><h3>Cosmetics</h3><p>A mineral ingredient in skincare and personal care.</p></div>
<div><span class="tag">Samples open</span><h3>Laboratories</h3><p>Small packs for research and method development.</p></div>
<div><span class="tag">Planned</span><h3>Food supplements</h3><p>Planned once our food manufacturing licence is in place.</p></div>
</div>
</div></section>

<section class="section" id="start"><div class="wrap">
<div class="section-head"><h2>How to start</h2><p class="lede">Packs of 1, 5 and 25 kg.</p></div>
{buy_steps([("Share your spec", "Particle size, purity and limits your formulation needs."), ("250 g sample", "Samples available, with their Certificate of Analysis."), ("5 to 25 kg trial", "A trial lot to run in your process."), ("Regular supply", "Agreed specification, packing and schedule.")])}
</div></section>

<section class="section section-tint" id="quote"><div class="wrap">
{quote_builder_hap(root)}
</div></section>

<section class="section" id="send"><div class="wrap">
<div class="section-head"><h2>Documents and capacity</h2><p class="lede">Tap a card to ask Akshay on WhatsApp with the question already written.</p></div>
{hap_asks_grid(short=True)}
</div></section>

<section class="section section-tint" id="faq"><div class="wrap">
<div class="section-head"><h2>Questions buyers ask</h2></div>
<div class="faq">{faqs}</div>
</div></section>

{guides_strip(root, ["what-is-hydroxyapatite", "hydroxyapatite-vs-fluoride-toothpaste", "hydroxyapatite-for-toothpaste"], "Articles")}
{cta_band(root, "Request a hydroxyapatite sample", "Tell us your application, particle size and expected quantity. We send 250 g with a Certificate of Analysis.", product="hydroxyapatite")}
'''
    page("hydroxyapatite", root, "hydroxyapatite", "Hydroxyapatite Powder Manufacturer India | Pharma, Oral Care",
         "Synthetic, animal-free hydroxyapatite (HAp 95% min, Ca/P 1.67, D50 3–8 µm) made in Jodhpur, Rajasthan, for toothpaste, tablets and cosmetics. Samples with CoA.",
         body, [faq_ld, product_ld("Hydroxyapatite (synthetic)", "Synthetic, animal-free hydroxyapatite, micro grade D50 3 to 8 µm, made near Jodhpur, India. 250 g samples with a Certificate of Analysis.",
                                   "hydroxyapatite/", "Calcium phosphates", {"alternateName": ["Hydroxylapatite", "HAp", "Calcium hydroxyapatite"], "additionalProperty": [{"@type": "PropertyValue", "name": "CAS", "value": "1306-06-5"},
                                   {"@type": "PropertyValue", "name": "Chemical formula", "value": "Ca10(PO4)6(OH)2"}, {"@type": "PropertyValue", "name": "Molar mass", "value": "1004.6 g/mol"},
                                   {"@type": "PropertyValue", "name": "Ca/P molar ratio", "value": "1.67"}, {"@type": "PropertyValue", "name": "Particle size D50 (micro grade)", "value": "3 to 8 µm"}]})], og_image="og-hap.png")


def about():
    root = "../"
    body = f'''
<section class="page-head"><div class="wrap">
{crumbs(root, "About &amp; quality")}
<div class="prose" style="gap:18px;max-width:760px">
<h1>Our own plant. Run by an engineer.</h1>
<p class="lede">Calvara Labs &amp; Minerals makes hydrated lime at its own plant in Ransigaon, in the limestone belt of Jodhpur. Limestone, kilns and lab testing are everyday work for us.</p>
</div>
</div></section>
{marquee(MQ_ABOUT, "lg", speed=55)}

<section class="section"><div class="wrap split">
<div class="prose">
<h2>Who we are</h2>
<p>Our hydrated lime comes in four grades, from 80 to 92 % Ca(OH)<sub>2</sub>, each with a published specification. You test a sample first, and we supply to the sample you approve.</p>
<p>We also make finer chemicals, starting with <a href="{href(root, 'hydroxyapatite')}">hydroxyapatite</a>.</p>
<div class="addr"><b>Office</b><span class="muted">{OFFICE}</span></div>
<div class="addr"><b>Works</b><span class="muted">{WORKS}. Plant visits welcome by appointment.</span></div>
</div>
{engineer(root)}
</div></section>

<section class="section section-tint"><div class="wrap">
<div class="section-head"><h2>Inside our plant</h2><p class="lede">From stone to sack in six steps.</p></div>
{plant_rail()}
</div></section>

<section class="section"><div class="wrap">
<div class="section-head"><h2>Quality you can check</h2><p class="lede">Every lot is tested in our plant lab before dispatch. Here is what each test means for your process.</p></div>
<div class="facts">
<div><b>Ca(OH)<sub>2</sub> content</b><p>Active lime, measured by titration. Tells you how much you need to dose.</p></div>
<div><b>Moisture</b><p>Dry lime flows freely and does not cake in feeders.</p></div>
<div><b>Acid insoluble</b><p>Silica and grit that wear pumps and add sludge.</p></div>
<div><b>200-mesh fineness</b><p>Finer powder reacts faster and stays in suspension.</p></div>
</div>
{lab_photos()}
</div></section>

<section class="section section-tint"><div class="wrap split stretch">
<div class="prose">
<h2>What arrives with your lime</h2>
<ul><li><b>CoA with every lot.</b> Results for the key parameters of your grade.</li>
<li><b>Full traceability.</b> Lot number, grade and packing date on each lot.</li>
<li><b>Approved-sample match.</b> Supplies are held to the sample you signed off.</li></ul>
<img class="fill-img" src="{photo("jumbo-vs-bags")}" alt="Packed lots at the plant" loading="lazy" width="640" height="395">
</div>
{coa_sample()}
</div></section>

<section class="section"><div class="wrap">
<div class="section-head"><h2>Bad lime costs you money. Here's how we prevent it.</h2><p class="lede">Most lime problems show up in your plant, not on the invoice. These are the five we hear about most often.</p></div>
{problems()}
</div></section>

{guides_strip(root, ["reading-a-hydrated-lime-coa", "hydrated-lime-vs-quicklime", "storing-hydrated-lime"])}
{cta_band(root, "Talk to us about your process")}
'''
    page("about", root, "about", "About Calvara Labs & Minerals | Lime Plant, Ransigaon, Jodhpur",
         "Calvara Labs & Minerals makes hydrated lime at its own plant in Ransigaon, Jodhpur. Plant lab tests every lot; CoA, lot traceability and approved-sample supply.",
         body, og_image="og-about.png")


def contact():
    root = "../"
    grade_opts = "".join(f"<option>Grade {g}</option>" for g, *_ in GRADES)
    body = f'''
<section class="page-head"><div class="wrap">
{crumbs(root, "Contact")}
<div class="prose" style="gap:14px;max-width:760px">
<h1>Let's talk lime</h1>
<p class="lede">Ask for a sample, a specification sheet or a grade recommendation. You hear back directly from an engineer.</p>
{person_strip()}
<div class="btn-row"><a class="btn btn-wa" href="{WHATSAPP}">WhatsApp {PHONE_DISPLAY}</a><a class="btn btn-line" href="{href(root, 'export')}#quote">Quick price request</a></div>
</div>
</div></section>

<section class="section"><div class="wrap contact-grid">
<form class="form" action="mailto:{EMAIL}" method="post" enctype="text/plain">
<input type="hidden" name="_next" value="{SITE}/thanks/">
<input class="hp" type="text" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true">
<div class="field"><label for="f-name">Your name</label><input id="f-name" name="name" type="text" autocomplete="name" required></div>
<div class="field"><label for="f-company">Company (optional)</label><input id="f-company" name="company" type="text" autocomplete="organization"></div>
<div class="field"><label for="f-phone">Phone or WhatsApp</label><input id="f-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" required></div>
<div class="field"><label for="f-email">Email</label><input id="f-email" name="email" type="email" inputmode="email" autocomplete="email"></div>
<div class="field"><label for="f-product">Product</label><select id="f-product" name="product"><option>Hydrated lime</option><option>Hydroxyapatite</option><option>Both</option></select></div>
<div class="field"><label for="f-grade">Grade</label><select id="f-grade" name="grade"><option>Not sure, please advise</option>{grade_opts}</select></div>
<div class="field"><label for="f-request">I would like</label><select id="f-request" name="request"><option>A sample</option><option>A price quote</option><option>A specification sheet</option><option>Grade advice</option></select></div>
<div class="field"><label for="f-qty">Monthly quantity</label><input id="f-qty" name="quantity" type="text" placeholder="20 tonnes a month"></div>
<div class="field full"><label for="f-use">Your application</label><input id="f-use" name="application" type="text" placeholder="Effluent treatment, AAC blocks"></div>
<div class="field full"><label for="f-where">Delivery city or port</label><input id="f-where" name="delivery" type="text" autocomplete="address-level2"></div>
<div class="field full"><label for="f-msg">Anything else (optional)</label><textarea id="f-msg" name="message" rows="3"></textarea></div>
<div class="actions"><button class="btn btn-red" type="submit">Send enquiry</button><p>We use your details only to answer this enquiry.</p></div>
</form>
<aside style="display:flex;flex-direction:column;gap:20px">
<div class="side-card dark">
<h2 style="font-size:22px">Your engineer</h2>
<p><b style="color:#fff">Akshay Khadav</b><br>B.Tech Chemical Engineering, IIT&nbsp;Bombay</p>
<div class="contact-line"><span>Call or WhatsApp</span><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></div>
<div class="contact-line"><span>Email</span><a href="mailto:{EMAIL}">{EMAIL}</a></div>
<div class="contact-line"><span>Office</span><p>{OFFICE}<br><a href="{MAPS}" target="_blank" rel="noopener">Find us on Google Maps</a></p></div>
<div class="contact-line"><span>Works</span><p>{WORKS}</p></div>
<div class="contact-line"><span>Hours</span><p>Monday to Saturday, 10 am to 8 pm</p></div>
</div>
<div class="side-card light">
<h2 style="font-size:20px">Ask us for</h2>
<ol><li>A sample of the grade you want to test</li><li>A specification sheet and Certificate of Analysis</li><li>Grade advice matched to your process</li></ol>
</div>
</aside>
</div></section>
<script>
(function(){{var q=new URLSearchParams(location.search+'&'+location.hash.slice(1));[["product","f-product"],["grade","f-grade"]].forEach(function(p){{var v=q.get(p[0]),s=document.getElementById(p[1]);if(!v||!s)return;for(var i=0;i<s.options.length;i++){{if(s.options[i].text.toLowerCase().indexOf(v.toLowerCase())>-1){{s.selectedIndex=i;break;}}}}}});}})();
</script>
'''
    page("contact", root, "contact", "Hydrated Lime & Hydroxyapatite Supplier, Jodhpur | Contact",
         "Call or WhatsApp +91 98927 27068 for a same-day quote on hydrated lime or hydroxyapatite. Office in Jodhpur, plant at Ransigaon, Rajasthan. Samples available.",
         body, og_image="og-contact.png")


def export():
    CONTAINER_STEPS = buy_steps([
        ("Container checked", "Clean, dry, with no holes or odour, before any bag goes in."),
        ("Moisture-lined", "A moisture barrier lines the floor and walls first."),
        ("Stacked tight", "Even rows with no gaps, so bags cannot shift or rub."),
        ("Braced and secured", "Gaps are filled and the load is secured against movement."),
        ("Loading photographed", "We photograph the loading for your records."),
        ("Sealed and numbered", "Closed with a numbered seal before it leaves our plant."),
    ])
    root = "../"
    faq = [
        ("What is the difference between FOB, CFR and CIF?", "FOB: we deliver the lime loaded on the ship at the Indian port; you pay sea freight and insurance. CFR: we also pay sea freight to your port. CIF: CFR plus marine insurance. Ex-works means you collect from our plant in Jodhpur."),
        ("Palletised or non-palletised: which should I choose?", "Palletised bags are faster and cleaner to unload with a forklift and suffer less handling damage. Non-palletised (loose-loaded) bags fit more tonnes in each container, so the freight cost per tonne is lower. Ask Akshay to quote both."),
        ("How quickly will I get a price?", "Usually the same day. Send your grade, packing, pallets, price basis, port and quantity, or use the quote form on this page."),
        ("Do you supply small trial orders?", "Yes. Start with a sample, then a trial lot, then regular supply. Ask Akshay for the trial quantity that suits your process."),
        ("Can you match our specification?", "Send your specification or standard. We confirm the grade that meets it and send a sample with its CoA so you can test before ordering."),
    ]
    faqs = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faq)
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}
    body = f'''
<section class="page-head"><div class="wrap">
{crumbs(root, "Prices &amp; export")}
<div class="prose" style="gap:16px;max-width:780px">
<h1>Prices, packing and export, answered</h1>
<p class="lede">Everything buyers usually ask before ordering. Pick your product below, choose what you need, and Akshay replies, usually the same day.</p>
</div>
</div></section>

<div class="ptabs-bar"><div class="wrap"><div class="ptabs" role="tablist" aria-label="Product">
<button type="button" role="tab" id="pt-lime" aria-controls="pp-lime" aria-selected="true" class="ptab"><span class="ptab-n">Hydrated lime</span><span class="ptab-s">Grades 80 to 92 · bags, jumbo bags, containers</span></button>
<button type="button" role="tab" id="pt-hap" aria-controls="pp-hap" aria-selected="false" class="ptab" tabindex="-1"><span class="ptab-n">Hydroxyapatite</span><span class="ptab-s">Micro grade · 250 g samples, 1 to 25 kg packs</span></button>
</div></div></div>

<div class="ppanel" id="pp-lime" role="tabpanel" aria-labelledby="pt-lime">
<section class="section" id="quote"><div class="wrap">
{quote_builder(root)}
</div></section>

<section class="section section-tint" id="packing"><div class="wrap">
<div class="section-head"><h2>Packing options</h2></div>
{bags()}
{wide_photos()}
</div></section>

<section class="section"><div class="wrap">
<div class="section-head"><h2>How much fits in your container?</h2><p class="lede">Pick the box and the packing. Akshay replies with the tonnes, the number of bags and your CIF price.</p></div>
{container_calc(root)}
</div></section>

<section class="section section-tint"><div class="wrap">
<div class="section-head"><h2>How we stuff your container</h2><p class="lede">The same six checks on every container, so your lime arrives dry.</p></div>
{CONTAINER_STEPS}
</div></section>

<section class="section"><div class="wrap">
<div class="section-head"><h2>What we can send you</h2><p class="lede">Tap a card to ask Akshay on WhatsApp with the question already written.</p></div>
{asks_grid()}
</div></section>
</div>

<div class="ppanel" id="pp-hap" role="tabpanel" aria-labelledby="pt-hap">
<section class="section" id="hap"><div class="wrap">
{quote_builder_hap(root)}
</div></section>

<section class="section section-tint"><div class="wrap">
<div class="section-head"><h2>What we can send you</h2><p class="lede">Tap a card to ask Akshay on WhatsApp with the question already written.</p></div>
{hap_asks_grid()}
</div></section>
</div>
<script>
(function(){{
  var tabs=[].slice.call(document.querySelectorAll('.ptab')); if(!tabs.length) return;
  var panels=tabs.map(function(t){{ return document.getElementById(t.getAttribute('aria-controls')); }});
  function pick(i, focus){{ tabs.forEach(function(t,k){{ var on=k===i; t.setAttribute('aria-selected',on); t.tabIndex=on?0:-1; panels[k].hidden=!on; }}); if(focus) tabs[i].focus(); }}
  tabs.forEach(function(t,i){{ t.addEventListener('click',function(){{ pick(i); history.replaceState(null,'',i?'#hap':'#quote'); }});
    t.addEventListener('keydown',function(e){{ if(e.key==='ArrowRight'||e.key==='ArrowLeft'){{ e.preventDefault(); pick(1-i,true); }} }}); }});
  function fromHash(){{ var h=location.hash.slice(1); if(!h) return pick(0); var el=document.getElementById(h); var i=panels.findIndex(function(p){{ return el&&p.contains(el); }}); pick(i<0?0:i); }}
  fromHash(); addEventListener('hashchange',fromHash);
}})();
</script>

<section class="section section-tint"><div class="wrap">
<div class="section-head"><h2>Questions buyers ask</h2></div>
<div class="faq">{faqs}</div>
</div></section>

{guides_strip(root, ["hydrated-lime-price-india", "storing-hydrated-lime", "reading-a-hydrated-lime-coa"])}
{cta_band(root, "Tell us your port and quantity", "Send the grade, packing and destination. You get price, container quantity, lead time and terms in one reply.")}
'''
    page("export", root, "export", "Hydrated Lime Prices CIF, CFR, FOB & Export | Calvara Labs",
         "Hydrated lime prices CIF, CFR, FOB India or ex-works Jodhpur. 25 to 40 kg bags, palletised or not, 20 and 40 ft containers, TDS, CoA and SDS.",
         body, faq_ld, og_image="og-export.png")


def thanks():
    root = "../"
    body = f'''<div class="wrap notice">
<h1>Thank you, your enquiry is in</h1>
<p class="lede">Akshay will reply by phone or email, usually within one working day. For anything urgent, message us on WhatsApp.</p>
<div class="btn-row"><a class="btn btn-wa" href="{WHATSAPP}">WhatsApp us</a><a class="btn btn-line" href="{href(root, '')}">Back to home</a></div>
</div>'''
    page("thanks", root, "", "Thank you | Calvara Labs & Minerals", "Your enquiry has been sent to Calvara Labs & Minerals.", body, noindex=True)


def not_found():
    root = "/" if MODE == "live" else ""
    body = f'''<div class="wrap notice">
<h1>This page isn't here</h1>
<p class="lede">The link may be old or mistyped.</p>
<div class="btn-row"><a class="btn btn-solid" href="{href(root, 'hydrated-lime')}">Hydrated lime grades</a><a class="btn btn-line" href="{href(root, 'contact')}">Contact us</a></div>
</div>'''
    page("404.html", root, "", "Page not found | Calvara Labs & Minerals", "Page not found.", body, noindex=True)


def inline_home_css(css):
    """Home pages are where most visits land: put the stylesheet in the page so the
    first paint does not wait for a second download, then fetch site.css quietly
    after load so the next page finds it in the cache."""
    # every page: a separate stylesheet blocked first paint by about a second on phones
    for f in OUT.rglob("*.html"):
        rel = f.relative_to(OUT)
        root = "../" * (len(rel.parts) - 1)
        html = f.read_text(encoding="utf-8")
        link = f'<link rel="stylesheet" href="{root}assets/site.css">'
        if link not in html:
            continue
        local = re.sub(r'url\((["\']?)(?!data:|https?:|/|#)', lambda m: f"url({m.group(1)}{root}assets/", css)
        html = html.replace(link, f"<style>{local}</style>", 1)
        f.write_text(html, encoding="utf-8")


def extras():
    shutil.copytree(ROOT / "src" / "assets", OUT / "assets", dirs_exist_ok=True)
    css = (OUT / "assets" / "site.css").read_text(encoding="utf-8")
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    css = re.sub(r"\s+", " ", css)
    css = re.sub(r"\s*([{}:;,>])\s*", r"\1", css).replace(";}", "}")
    (OUT / "assets" / "site.css").write_text(css.strip() + "\n", encoding="utf-8")
    inline_home_css(css.strip())
    import hashlib
    v = hashlib.md5(css.encode()).hexdigest()[:8]
    for f in OUT.rglob("*.html"):
        h = f.read_text(encoding="utf-8")
        if 'assets/site.css"' in h:
            f.write_text(h.replace('assets/site.css"', f'assets/site.css?v={v}"'), encoding="utf-8")
    shutil.copytree(ROOT / "src" / "brochures", OUT / "brochures", dirs_exist_ok=True)
    shutil.copytree(ROOT / "src" / "documents", OUT / "documents", dirs_exist_ok=True)
    shutil.copytree(ROOT / "src" / "calendar", OUT / "calendar", dirs_exist_ok=True)
    shutil.copytree(ROOT / "src" / "icons", OUT / "assets" / "icons", dirs_exist_ok=True)
    if (ROOT / "src" / "photos").exists():
        shutil.copytree(ROOT / "src" / "photos", OUT / "assets" / "photos", dirs_exist_ok=True)
    (OUT / "assets" / "brand").mkdir(exist_ok=True)
    for f in ["logo.svg", "logo-horizontal.svg", "logo-horizontal-white.svg", "mark.svg", "calvara-logo-2000.png"]:
        shutil.copy(ROOT / "src" / "brand" / f, OUT / "assets" / "brand" / f)
    for f in ["favicon.svg", "favicon-32.png", "apple-touch-icon.png"]:
        shutil.copy(ROOT / "src" / f, OUT / f)
    (OUT / ".htaccess").write_text("ErrorDocument 404 /404.html\nDirectoryIndex index.html\n", encoding="utf-8")
    (OUT / "207c9c3b7c5ab3f3e62dcc39a0fa3712.txt").write_text("207c9c3b7c5ab3f3e62dcc39a0fa3712", encoding="utf-8")  # IndexNow key (Bing, Yandex)
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8")
    (OUT / "llms.txt").write_text(f"""# Calvara Labs & Minerals

> Manufacturer of hydrated lime (calcium hydroxide, Ca(OH)2, CAS 1305-62-0, HSN 2522) at its own plant in Ransigaon, Tehsil Bilara, Jodhpur, Rajasthan, India, and maker of synthetic, animal-free hydroxyapatite.

- Hydrated lime grades: 92, 90, 85 and 80 (% Ca(OH)2). Silica up to 1.06 %, 3 %, 5 % and 8 % respectively.
- Also called: calcium hydroxide, slaked lime, lime powder, chuna (चूना).
- Packing: 25, 30, 35 or 40 kg bags, or 900 kg jumbo bags. Every lot is tested in the plant lab and ships with a Certificate of Analysis.
- Process: limestone is burnt in vertical shaft kilns to quicklime, hydrated with a measured dose of water, milled and air-classified.
- Hydroxyapatite: synthetic, animal-free, micro grade (D50 3 to 8 µm), made in the company's own plant in Jodhpur.
- Supplies across India and for export (CIF, CFR, FOB quotes).
- Office: {OFFICE}
- Phone / WhatsApp: {PHONE_DISPLAY} · Email: {EMAIL} · GSTIN {GSTIN} · IEC available on request

## Pages
- [Hydrated lime grades and specifications]({SITE}/hydrated-lime/)
- [Prices, packing and export]({SITE}/export/)
- [Hydrated lime by industry]({SITE}/industries/)
- [Hydroxyapatite]({SITE}/hydroxyapatite/)
- [Hydroxyapatite vs fluoride toothpaste: who should switch]({SITE}/guides/hydroxyapatite-vs-fluoride-toothpaste/)
- [What is hydroxyapatite: uses, properties, facts and myths]({SITE}/guides/what-is-hydroxyapatite/)
- [Company documents and lab reports]({SITE}/documents/)
- [About the plant]({SITE}/about/)
- [Contact and quotes]({SITE}/contact/)
- [Buyer guides: grades, price, dosage calculator, CoA, storage, HAP for toothpaste]({SITE}/guides/)
- [Free 2027 calendar (Hindi + English)]({SITE}/calendar/)
- [Hindi site]({SITE}/hi/)
""", encoding="utf-8")
    urls = ["", "hydrated-lime/", "export/", "hydroxyapatite/", "documents/", "calendar/", "about/", "about/akshay-khadav/", "contact/",
            "industries/"] + [f"industries/{s}/" for s in IND_ORDER] + GUIDE_URLS + (
        ["hi/", "hi/hydrated-lime/", "hi/contact/", "hi/hydroxyapatite/", "hi/export/", "hi/about/", "hi/calendar/", "hi/guides/chuna-powder/", "hi/industries/"] + [f"hi/industries/{s}/" for s in IND_ORDER]
        if HINDI_READY else [])
    pairs = {(k + "/" if k else ""): v for k, v in HI_ALT.items()}
    pairs.update({"industries/": "hi/industries/"}); pairs.update({f"industries/{s}/": f"hi/industries/{s}/" for s in IND_ORDER})
    rev = {v: k for k, v in pairs.items()}
    def alt_links(u):
        en, hi_ = (u, pairs.get(u)) if u in pairs else (rev.get(u), u) if u in rev else (None, None)
        if not (en is not None and hi_ and HINDI_READY):
            return ""
        return (f'<xhtml:link rel="alternate" hreflang="en" href="{SITE}/{en}"/><xhtml:link rel="alternate" hreflang="hi" href="{SITE}/{hi_}"/>'
                f'<xhtml:link rel="alternate" hreflang="x-default" href="{SITE}/{en}"/>')
    import hashlib
    man_f = ROOT / "lastmod.json"
    try:
        man = json.loads(man_f.read_text(encoding="utf-8"))
    except Exception:
        man = {}
    today = datetime.date.today().isoformat()
    def page_date(u):
        f = OUT / u / "index.html"
        if not f.exists():
            return today
        h = f.read_text(encoding="utf-8")
        h = re.sub(r"<script.*?</script>|<style.*?</style>|site\.css\?v=[0-9a-f]+", "", h, flags=re.S)
        d = hashlib.md5(h.encode()).hexdigest()
        old = man.get(u)
        if not old or old[0] != d:
            man[u] = [d, today]
        return man[u][1]
    items = "".join(f"<url><loc>{SITE}/{u}</loc><lastmod>{page_date(u)}</lastmod>{alt_links(u)}</url>" for u in urls)
    man_f.write_text(json.dumps(man, indent=0, sort_keys=True), encoding="utf-8")
    (OUT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">{items}</urlset>\n', encoding="utf-8")


if __name__ == "__main__":
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    home(); lime(); export(); hap(); about(); contact(); documents(); calendar_page(); thanks(); not_found()
    industry_index()
    import guides
    GUIDE_URLS[:] = guides.build(sys.modules[__name__])
    author_page()
    for _slug in IND_ORDER:
        industry(_slug)
    hindi.build(sys.modules[__name__]); extras()
    print("built", OUT)

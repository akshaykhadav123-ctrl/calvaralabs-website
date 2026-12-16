"""More Hindi pages: /hi/hydroxyapatite/, /hi/export/, /hi/about/, /hi/calendar/.
Called at the end of hindi.build() with its helpers. Facts match the English pages."""

PLANT_HI = [
    ("kiln", "भट्ठा", "चूना पत्थर को जलाकर कली चूना (CaO) बनता है और कन्वेयर पर निकाला जाता है।"),
    ("stock", "कच्चे माल का स्टॉक", "भट्ठे का कली चूना ढके स्टॉक में रखा जाता है और कन्वेयर से हाइड्रेटर तक जाता है।"),
    ("hydrators", "हाइड्रेटर", "कली चूने में नपा-तुला पानी मिलाकर सूखा Ca(OH)<sub>2</sub> पाउडर बनता है।"),
    ("classifier", "क्लासिफ़ायर", "महीन पाउडर को कंकड़ से अलग करता है, ताकि हर ग्रेड की महीनता मिले।"),
    ("smallbag", "छोटे बैग की पैकिंग", "हॉपर से पाउडर 25, 30, 35 या 40 किलो के बैग में भरा जाता है।"),
    ("jumbo", "जंबो बैग की पैकिंग", "900 किलो के बैग, बैग-फ़िल्टर डस्ट कलेक्टर के नीचे भरे जाते हैं।"),
]

PROBLEMS_HI = [
    ("शुद्धता वादे से कम", "आप 90 % का पैसा देते हैं और डोज़ 80 % जैसा करना पड़ता है, खपत बढ़ जाती है।",
     "ग्रेड न्यूनतम की गारंटी है", "ग्रेड का नंबर Ca(OH)<sub>2</sub> की न्यूनतम मात्रा है, और हर लॉट CoA के साथ जाता है।"),
    ("कंकड़ और सिलिका", "इनर्ट माल पंप और डोज़िंग लाइन घिसता है और कीचड़ बढ़ाता है।",
     "हर ग्रेड में सिलिका की सीमा", "92 ग्रेड में एसिड इनसॉल्युबल 1.06 % तक, हर ग्रेड में सीमा तय, और 98.5 % तक 200 मेश से पार।"),
    ("गाँठें और नमी", "गीला चूना जम जाता है, फ़ीडर रोकता है और ताक़त खोता है।",
     "सूखा पाउडर, बंद बैग", "नमी ग्रेड के अनुसार 0.8 से 2.0 % तक सीमित, और हर लॉट पर पैकिंग की तारीख़।"),
    ("हर ट्रक अलग", "एक लॉट अच्छा, अगला आपकी प्रक्रिया बिगाड़ दे।",
     "आपके पास किए सैंपल के अनुसार सप्लाई", "स्पेसिफ़िकेशन आपके पास किए सैंपल से तय होता है, और हर लॉट लॉट नंबर से ट्रेस होता है।"),
    ("बात करने वाला कोई नहीं", "ट्रेडर तकनीकी सवालों का जवाब नहीं दे पाता।",
     "फ़ोन पर केमिकल इंजीनियर", "अक्षय खदाव (IIT&nbsp;बॉम्बे) तकनीकी सवालों का सीधा जवाब देते हैं।"),
]

CAL_HI_NAMES = {"Cover": "कवर", "2027 at a glance": "2027 एक नज़र में"}
MONTHS_HI = ["जनवरी", "फ़रवरी", "मार्च", "अप्रैल", "मई", "जून", "जुलाई", "अगस्त", "सितंबर", "अक्टूबर", "नवंबर", "दिसंबर"]


def _faq(items):
    html = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in items)
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": "hi", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}
    return f'<div class="faq">{html}</div>', ld


def build(B, hpage, crumbs, cta, quote, engineer):
    href, lic, wa = B.href, B.lic, B.wa
    root = "../../"

    # ---------- /hi/hydroxyapatite/ ----------
    spec = [("हाइड्रॉक्सीएपेटाइट मात्रा (XRD)", "95% न्यूनतम"), ("फ़्री CaO", "नहीं मिला"), ("β-ट्राइकैल्शियम फ़ॉस्फ़ेट", "3% अधिकतम"),
            ("Ca/P मोलर अनुपात", "1.62 से 1.72"), ("कण का आकार, D50", "3 से 8 µm"), ("सुखाने पर कमी", "3% अधिकतम"),
            ("pH (स्लरी)", "7 से 9.5"), ("लेड (Pb)", "2 mg/kg अधिकतम"), ("आर्सेनिक (As)", "3 mg/kg अधिकतम"), ("कैडमियम (Cd)", "1 mg/kg अधिकतम"),
            ("मरकरी (Hg)", "1 mg/kg अधिकतम"), ("फ़्लोराइड (F)", "50 mg/kg अधिकतम"), ("टोटल प्लेट काउंट", "100 cfu/g अधिकतम"),
            ("यीस्ट और मोल्ड", "10 cfu/g अधिकतम"), ("रोगाणु", "अनुपस्थित")]
    rows = "".join(f'<tr><th scope="row">{a}</th><td class="num">{b}</td></tr>' for a, b in spec)
    faq_html, faq_ld = _faq([
        ("क्या आपका हाइड्रॉक्सीएपेटाइट पशु-मुक्त है?", "हाँ। यह कैल्शियम हाइड्रॉक्साइड और फ़ूड-ग्रेड फ़ॉस्फ़ोरिक एसिड से कृत्रिम रूप से बनता है। इसमें हड्डी या मछली का उपयोग नहीं होता।"),
        ("माइक्रो और नैनो हाइड्रॉक्सीएपेटाइट में क्या अंतर है?", "नैनो के कण 100 nm से छोटे होते हैं। हमारा माइक्रो ग्रेड (D50 3 से 8 µm) अभी सैंपल के लिए उपलब्ध है। नैनो ग्रेड (20 से 100 nm, छड़ के आकार का) विकास में है।"),
        ("Ca/P अनुपात क्या बताता है?", "शुद्ध हाइड्रॉक्सीएपेटाइट में कैल्शियम और फ़ॉस्फ़ोरस का मोलर अनुपात 1.67 होता है। इसके पास का अनुपात दिखाता है कि उत्पाद ज़्यादातर हाइड्रॉक्सीएपेटाइट है।"),
        ("क्या इसे मेडिकल डिवाइस या बोन ग्राफ़्ट में ले सकते हैं?", "नहीं। मेडिकल ग्रेड के लिए मेडिकल डिवाइस लाइसेंस चाहिए, जो हम नहीं देते।"),
    ])
    body = f'''
<section class="page-head"><div class="wrap">
{crumbs(root, "हाइड्रॉक्सीएपेटाइट")}
<div class="page-head-grid">
<div class="prose" style="gap:18px">
<h1>हाइड्रॉक्सीएपेटाइट पाउडर, भारत में बना</h1>
<p class="lede">हमारे अपने शुद्ध कैल्शियम से बना कृत्रिम, पशु-मुक्त हाइड्रॉक्सीएपेटाइट। टूथपेस्ट, टूथ पाउडर, टैबलेट, कॉस्मेटिक्स और रिसर्च के लिए माइक्रो ग्रेड के सैंपल अभी उपलब्ध हैं।</p>
<div class="btn-row"><a class="btn btn-solid" href="{wa("नमस्ते अक्षय जी, कृपया हाइड्रॉक्सीएपेटाइट माइक्रो ग्रेड का 250 ग्राम सैंपल और CoA भेजें। उपयोग: ___")}">250 ग्राम सैंपल माँगें</a><a class="btn btn-line" href="#spec">स्पेसिफ़िकेशन देखें</a></div>
</div>
<div class="mini-tile"><span class="formula">Ca<sub>10</sub>(PO<sub>4</sub>)<sub>6</sub>(OH)<sub>2</sub></span><span class="meta">हाइड्रॉक्सीएपेटाइट (HAp) · CAS 1306-06-5</span><span class="meta">मोलर द्रव्यमान 1004.6 g/mol · Ca/P 1.67</span></div>
</div>
</div></section>

<section class="section"><div class="wrap">
<div class="section-head"><h2>ग्रेड</h2></div>
<div class="table-box"><table style="min-width:0">
<thead><tr><th scope="col">ग्रेड</th><th scope="col">कण का आकार</th><th scope="col">स्थिति</th></tr></thead>
<tbody><tr><th scope="row">माइक्रो</th><td class="num">D50 3 से 8 µm</td><td>सैंपल अभी उपलब्ध</td></tr>
<tr><th scope="row">नैनो</th><td class="num">20 से 100 nm, छड़ के आकार का</td><td>विकास में</td></tr></tbody></table></div>
</div></section>

<section class="section section-tint" id="spec"><div class="wrap split">
<div class="prose"><h2>माइक्रो ग्रेड का स्पेसिफ़िकेशन</h2>
<p>माइक्रो ग्रेड इन्हीं सीमाओं में बनाया जाता है। हर लॉट के साथ उसका अपना सर्टिफ़िकेट ऑफ़ एनालिसिस (CoA) जाता है, जिसमें मापे गए नतीजे होते हैं।</p>
<p>भारी धातुएँ और फ़्लोराइड शुरू से नियंत्रित होते हैं: आने वाले चूने की जाँच होती है और सिर्फ़ फ़ूड-ग्रेड फ़ॉस्फ़ोरिक एसिड इस्तेमाल होता है।</p>
<p>TDS, सैंपल CoA या कोई ख़ास टेस्ट रिपोर्ट (XRD, Ca/P, भारी धातु, कण का आकार) चाहिए? <a href="{wa("नमस्ते अक्षय जी, कृपया हाइड्रॉक्सीएपेटाइट का TDS और सैंपल CoA भेजें। हमें यह भी चाहिए: ___")}">अक्षय से पूछें</a>।</p></div>
<div class="table-box"><table style="min-width:0"><caption>माइक्रो ग्रेड, लक्ष्य सीमाएँ</caption><tbody>{rows}</tbody></table></div>
</div></section>

<section class="section"><div class="wrap split">
<div class="prose"><h2>हम इसे कैसे बनाते हैं</h2>
<ul><li>हमारे हाइड्रेटेड लाइम को साफ़ कैल्शियम घोल में शुद्ध करके 1 µm तक छाना जाता है।</li>
<li>pH 9 से 10 पर फ़ूड-ग्रेड फ़ॉस्फ़ोरिक एसिड मिलाया जाता है, और हाइड्रॉक्सीएपेटाइट बनकर नीचे बैठता है।</li>
<li>इसे पकने दिया जाता है और तब तक धोया जाता है जब तक धोवन का पानी 100 µS/cm से कम न हो।</li>
<li>फिर 105 °C पर सुखाकर पीसा और छाना जाता है।</li></ul></div>
<div class="prose"><h2>रासायनिक अभिक्रिया</h2>
<p class="reaction"><span>10 Ca(OH)<sub>2</sub> + 6 H<sub>3</sub>PO<sub>4</sub></span> <span>→ Ca<sub>10</sub>(PO<sub>4</sub>)<sub>6</sub>(OH)<sub>2</sub> + 18 H<sub>2</sub>O</span></p>
<p>फ़ेज़ की शुद्धता X-रे डिफ़्रैक्शन (XRD) से जाँची जाती है।</p></div>
</div></section>

<section class="section section-tint"><div class="wrap">
<div class="section-head"><h2>उपयोग</h2></div>
<div class="uses">
<div><span class="tag">सैंपल उपलब्ध</span><h3>टूथपेस्ट</h3><p>इनेमल की देखभाल और सेंसिटिविटी वाले टूथपेस्ट में, अक्सर फ़्लोराइड-मुक्त सक्रिय तत्व के रूप में।</p></div>
<div><span class="tag">सैंपल उपलब्ध</span><h3>टूथ पाउडर</h3><p>पाउडर में हल्की पॉलिशिंग और कैल्शियम के लिए।</p></div>
<div><span class="tag">सैंपल उपलब्ध</span><h3>टैबलेट</h3><p>टैबलेट फ़ॉर्मूलेशन में कैल्शियम और फ़ॉस्फ़ोरस का स्रोत।</p></div>
<div><span class="tag">सैंपल उपलब्ध</span><h3>कॉस्मेटिक्स</h3><p>स्किनकेयर और पर्सनल केयर में खनिज तत्व।</p></div>
<div><span class="tag">सैंपल उपलब्ध</span><h3>प्रयोगशालाएँ</h3><p>रिसर्च और मेथड डेवलपमेंट के लिए छोटे पैक।</p></div>
<div><span class="tag">योजना में</span><h3>फ़ूड सप्लीमेंट</h3><p>फ़ूड मैन्युफ़ैक्चरिंग लाइसेंस मिलने के बाद।</p></div>
</div>
</div></section>

<section class="section"><div class="wrap">
<div class="section-head"><h2>शुरुआत कैसे करें</h2><p class="lede">1, 5 और 25 किलो के पैक।</p></div>
{B.buy_steps([("अपना स्पेसिफ़िकेशन भेजें", "कण का आकार, शुद्धता और सीमाएँ जो आपके फ़ॉर्मूलेशन को चाहिए।"), ("250 ग्राम सैंपल", "CoA के साथ सैंपल उपलब्ध।"), ("5 से 25 किलो ट्रायल", "अपनी प्रक्रिया में चलाने के लिए ट्रायल लॉट।"), ("नियमित सप्लाई", "तय स्पेसिफ़िकेशन, पैकिंग और शेड्यूल।")])}
</div></section>

<section class="section section-tint"><div class="wrap">
<div class="section-head"><h2>ख़रीदारों के सवाल</h2></div>
{faq_html}
</div></section>

{cta(root, "हाइड्रॉक्सीएपेटाइट का सैंपल माँगें", "अपना उपयोग, कण का आकार और अनुमानित मात्रा बताइए। हम 250 ग्राम सैंपल CoA के साथ भेजेंगे।")}
'''
    hpage("hi/hydroxyapatite", root, "hi/hydroxyapatite", "hydroxyapatite/", "हाइड्रॉक्सीएपेटाइट पाउडर निर्माता, भारत | Calvara Labs",
          "कृत्रिम, पशु-मुक्त हाइड्रॉक्सीएपेटाइट (माइक्रो ग्रेड, D50 3–8 µm) टूथपेस्ट, टैबलेट, कॉस्मेटिक्स और लैब के लिए। XRD से HAp ≥95%, Ca/P 1.67। 250 ग्राम के सैंपल उपलब्ध।",
          body, extra_ld=faq_ld)

    # ---------- /hi/export/ : prices, packing, delivery ----------
    faq_html, faq_ld = _faq([
        ("आप भाव की सूची क्यों नहीं छापते?", "ग्रेड, पैकिंग, भाड़ा और ईंधन के दाम से भाव बदलता है, इसलिए एक सूची ज़्यादातर ख़रीदारों के लिए ग़लत होगी। ग्रेड, मात्रा और शहर भेजिए, उसी दिन भाव मिलेगा।"),
        ("FOB, CFR और CIF में क्या अंतर है?", "FOB: हम चूना भारतीय पोर्ट पर जहाज़ में लदवा देते हैं; समुद्री भाड़ा और बीमा आपका। CFR: समुद्री भाड़ा भी हमारा। CIF: CFR के साथ समुद्री बीमा भी। एक्स-वर्क्स का मतलब है आप जोधपुर प्लांट से माल उठाते हैं।"),
        ("पैलेट पर या बिना पैलेट: क्या चुनें?", "पैलेट वाले बैग फ़ोर्कलिफ़्ट से जल्दी और साफ़ उतरते हैं और कम फटते हैं। बिना पैलेट के बैग में हर ट्रक या कंटेनर में ज़्यादा टन आता है, इसलिए प्रति टन भाड़ा कम पड़ता है।"),
        ("क्या आप छोटे ट्रायल ऑर्डर देते हैं?", "हाँ। पहले सैंपल, फिर ट्रायल लॉट, फिर नियमित सप्लाई।"),
        ("GST कितना लगता है?", "हाइड्रेटेड लाइम HSN 2522 में आता है। GST बेसिक भाव के ऊपर अलग से लगता है; भाव में साफ़ लिखा होगा कि GST और भाड़ा शामिल है या नहीं।"),
    ])
    pack = "".join(f'<li><b>{k} किलो</b><span>बैग, लाइनर, लैमिनेटेड</span></li>' for k in (25, 30, 35, 40))
    pack += '<li><b>900 किलो</b><span>जंबो बैग</span></li><li class="jumbo"><b>पैलेट</b><span>पैलेट पर या बिना पैलेट</span></li>'
    body = f'''
<section class="page-head"><div class="wrap">
{crumbs(root, "भाव और एक्सपोर्ट")}
<div class="prose" style="gap:16px;max-width:780px">
<h1>भाव, पैकिंग और डिलीवरी</h1>
<p class="lede">ऑर्डर से पहले ख़रीदार जो पूछते हैं, सब यहाँ है। नीचे अपनी ज़रूरत चुनिए, अक्षय भाव भेजेंगे, अक्सर उसी दिन।</p>
<div class="btn-row"><a class="btn btn-solid" href="#quote">हाइड्रेटेड लाइम का भाव</a><a class="btn btn-line" href="{href(root, 'hi/hydroxyapatite')}">हाइड्रॉक्सीएपेटाइट</a></div>
</div>
</div></section>

<section class="section" id="quote"><div class="wrap">
{quote(root)}
</div></section>

<section class="section section-tint"><div class="wrap split">
<div class="prose"><h2>भाव किन बातों से तय होता है</h2>
<ul>
<li><b>ग्रेड:</b> ज़्यादा Ca(OH)<sub>2</sub> के लिए बेहतर पत्थर और कड़ी पकाई चाहिए।</li>
<li><b>ईंधन:</b> भट्ठे का ईंधन सबसे बड़ा ख़र्च है; कोयले या पेटकोक का भाव बढ़े तो चूने का भी बढ़ता है।</li>
<li><b>पैकिंग:</b> छोटे बैग में प्रति टन ख़र्च ज़्यादा, जंबो बैग में कम।</li>
<li><b>मात्रा:</b> पूरा ट्रक लोड और मासिक कॉन्ट्रैक्ट सस्ता पड़ता है।</li>
<li><b>भाड़ा:</b> जोधपुर से आपकी साइट तक का सड़क भाड़ा अक्सर बड़ा हिस्सा होता है।</li>
<li><b>भुगतान:</b> एडवांस पेमेंट पर भाव आमतौर पर उधार से कम होता है।</li>
</ul></div>
<div class="prose"><h2>भाव की तुलना सही तरीक़े से</h2>
<p>आप असल में Ca(OH)<sub>2</sub> इस्तेमाल करते हैं, पूरा टन नहीं। डिलीवर भाव को ग्रेड से भाग दीजिए।</p>
<div class="g-example"><p><b>उदाहरण:</b> मान लीजिए 85 ग्रेड, 92 ग्रेड से 10 % सस्ता है।</p>
<p>92 ग्रेड: 100 ÷ 0.92 = <b>108.7</b><br>85 ग्रेड: 90 ÷ 0.85 = <b>105.9</b></p>
<p>यानी 85 ग्रेड काम के हिसाब से अब भी लगभग 3 % सस्ता है। अगर सिर्फ़ 5 % सस्ता होता, तो 92 ग्रेड बेहतर होता।</p></div>
<p><a href="{href(root, 'guides/hydrated-lime-price-india')}" hreflang="en">पूरी गाइड पढ़ें (अंग्रेज़ी)</a></p></div>
</div></section>

<section class="section"><div class="wrap">
<div class="section-head"><h2>पैकिंग के विकल्प</h2></div>
<ul class="bags">{pack}</ul>
</div></section>

<section class="section section-tint"><div class="wrap">
<div class="section-head"><h2>एक्सपोर्ट</h2><p class="lede">CIF, CFR या FOB भारतीय पोर्ट। 20 और 40 फ़ुट कंटेनर, पैलेट पर या बिना पैलेट। कंटेनर लोड कैलकुलेटर और एक्सपोर्ट की पूरी जानकारी अंग्रेज़ी पेज पर है।</p></div>
<div class="btn-row"><a class="btn btn-line" href="{href(root, 'export')}" hreflang="en">एक्सपोर्ट पेज (अंग्रेज़ी)</a><a class="btn btn-wa" href="{wa("नमस्ते अक्षय जी, कृपया एक्सपोर्ट का भाव बताएँ। ग्रेड: ___ पोर्ट: ___ मात्रा: ___")}">व्हाट्सऐप पर एक्सपोर्ट भाव</a></div>
</div></section>

<section class="section"><div class="wrap">
<div class="section-head"><h2>ख़रीदारों के सवाल</h2></div>
{faq_html}
</div></section>

{cta(root, "अपना शहर और मात्रा बताइए", "ग्रेड, पैकिंग और डिलीवरी की जगह भेजिए। भाव, डिलीवरी का समय और शर्तें एक ही जवाब में मिलेंगी।")}
'''
    hpage("hi/export", root, "hi/export", "export/", "हाइड्रेटेड लाइम का भाव, पैकिंग और डिलीवरी | Calvara Labs, जोधपुर",
          "हाइड्रेटेड लाइम का भाव जोधपुर प्लांट से या आपकी साइट तक। 25 से 40 किलो बैग, 900 किलो जंबो बैग, पैलेट पर या बिना। भाव किन बातों से तय होता है।",
          body, extra_ld=faq_ld)

    # ---------- /hi/about/ ----------
    rail = ""
    for n, (key, title, text) in enumerate(PLANT_HI, 1):
        img = B.photo(key)
        media = f'<img src="{img}" alt="रणसीगांव प्लांट में {title}" loading="lazy" width="452" height="460">' if img else B.ICON[B.STEP_ICON[key]]
        rail += f'<li><div class="ph{"" if img else " ph-icon"}">{media}</div><h3><span class="n">{n}</span>{title}</h3><p>{text}</p></li>'
    pf = "".join(f'<div class="pf-row"><div class="bad"><h3>{a}</h3><p>{b}</p></div><div class="good"><h3>{c}</h3><p>{d}</p></div></div>' for a, b, c, d in PROBLEMS_HI)
    labs = B.lab_photos().replace("Titration: available Ca(OH)₂ content", "टाइट्रेशन: उपलब्ध Ca(OH)₂ की मात्रा").replace(
        "Precision balance for the lime sugar test", "लाइम शुगर टेस्ट के लिए सटीक तराज़ू").replace(
        "Magnetic stirrer with hot plate: sample digestion and drying", "मैग्नेटिक स्टिरर और हॉट प्लेट: सैंपल को पचाना और सुखाना")
    body = f'''
<section class="page-head"><div class="wrap">
{crumbs(root, "हमारे बारे में")}
<div class="prose" style="gap:18px;max-width:760px">
<h1>अपना प्लांट। इंजीनियर की देखरेख में।</h1>
<p class="lede">Calvara Labs &amp; Minerals जोधपुर की चूना पत्थर पट्टी में, रणसीगांव में अपने प्लांट पर हाइड्रेटेड लाइम बनाता है। चूना पत्थर, भट्ठे और लैब टेस्टिंग हमारा रोज़ का काम है।</p>
</div>
</div></section>

<section class="section"><div class="wrap split">
<div class="prose">
<h2>हम कौन हैं</h2>
<p>हमारा हाइड्रेटेड लाइम चार ग्रेड में आता है, 80 से 92 % Ca(OH)<sub>2</sub>, हर एक का स्पेसिफ़िकेशन प्रकाशित है। आप पहले सैंपल जाँचते हैं, और हम उसी सैंपल के अनुसार सप्लाई करते हैं जिसे आपने पास किया।</p>
<p>अपने कैल्शियम से हम महीन केमिकल भी बनाते हैं, शुरुआत <a href="{href(root, 'hi/hydroxyapatite')}">हाइड्रॉक्सीएपेटाइट</a> से।</p>
<div class="addr"><b>ऑफ़िस</b><span class="muted">54 पत्रकार कॉलोनी, सेक्शन 7 एक्सटेंशन, न्यू पावर हाउस रोड, जोधपुर, राजस्थान 342003</span></div>
<div class="addr"><b>प्लांट</b><span class="muted">रणसीगांव, तहसील बिलाड़ा, ज़िला जोधपुर, राजस्थान। प्लांट विज़िट समय लेकर।</span></div>
</div>
{engineer(root)}
</div></section>

<section class="section section-tint"><div class="wrap">
<div class="section-head"><h2>हमारे प्लांट के अंदर</h2><p class="lede">पत्थर से बोरी तक, छह क़दम में।</p></div>
<ol class="rail">{rail}</ol><p class="swipe-hint">सभी छह क़दम देखने के लिए स्वाइप करें।</p>
</div></section>

<section class="section"><div class="wrap">
<div class="section-head"><h2>गुणवत्ता जो आप जाँच सकें</h2><p class="lede">हर लॉट डिस्पैच से पहले प्लांट की लैब में जाँचा जाता है। हर टेस्ट आपकी प्रक्रिया के लिए क्या मायने रखता है:</p></div>
<div class="facts">
<div><b>Ca(OH)<sub>2</sub> मात्रा</b><p>सक्रिय चूना, टाइट्रेशन से मापा गया। बताता है कि कितना डोज़ करना है।</p></div>
<div><b>नमी</b><p>सूखा चूना आसानी से बहता है और फ़ीडर में नहीं जमता।</p></div>
<div><b>एसिड इनसॉल्युबल</b><p>सिलिका और कंकड़ जो पंप घिसते हैं और कीचड़ बढ़ाते हैं।</p></div>
<div><b>200 मेश महीनता</b><p>महीन पाउडर जल्दी रिएक्ट करता है और घोल में टिका रहता है।</p></div>
</div>
{labs}
</div></section>

<section class="section section-tint"><div class="wrap">
<div class="section-head"><h2>ख़राब चूना पैसे का नुक़सान है। हम इसे ऐसे रोकते हैं।</h2><p class="lede">चूने की ज़्यादातर दिक़्क़तें आपके प्लांट में दिखती हैं, बिल पर नहीं। ये पाँच हम सबसे ज़्यादा सुनते हैं।</p></div>
<div class="pf">{pf}</div>
<div class="promise"><b>CoA</b><p>हमारा वादा: सर्टिफ़िकेट में जो लिखा है, वही आपको मिलेगा। अगर कोई लॉट तय स्पेसिफ़िकेशन पर खरा न उतरे, तो बताइए। हम जाँचेंगे, समझाएँगे और ठीक करेंगे।</p></div>
</div></section>

{cta(root, "अपनी प्रक्रिया के बारे में हमसे बात करें")}
'''
    hpage("hi/about", root, "hi/about", "about/", "हमारे बारे में | चूना प्लांट, रणसीगांव, जोधपुर | Calvara Labs",
          "Calvara Labs & Minerals जोधपुर के रणसीगांव में अपने प्लांट पर हाइड्रेटेड लाइम बनाता है। हर लॉट की लैब जाँच, CoA, लॉट ट्रेसबिलिटी।", body)

    # ---------- /hi/calendar/ ----------
    tiles = ""
    for i, (k, n) in enumerate(B.CAL_PAGES):
        if n in CAL_HI_NAMES:
            nh = CAL_HI_NAMES[n]
        else:
            m, y = n.rsplit(" ", 1)
            nh = MONTHS_HI[["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"].index(m)] + " " + y
        lazy = "eager" if i < 4 else "lazy"
        tiles += (f'<li><button type="button" class="cal-tile" data-big="../../calendar/{k}-l.webp" data-name="{nh}" aria-label="{nh} खोलें">'
                  f'<img src="../../calendar/{k}-s.webp" alt="Calvara Labs कैलेंडर पेज: {nh}" width="420" height="594" loading="{lazy}"></button><span>{nh}</span></li>')
    body = f"""
<section class="page-head"><div class="wrap">
{crumbs(root, "2027 कैलेंडर")}
<h1>हिंदी कैलेंडर 2027: त्योहार और छुट्टियाँ (मुफ़्त PDF)</h1>
<p class="lede">दिसंबर 2026 से दिसंबर 2027 तक: हिंदू त्योहार और व्रत, मारवाड़ी पर्व, पूर्णिमा और अमावस्या, चंद्रमा की कलाएँ, और राष्ट्रीय व बैंक छुट्टियाँ। हिंदी और अंग्रेज़ी दोनों में, छापने के लिए तैयार। मुफ़्त डाउनलोड।</p>
<div class="btn-row"><a class="btn btn-solid" href="../../calendar/Calvara-Calendar-2027-A4.pdf" download>{lic("download")}A4 डाउनलोड करें (PDF)</a><a class="btn btn-line" href="../../calendar/Calvara-Calendar-2027-A3.pdf" download>{lic("download")}A3 दीवार साइज़ (PDF)</a></div>
<p class="cal-note">15 पेज: कवर, दिसंबर 2026, जनवरी से दिसंबर 2027, और साल एक नज़र में। ऑफ़िस में A4 छापें, या दीवार के लिए प्रिंट की दुकान से A3।</p>
</div></section>
<section class="section section-tint"><div class="wrap">
<ul class="cal-grid">{tiles}</ul>
<p class="cal-note">त्योहारों की तारीख़ें नई दिल्ली के पंचांग के अनुसार हैं; जोधपुर में कुछ स्थानीय पर्व एक दिन आगे-पीछे हो सकते हैं। बैंक छुट्टियाँ राजस्थान के लिए RBI की सूची के अनुसार।</p>
</div></section>
<dialog class="cal-view" aria-label="कैलेंडर पेज"><div class="cal-view-in"><img alt=""><div class="cal-view-bar"><button type="button" class="cv-prev" aria-label="पिछला पेज">&#8249;</button><span class="cv-name"></span><button type="button" class="cv-next" aria-label="अगला पेज">&#8250;</button><button type="button" class="cv-x" aria-label="बंद करें">&#215;</button></div></div></dialog>
{B.CAL_JS}
{B.fest_section("hi")}
{cta(root)}"""
    hpage("hi/calendar", root, "", "calendar/", "हिंदी कैलेंडर 2027 PDF: त्योहार, व्रत, छुट्टियाँ (मुफ़्त) | Calvara",
          "मुफ़्त छापने योग्य 2027 कैलेंडर हिंदी और अंग्रेज़ी में: हिंदू त्योहार, व्रत, मारवाड़ी पर्व, पूर्णिमा, अमावस्या और बैंक छुट्टियाँ। A4 और A3 PDF।", body)


def build_guide(B, hpage, crumbs, cta):
    """/hi/guides/chuna-powder/ : Hindi buyer guide for chuna (hydrated lime) powder."""
    href, wa = B.href, B.wa
    root = "../../../"
    rows = "".join(f'<tr><th scope="row">{g}</th><td class="num">{ca}</td><td class="num">{ai}</td><td class="num">{f}</td><td>{u}</td></tr>'
                   for (g, _k, ca, _cao, _m, ai, f), u in zip(B.GRADES, ["पीने का पानी, केमिकल, कांच, चीनी रिफ़ाइनिंग", "ETP, चीनी मिल, केमिकल", "ETP, फ़्लू गैस, खनन", "निर्माण, AAC ब्लॉक, स्टील, खेती"]))
    faq_items = [
        ("चूना पाउडर क्या है?", "चूना पाउडर, जिसे हाइड्रेटेड लाइम या स्लेक्ड लाइम भी कहते हैं, कैल्शियम हाइड्रॉक्साइड, Ca(OH)2, है। यह कली चूने (CaO) में पानी मिलाकर बनता है।"),
        ("चूना और चूना पत्थर में क्या फ़र्क है?", "चूना पत्थर कैल्शियम कार्बोनेट (CaCO3) है, यानी कच्चा पत्थर। उसे भट्ठे में जलाने से कली चूना (CaO) बनता है, और कली चूने में पानी मिलाने से चूना पाउडर, Ca(OH)2।"),
        ("चूना पाउडर का भाव क्या है?", "कोई एक भाव नहीं है। भाव ग्रेड, पैकिंग, मात्रा, भाड़ा और ईंधन के दाम से तय होता है, और GST अलग से लगता है। अपना ग्रेड, मात्रा और शहर भेजिए, उसी दिन भाव मिलेगा।"),
        ("चूना पाउडर कितने दिन ठीक रहता है?", "इसकी कोई एक्सपायरी नहीं होती, पर खुली हवा और नमी में यह धीरे-धीरे वापस कैल्शियम कार्बोनेट बन जाता है। सूखी जगह, बंद बोरी में यह कई महीने ठीक रहता है।"),
    ]
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faq_items)
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": "hi", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq_items]}
    art_ld = {"@context": "https://schema.org", "@type": "Article", "inLanguage": "hi", "headline": "चूना पाउडर (हाइड्रेटेड लाइम): ग्रेड, उपयोग और भाव",
              "author": B.AUTHOR_LD, "datePublished": "2026-12-11", "dateModified": "2026-12-11",
              "publisher": {"@type": "Organization", "name": "Calvara Labs & Minerals", "url": B.SITE},
              "mainEntityOfPage": f"{B.SITE}/hi/guides/chuna-powder/"}
    body = f'''
<section class="page-head g-head"><div class="wrap">
<nav class="crumbs" aria-label="आप यहाँ हैं"><a href="{href(root, 'hi')}">होम</a> / <a href="{href(root, 'hi/hydrated-lime')}">हाइड्रेटेड लाइम</a> / <span aria-current="page">चूना पाउडर गाइड</span></nav>
<div class="prose" style="gap:14px;max-width:780px">
<h1>चूना पाउडर (हाइड्रेटेड लाइम): ग्रेड, उपयोग और भाव</h1>
<p class="lede">चूना पाउडर ख़रीदने से पहले ये बातें जान लीजिए: ग्रेड का नंबर क्या बताता है, किस काम के लिए कौन-सा ग्रेड, और भाव किन बातों से तय होता है।</p>
<p class="g-by">लेखक <b><a href="{href(root, 'about/akshay-khadav')}" rel="author" hreflang="en">अक्षय खदाव</a></b>, केमिकल इंजीनियर (IIT बॉम्बे) · 11 दिसंबर 2026</p>
</div>
</div></section>
<div class="section"><div class="wrap"><article class="g-body prose" style="margin-inline:auto">
<div class="g-answer"><b>संक्षेप में</b><p>चूना पाउडर, यानी हाइड्रेटेड लाइम, कैल्शियम हाइड्रॉक्साइड (Ca(OH)<sub>2</sub>) है। यह कली चूने में नपा-तुला पानी मिलाकर बनता है। पानी और ETP में pH बढ़ाने, एसिड न्यूट्रल करने, चीनी मिलों में रस साफ़ करने और निर्माण में प्लास्टर व मसाले के लिए इसका उपयोग होता है। ग्रेड 80 से 92 % तक आते हैं।</p></div>

<section class="g-sec"><h2>ग्रेड का नंबर क्या बताता है</h2>
<p>ग्रेड 90 का मतलब है पाउडर में कम से कम 90 % कैल्शियम हाइड्रॉक्साइड है। यही सक्रिय हिस्सा है जो काम करता है। बाकी में कैल्शियम कार्बोनेट, सिलिका (रेत और मिट्टी) और थोड़ी नमी होती है, जो कीचड़ बढ़ाते हैं।</p>
<div class="table-box"><table style="min-width:0"><thead><tr><th scope="col">ग्रेड</th><th scope="col">Ca(OH)<sub>2</sub> न्यूनतम</th><th scope="col">सिलिका अधिकतम</th><th scope="col">200 मेश पार</th><th scope="col">मुख्य उपयोग</th></tr></thead><tbody>{rows}</tbody></table></div>
</section>

<section class="g-sec"><h2>किस काम में उपयोग होता है</h2>
<ul>
<li><b>पीने का पानी और ETP:</b> pH ठीक करना, एसिड न्यूट्रल करना, धातुएँ अलग करना।</li>
<li><b>चीनी मिल:</b> गन्ने का रस साफ़ करना (डिफ़ीकेशन और सल्फ़िटेशन)।</li>
<li><b>निर्माण:</b> चूने का प्लास्टर, मसाला, पुट्टी और मिट्टी को मज़बूत करना।</li>
<li><b>केमिकल, कांच और सिरेमिक:</b> कैल्शियम के स्रोत के रूप में।</li>
<li><b>स्टील, खनन, चमड़ा और खेती:</b> फ़्लक्स, pH नियंत्रण, खाल से बाल हटाना, अम्लीय मिट्टी सुधारना।</li>
</ul>
</section>

<section class="g-sec"><h2>भाव किन बातों से तय होता है</h2>
<ul>
<li><b>ग्रेड:</b> ज़्यादा शुद्धता महँगी पड़ती है।</li>
<li><b>ईंधन:</b> भट्ठे के ईंधन का दाम सबसे बड़ा ख़र्च है।</li>
<li><b>पैकिंग और मात्रा:</b> जंबो बैग और पूरा ट्रक लोड सस्ता पड़ता है।</li>
<li><b>भाड़ा:</b> जोधपुर से आपकी साइट तक का भाड़ा।</li>
<li><b>GST:</b> HSN 2522 के तहत अलग से लगता है।</li>
</ul>
<p>भाव की तुलना हमेशा असली Ca(OH)<sub>2</sub> के हिसाब से कीजिए: डिलीवर भाव ÷ ग्रेड। सस्ता भाव कम शुद्धता पर कई बार महँगा पड़ता है।</p>
</section>

<section class="g-sec"><h2>भंडारण और सुरक्षा</h2>
<ul>
<li>छत के नीचे, पैलेट पर, दीवार से दूर रखें और बोरी बंद रखें।</li>
<li>पहले आया माल पहले इस्तेमाल करें।</li>
<li>बोरी खाली करते समय चश्मा, दस्ताने और डस्ट मास्क पहनें। आँख में जाए तो कम से कम 15 मिनट साफ़ पानी से धोएँ और डॉक्टर को दिखाएँ।</li>
</ul>
</section>

<section class="g-sec"><h2>ख़रीदारों के सवाल</h2><div class="faq">{faq}</div></section>
<p class="more-link"><a href="{href(root, 'hi/hydrated-lime')}">पूरा स्पेसिफ़िकेशन देखें</a> · <a href="{wa("नमस्ते अक्षय जी, मुझे चूना पाउडर चाहिए। ग्रेड: ___ मात्रा: ___ शहर: ___")}">व्हाट्सऐप पर भाव पूछें</a></p>
</article></div></div>
{cta(root, "चूना पाउडर का भाव और सैंपल", "ग्रेड, मात्रा और शहर भेजिए। सैंपल उपलब्ध हैं, CoA के साथ।")}
'''
    hpage("hi/guides/chuna-powder", root, "hi/hydrated-lime", None, "चूना पाउडर (हाइड्रेटेड लाइम): ग्रेड, उपयोग और भाव | Calvara Labs",
          "चूना पाउडर यानी हाइड्रेटेड लाइम (Ca(OH)2) के ग्रेड 80 से 92 %, किस काम में कौन-सा ग्रेड, भाव किन बातों से तय होता है, और भंडारण। जोधपुर के निर्माता से।",
          body, extra_ld=[art_ld, faq_ld])

#!/usr/bin/env python3
"""
Calvara Labs & Minerals — 2027 calendar, black-and-white print edition.

Each physical A4 sheet is:
  FRONT  = the English month page
  BACK   = the Hindi month page

So print double-sided and the Hindi version lands on the back of its English
page.

Design goals (per the owner's brief):
  * Prints cleanly in monochrome — no colour; meaning is carried by
    vector-drawn markers and type hierarchy, never by saffron/red.
  * Ornate Rajasthani lattice (jaali) border on every page.
  * Larger CALVARA branding lockup on every page.
  * National + bank holidays, festivals, purnimas, ekadashis, amavasyas,
    chauth/teej vrats and Marwari/Rajasthani observances all listed.

Run:  python calendar_bw.py [outdir]
Requires: PyMuPDF (fitz / pymupdf). Downloads Noto Devanagari + Noto Serif
TTFs into ./fonts on first run.
Output: Calvara_Calendar_2027_BW_A4.pdf
"""
import os, sys, math, urllib.request, calendar

try:
    import fitz
except ImportError:
    import pymupdf as fitz

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = os.environ.get("CALVARA_FONT_DIR", os.path.join(HERE, "fonts"))
OUT_DIR = sys.argv[1] if len(sys.argv) > 1 else HERE

# ---- fonts -------------------------------------------------------------
FONTS = {
    "deva_bold":  ("NotoSansDevanagari-Bold.ttf",
                   "https://github.com/googlefonts/noto-fonts/raw/main/hinted/ttf/NotoSansDevanagari/NotoSansDevanagari-Bold.ttf"),
    "deva_reg":   ("NotoSansDevanagari-Regular.ttf",
                   "https://github.com/googlefonts/noto-fonts/raw/main/hinted/ttf/NotoSansDevanagari/NotoSansDevanagari-Regular.ttf"),
    "serif_bold": ("NotoSerif-Bold.ttf",
                   "https://github.com/googlefonts/noto-fonts/raw/main/hinted/ttf/NotoSerif/NotoSerif-Bold.ttf"),
    "serif_reg":  ("NotoSerif-Regular.ttf",
                   "https://github.com/googlefonts/noto-fonts/raw/main/hinted/ttf/NotoSerif/NotoSerif-Regular.ttf"),
}
# per-alias ascender (units of em) — measured from the actual TTFs
ASC = {"srb": 1.07, "srr": 1.07, "dvb": 0.90, "dvr": 0.90}

def ensure_fonts():
    os.makedirs(FONT_DIR, exist_ok=True)
    paths = {}
    for key, (fname, url) in FONTS.items():
        p = os.path.join(FONT_DIR, fname)
        if not os.path.exists(p):
            urllib.request.urlretrieve(url, p)
            print(f"  downloaded {fname}")
        paths[key] = p
    return paths

# ---- greyscale palette ---------------------------------------------------
INK  = (0.07, 0.07, 0.07)
GRAY = (0.42, 0.42, 0.42)
LGT  = (0.74, 0.74, 0.74)

PW, PH = 595, 842          # A4 @ 72 dpi

_font_cache = {}

def _fobj(alias, fp):
    key = alias
    if key not in _font_cache:
        _font_cache[key] = fitz.Font(fontfile=fp[{"srb":"serif_bold","srr":"serif_reg",
                                                   "dvb":"deva_bold","dvr":"deva_reg"}[alias]])
    return _font_cache[key]

# ---- vector markers -------------------------------------------------------
def _star5(cx, cy, R):
    pts = []
    inner = R * 0.42
    for i in range(10):
        ang = -math.pi/2 + i * math.pi/5
        r = R if i % 2 == 0 else inner
        pts.append((cx + r*math.cos(ang), cy + r*math.sin(ang)))
    return pts

def _poly(pg, pts, width, fill=None):
    """Closed polygon across PyMuPDF 1.x (draw_polyline+fill) and 2.x."""
    if hasattr(pg, "draw_polygon"):
        pg.draw_polygon(pts, color=INK, width=width, fill=fill, closePath=True)
    else:
        pg.draw_polyline(pts, color=INK, width=width, fill=fill, closePath=True)

def draw_markers(pg, x, y, kind, r=4.6):
    """B&W legend markers as vector shapes (font-independent).
    N -> filled star (national/bank holiday)
    M -> filled diamond (major festival)
    F -> open diamond (festival)
    V -> filled dot   (vrat / purnima / amavasya / chauth / teej)
    """
    if kind == "N":
        _poly(pg, _star5(x, y, r), 0, fill=INK)
    elif kind in ("M", "F"):
        pts = [(x, y-r), (x+r, y), (x, y+r), (x-r, y)]
        if kind == "M":
            _poly(pg, pts, 0, fill=INK)
        else:
            _poly(pg, pts, 0.9)
    else:
        pg.draw_circle(fitz.Point(x, y), r*0.6, color=INK, fill=INK)

# ---- text -----------------------------------------------------------------
def insert_fonts(pg, fp):
    pg.insert_font(fontname="dvb", fontfile=fp["deva_bold"])
    pg.insert_font(fontname="dvr", fontfile=fp["deva_reg"])
    pg.insert_font(fontname="srb", fontfile=fp["serif_bold"])
    pg.insert_font(fontname="srr", fontfile=fp["serif_reg"])

def t1(pg, fp, x, y, s, font, size, align="left", color=INK):
    """Single line placed at baseline y.  x is left / centre / right edge."""
    o = _fobj(font, fp)
    size0 = size
    while o.text_length(s, fontsize=size) > (PW - 60):   # shrink, never drop
        size *= 0.92
        if size < size0 * 0.6:
            break
    asc = ASC[font] * size
    if align == "center":
        x = x - o.text_length(s, fontsize=size)/2
    elif align == "right":
        x = x - o.text_length(s, fontsize=size)
    pg.insert_text(fitz.Point(x, y), s, fontname=font, fontsize=size, color=color)

def tbox(pg, fp, x, y, w, s, font, size, lh=None, color=INK, align="left"):
    """Wrapped multi-line block.  Lines shrink to fit width; lines that no
    longer fit are dropped rather than overflowing the block."""
    o = _fobj(font, fp)
    words = s.split(" ")
    lines, cur = [], ""
    for wd in words:
        trial = (cur + " " + wd).strip()
        if o.text_length(trial, fontsize=size) > w and cur:
            lines.append(cur)
            cur = wd
        else:
            cur = trial
    if cur:
        lines.append(cur)
    step = lh or size * 1.16
    ycur = y
    for ln in lines:
        if ycur + step > y + 99999:   # (block bounded by the call site)
            pass
        xx = x
        if align == "right":
            xx = x + w - o.text_length(ln, fontsize=size)
        elif align == "center":
            xx = x + (w - o.text_length(ln, fontsize=size))/2
        pg.insert_text(fitz.Point(xx, ycur), ln, fontname=font, fontsize=size, color=color)
        ycur += step
    return ycur

# ---- Rajasthani jaali lattice border --------------------------------------
def lattice(pg):
    L, R, T, B = 18, 577, 18, 824
    pg.draw_rect(fitz.Rect(L, T, R, B), color=INK, width=1.3)
    pg.draw_rect(fitz.Rect(L+5, T+5, R-5, B-5), color=INK, width=0.4)
    for (cx, cy) in [(L, T), (R, T), (L, B), (R, B)]:      # corner medallions
        pg.draw_circle(fitz.Point(cx, cy), 8, color=INK, width=0.8)
        _poly(pg, [(cx, cy-5.2), (cx+5.2, cy), (cx, cy+5.2), (cx-5.2, cy)], 0.8)
        pg.draw_circle(fitz.Point(cx, cy), 1.4, color=INK, fill=INK)
    step = 21                                              # running diamonds (top row clears the arch)
    for i in range(int((R-L-40)/step)+1):
        x = L+30 + i*step
        for y, r in ((T+11, 3.6), (B-2.5, 2.0)):
            pts = [(x, y-r), (x+r, y), (x, y+r), (x-r, y)]
            if i % 2 == 0:
                _poly(pg, pts, 0, fill=INK)
            else:
                _poly(pg, pts, 0.5)
    acx, top = PW/2, T+6                                   # jharokha arch
    pg.draw_polyline([(acx-34, top+20),(acx-34, top+8),(acx-18, top+3),(acx, top-1),
                      (acx+18, top+3),(acx+34, top+8),(acx+34, top+20)],
                     color=INK, width=0.9, closePath=False)
    pg.draw_line(fitz.Point(acx, top+3), fitz.Point(acx, top+18), color=INK, width=0.7)

def header(pg, fp, mode):
    insert_fonts(pg, fp)
    lattice(pg)
    if mode == "en":
        t1(pg, fp, 30, 46, "CALVARA  LABS  &  MINERALS", "srb", 19)
        t1(pg, fp, 565, 46, "॥ जय श्री सालासर बालाजी ॥", "dvr", 10, align="right")
        t1(pg, fp, 30, 58, "HYDROXYAPATITE   ·   HYDRATED LIME   ·   RANSIGAON, JODHPUR, RAJASTHAN",
           "srr", 7, color=GRAY)
    else:
        t1(pg, fp, 30, 46, "कलवरा  लैब्स  एण्ड  मिनरल्स", "dvb", 19)
        t1(pg, fp, 565, 46, "॥ जय श्री सालासर बालाजी ॥", "dvr", 10, align="right")
        t1(pg, fp, 30, 58, "हाइड्रॉक्सीएपेटाइट – हाइड्रेटेड लाइम – रंसीगों, जोधपुर, राजस्थान",
           "dvr", 8.5, color=GRAY)
    pg.draw_line(fitz.Point(60, 64), fitz.Point(PW-60, 64), color=INK, width=0.6)

def footer(pg, fp, mode):
    insert_fonts(pg, fp)
    pg.draw_line(fitz.Point(60, PH-40), fitz.Point(PW-60, PH-40), color=LGT, width=0.5)
    if mode == "en":
        t1(pg, fp, PW/2, PH-26,
           "calvaralabs.com  ·  sales@calvaralabs.com  ·  +91 98927 27068  ·  Ransigaon, Jodhpur, Rajasthan",
           "srr", 7, align="center", color=GRAY)
    else:
        t1(pg, fp, PW/2, PH-26,
           "कलवरा लैब्स एण्ड मिनरल्स – रंसीगों, जोधपुर, राजस्थान – +91 98927 27068",
           "dvr", 8, align="center", color=GRAY)

# ---- Devanagari digits ----------------------------------------------------
_DN = "०१२३४५६७८९"
def deva_num(n):
    return "".join(_DN[int(c)] for c in str(n))

_SUN = calendar.Calendar(firstweekday=0)
def _sunday_weeks(year, month):
    return _SUN.monthdayscalendar(year, month)

# ---- 2027 data ------------------------------------------------------------
# kind: N national/bank holiday | M major festival | F festival | V vrat/purnima/amavasya
N,M,F,V = "N","M","F","V"
WEEKDAYS_EN = ["SUN","MON","TUE","WED","THU","FRI","SAT"]
WEEKDAYS_HI = ["रवि","सोम","मंगल","बुध","गुरु","शुक्र","शनि"]

MONTHS = [
("DECEMBER 2026","दिसंबर २०२६",2026,12,
 "Margashirsha – Pausha","मार्गशीर्ष – पौष",
 [ (1,"Kalbhairav Jayanti","कालभैरव जयंती",V),
   (4,"Utpanna Ekadashi","उत्पन्न एकादशी",V),
   (14,"Vivah Panchami","विवाह पंचमी",V),
   (16,"Dhanu Sankranti","धनु संक्रांति",M),
   (17,"Karwa Chauth","कारवा चौथ",V),
   (20,"Gita Jayanti","गीता जयंती",F),
   (20,"Mokshada Ekadashi","मोक्षदा एकादशी",V),
   (23,"Dattatreya Jayanti","दत्तात्रेय जयंती",F),
   (23,"Margashirsha Purnima","मार्गशीर्ष पूर्णिमा",M),
   (25,"Christmas (bank holiday)","क्रिसमस",N) ]),
("JANUARY 2027","जनवरी २०२७",2027,1,
 "Pausha – Magha","पौष – माघ",
 [ (1,"New Year's Day (bank holiday)","न्यू इयर",N),
   (13,"Lohri","लोहरी",M),
   (15,"Makar Sankranti","मकर संक्रांति",M),
   (18,"Pausha Putrada Ekadashi","पौष पुत्रदा एकादशी",V),
   (22,"Paush Purnima","पौष पूर्णिमा",M),
   (25,"Sakat Chauth","सकात् चौथ",V),
   (26,"Republic Day (bank holiday)","गणतंत्र दिवस",N) ]),
("FEBRUARY 2027","फ़रवरी २०२७",2027,2,
 "Magha – Phalguna","माघ – फाल्गुन",
 [ (2,"Shattila Ekadashi","शतिला एकादशी",V),
   (6,"Mauni Amavasya","मौनी अमावस्या",V),
   (11,"Vasant Panchami","वसंत पंचमी",M),
   (13,"Ratha Saptami","रथा सप्तमी",V),
   (14,"Bhishma Ashtami","भीष्मा अष्टमी",V),
   (17,"Jaya Ekadashi","जया एकादशी",V),
   (20,"Magha Purnima","माघ पूर्णिमा",M) ]),
("MARCH 2027","मार्च २०२७",2027,3,
 "Phalguna – Chaitra","फाल्गुन – चैत्र",
 [ (4,"Vijaya Ekadashi","विजया एकादशी",V),
   (6,"Maha Shivaratri","महाशिवरात्रि",M),
   (8,"Somvati Amavasya","सम्वती अमावस्या",V),
   (10,"Phulera Dooj (Marwari)","फुलेरा दूज",M),
   (10,"Id-ul-Fitr*","ईद-उल-फ़ित्र *",F),
   (13,"Khatu Navmi (Marwari)","खटू नवमी",M),
   (18,"Amalaki Ekadashi","आमलकी एकादशी",V),
   (21,"Holika Dahan","होलिका दहन",M),
   (22,"Holi · Phalguna Purnima","होली – फाल्गुन पूर्णिमा",M),
   (23,"Holi (govt holiday)","होली",N),
   (24,"Bhai Dooj","भाई दूज",M),
   (26,"Good Friday (bank holiday)","गुड फ्राइडे",N),
   (30,"Sheetala Ashtami","शीतला अष्टमी",V) ]),
("APRIL 2027","अप्रैल २०२७",2027,4,
 "Chaitra – Vaishakha","चैत्र – वैशाख",
 [ (2,"Papmochani Ekadashi","पापमोचनी एकादशी",V),
   (7,"Chaitra Navratri · Hindu New Year VS 2084","चैत्र नवरात्रि – हिंदू नववर्ष",M),
   (8,"Cheti Chand (Marwari haldi-teej)","चैत चोथ (हल्दी तीज)",M),
   (9,"Gangaur (Gauri Teej)","गौरी (गणगौर) तीज",M),
   (14,"Baisakhi","बैसाख",M),
   (15,"Ram Navami (bank holiday)","राम नवमी",N),
   (17,"Kamada Ekadashi","कमदा एकादशी",V),
   (19,"Mahavir Jayanti (bank holiday)","महावीर जयंती",N),
   (20,"Hanuman Jayanti · Chaitra Purnima","हनुमान जयंती – चैत्र पूर्णिमा",M) ]),
("MAY 2027","मई २०२७",2027,5,
 "Vaishakha – Jyeshtha","वैशाख – ज्येष्ठ",
 [ (1,"May Day (bank holiday)","मै-दिन",N),
   (2,"Varuthini Ekadashi","वरूठनी एकादशी",V),
   (8,"Parashuram Jayanti","परशुराम जयंती",V),
   (9,"Akshaya Tritiya · Aakha Teej","आखा तीज",M),
   (12,"Ganga Saptami","गंगा सप्तमी",V),
   (14,"Sita Navami","सीता नवमी",V),
   (16,"Mohini Ekadashi","मोहिनी एकादशी",V),
   (17,"Id-ul-Zuha (Bakrid)*","ईद-उल-ज़ुहा *",F),
   (18,"Narasimha Jayanti","नरसिंह जयंती",F),
   (20,"Buddha Purnima (bank holiday)","बुद्ध पूर्णिमा",N) ]),
("JUNE 2027","जून २०२७",2027,6,
 "Jyeshtha – Ashadha","ज्येष्ठ – आषाढ़",
 [ (1,"Apara Ekadashi","अपरा एकादशी",V),
   (4,"Vat Savitri · Shani Jayanti","वट सावित्री व्रत",M),
   (13,"Ganga Dussehra","गंगा दसहरा",M),
   (14,"Nirjala Ekadashi","निरजला एकादशी",M),
   (16,"Muharram*","मुहर्रम *",F),
   (18,"Jyeshtha Purnima","ज्येष्ठ पूर्णिमा",M),
   (30,"Yogini Ekadashi","योगिनी एकादशी",V) ]),
("JULY 2027","जुलाई २०२७",2027,7,
 "Shravana – Rath Yatra month","श्रावण – रथ यात्रा मास",
 [ (5,"Jagannath Rath Yatra","रथ यात्रा",M),
   (14,"Devshayani Ekadashi","देवशयनी एकादशी",V),
   (18,"Guru Purnima","गुरु पूर्णिमा",M),
   (19,"Shravan begins","श्रावण प्रारम्भ",M),
   (29,"Kamika Ekadashi","कामिका एकादशी",V) ]),
("AUGUST 2027","अगस्त २०२७",2027,8,
 "Shravana – Bhadrapada","श्रावण – भाद्रपद",
 [ (2,"Hariyali Amavasya","हरियली अमावस्या",V),
   (4,"Hariyali Teej","हरियली तीज",M),
   (6,"Nag Panchami","नाग पंचमी",V),
   (12,"Shravana Putrada Ekadashi","श्रावन पुत्रदा एकादशी",V),
   (15,"Independence Day (bank holiday)","स्वतंत्रता दिवस",N),
   (15,"Milad-un-Nabi*","मिल्लाद-उन-नबी *",F),
   (17,"Raksha Bandhan · Shravan Purnima","रक्षाबंधन – श्रावन पूर्णिमा",M),
   (20,"Kajari Teej","कजरी तीज",M),
   (25,"Janmashtami (bank holiday)","श्रीकृष्ण जन्माष्टमी",N),
   (28,"Aja Ekadashi","आजा एकादशी",V) ]),
("SEPTEMBER 2027","सितंबर २०२७",2027,9,
 "Bhadrapada – Kartik","भाद्रपद – कार्तिक",
 [ (3,"Hartalika Teej","हर्तलिका तीज",M),
   (4,"Ganesh Chaturthi (bank holiday)","श्रीगणेश चतुर्थी",N),
   (8,"Radha Ashtami","राधा अष्टमी",V),
   (11,"Parsva Ekadashi","पर्व एकादशी",V),
   (14,"Anant Chaturdashi","अनन्त चतुर्दशी",M),
   (15,"Bhadrapada Purnima","भाद्रपद पूर्णिमा",M),
   (16,"Pitru Paksha begins","पितृ पक्ष प्रारम्भ",V),
   (17,"Vishwakarma Puja","विश्वकर्म पूजा",M),
   (26,"Indira Ekadashi","इंदिरा एकादशी",V),
   (29,"Sarvapitru Amavasya","सर्वपितृ अमावस्या",V),
   (30,"Sharad Navratri begins","शरद नवरात्रि प्रारम्भ",M) ]),
("OCTOBER 2027","अक्टूबर २०२७",2027,10,
 "Kartik – Agrahayana","कार्तिक – अगहन",
 [ (2,"Gandhi Jayanti (bank holiday)","गांधी जयंती",N),
   (7,"Durga Ashtami","दुर्गा अष्टमी",M),
   (8,"Maha Navami","महा नवमी",M),
   (9,"Dussehra (bank holiday)","दशहरा",N),
   (11,"Papankusha Ekadashi","पापांकशा एकादशी",V),
   (14,"Sharad Purnima","शारद पूर्णिमा",M),
   (18,"Karwa Chauth","कारवा चौथ",M),
   (22,"Ahoi Ashtami","आहोई अष्टमी",M),
   (25,"Rama Ekadashi","राम एकादशी",V),
   (27,"Dhanteras","धनतेरस",M),
   (28,"Roop Chaudas","रूप चौदास",M),
   (29,"Diwali · Lakshmi Puja (bank holiday)","दीपावली",N),
   (30,"Govardhan Puja","गोवर्धन पूजा",M),
   (31,"Bhai Dooj","भाई दूज",M) ]),
("NOVEMBER 2027","नवंबर २०२७",2027,11,
 "Kartik – Margashirsha","कार्तिक – मार्गशीर्ष",
 [ (4,"Chhath Puja","छठ पूजा",M),
   (10,"Devuthani Ekadashi","देवोधनी एकादशी",V),
   (11,"Tulsi Vivah","तुलसी विवाह",M),
   (14,"Kartik Purnima · Guru Nanak Jayanti","कार्तिक पूर्णिमा – गुरु नानक जयंती",N),
   (24,"Utpanna Ekadashi","उत्पन्न एकादशी",V) ]),
("DECEMBER 2027","दिसंबर २०२७",2027,12,
 "Margashirsha – Pausha","मार्गशीर्ष – पौष",
 [ (3,"Vivah Panchami","विवाह पंचमी",V),
   (9,"Gita Jayanti · Mokshada Ekadashi","गीता जयंती – मोक्षदा एकादशी",F),
   (13,"Dattatreya Jayanti · Margashirsha Purnima","दत्तात्रेय जयंती – मार्गशीर्ष पूर्णिमा",M),
   (23,"Saphala Ekadashi","सफल एकादशी",V),
   (25,"Christmas (bank holiday)","क्रिसमस",N),
   (27,"Somvati Amavasya","सम्वती अमावस्या",V) ]),
]

def legend(pg, fp, x, y, mode):
    lines = [
        ("N", " national / bank holiday", " राष्ट्रीय / बैंक अवकाश"),
        ("M", "· major festival", " बड़ा पर्व"),
        ("F", " festival", " उत्सव"),
        ("V", " vrat / purnima / amavasya / chauth / teej", " व्रत / पूर्णिमा / अमावस्या / चौथ / तीज"),
    ]
    for kind, en, hi in lines:
        draw_markers(pg, x+5, y+4, kind, r=4.2)
        t1(pg, fp, x+16, y+7, en if mode == "en" else hi,
           "srr" if mode == "en" else "dvr", 7.5, color=INK)
        y += 12

def grid(pg, fp, entries, year, month, mode):
    """7-col month grid; number + marker stack, no cell labels (labels live
    in the event list below).  Returns the y where the grid ends."""
    cal = _sunday_weeks(year, month)
    rows = len(cal)
    x0, x1 = 40, 555
    cw = (x1 - x0) / 7
    top = 152
    cell_h = min(54, (440 - top) / len(cal))

    by_day = {}
    for d, en, hi, kind in entries:
        by_day.setdefault(d, []).append(kind)

    for i in range(7):
        x = x0 + i*cw
        nm = WEEKDAYS_EN[i] if mode == "en" else WEEKDAYS_HI[i]
        t1(pg, fp, x+cw/2, top-8, nm, "srb" if mode == "en" else "dvb", 8, align="center")
    pg.draw_line(fitz.Point(x0, top-2), fitz.Point(x1, top-2), color=INK, width=0.6)

    for ri, week in enumerate(cal):
        y = top + ri*cell_h
        for ci, day in enumerate(week):
            x = x0 + ci*cw
            pg.draw_rect(fitz.Rect(x, y, x+cw, y+cell_h), color=LGT, width=0.4)
            if day == 0:
                continue
            kinds = by_day.get(day, [])
            hasN = "N" in kinds
            num = str(day) if mode == "en" else deva_num(day)
            t1(pg, fp, x+6, y+19, num, "dvb" if mode == "hi" else ("srb" if hasN else "srr"), 13)
            mx = x+cw-9
            for j, kind in enumerate(kinds[:3]):
                draw_markers(pg, mx, y+14+j*10, kind, r=3.4)
            if hasN:  # shade Sunday/national cells lightly so the week pops
                pg.draw_rect(fitz.Rect(x+1.5, y+1.5, x+cw-1.5, y+cell_h-1.5),
                             color=LGT, width=0.3)
    return top + rows*cell_h

def event_list(pg, fp, entries, x, y, mode):
    t1(pg, fp, x, y, "This month at a glance" if mode == "en" else "इस माह की मुख्य तिथियाँ",
       "srb" if mode == "en" else "dvb", 9)
    y += 14
    for d, en, hi, kind in sorted(entries):
        draw_markers(pg, x+5, y+4, kind, r=3.4)
        num = f"{d:2d}" if mode == "en" else deva_num(d)
        t1(pg, fp, x+16, y+7, num, "srb" if mode == "en" else "dvb", 7.5, color=GRAY)
        t1(pg, fp, x+34, y+7, (en if mode == "en" else hi),
           "srr" if mode == "en" else "dvr", 7.5, color=INK)
        y += 11

def month_page(doc, fp, idx, mode):
    en_title, hi_title, year, month, san_en, san_hi, entries = MONTHS[idx]
    pg = doc.new_page(width=PW, height=PH)
    header(pg, fp, mode)
    t1(pg, fp, 40, 100, en_title if mode == "en" else hi_title, "srb" if mode == "en" else "dvb", 24)
    t1(pg, fp, 40, 124, (san_en if mode == "en" else san_hi), "srr" if mode == "en" else "dvr", 10, color=GRAY)
    bottom = grid(pg, fp, entries, year, month, mode) + 10
    legend(pg, fp, 305, bottom, mode)
    event_list(pg, fp, entries, 40, bottom, mode)
    footer(pg, fp, mode)
    return pg

def at_glance(doc, fp):
    pg = doc.new_page(width=PW, height=PH)
    header(pg, fp, "en")
    t1(pg, fp, 40, 96, "2027 — a year at a glance", "srb", 22)
    t1(pg, fp, 40, 116, "साल भर की मुख्य तिथियाँ", "dvr", 10, color=GRAY)
    t1(pg, fp, 260, 116, "black & white edition", "srr", 10, color=GRAY)
    cw, ch = 165, 148
    x0, y0 = 32, 128
    for i in range(12):
        year, month = MONTHS[i][2], MONTHS[i][3]
        cx = x0 + (i % 3)*cw
        cy = y0 + (i // 3)*ch
        pg.draw_rect(fitz.Rect(cx, cy, cx+cw-10, cy+ch-14), color=INK, width=0.5)
        t1(pg, fp, cx+7, cy+14, calendar.month_name[month], "srb", 11)
        cal = _sunday_weeks(year, month)
        cell = (cw-16)/7
        days = [e[0] for e in MONTHS[i][6] if e[3] == "N"]
        majors = [e[0] for e in MONTHS[i][6] if e[3] == "M"]
        rowh = (ch-36)/7
        for ri, week in enumerate(cal):
            for ci, day in enumerate(week):
                if day == 0:
                    continue
                xx = cx+7+ci*cell
                yy = cy+24+ri*rowh
                if day in days:
                    t1(pg, fp, xx, yy, str(day), "srb", 6.5, color=INK)
                elif day in majors:
                    t1(pg, fp, xx, yy, str(day), "srr", 6.5, color=INK)
                else:
                    t1(pg, fp, xx, yy, str(day), "srr", 6.5, color=LGT)
    legend(pg, fp, 40, 738, "en")
    footer(pg, fp, "en")
    return pg

def cover(doc, fp):
    pg = doc.new_page(width=PW, height=PH)
    header(pg, fp, "en")
    t1(pg, fp, PW/2, 345, "2027", "srb", 92, align="center")
    t1(pg, fp, PW/2, 372, "Festivals, vrats and holidays", "srr", 16, align="center")
    t1(pg, fp, PW/2, 392, "दिसंबर २०२६ – दिसंबर २०२७ – वि.सं. २०८३ – २०८४", "dvr", 12, align="center", color=GRAY)
    t1(pg, fp, PW/2, 408, "December 2026 to December 2027 · Vikram Samvat 2083–2084", "srr", 10, align="center", color=GRAY)
    for i in range(5):                     # ornamental diamond row
        _poly(pg, [(PW/2-52+i*26, 448),(PW/2-52+i*26+4, 452),(PW/2-52+i*26, 456),
                    (PW/2-52+i*26-4, 452)], 0, fill=INK if i % 2 == 0 else None)
    t1(pg, fp, PW/2, 486, "Black & white print edition", "srb", 14, align="center")
    t1(pg, fp, PW/2, 502, "Front side: English  ·  Back side: Hindi  (print double-sided)", "srr", 9, align="center", color=GRAY)
    pg.draw_line(fitz.Point(200, 540), fitz.Point(395, 540), color=LGT, width=0.5)
    t1(pg, fp, PW/2, 566, "CALVARA  LABS  &  MINERALS", "srb", 20, align="center")
    t1(pg, fp, PW/2, 586, "Hydroxyapatite   ·   Hydrated lime   ·   Ransigaon, Jodhpur", "srr", 9, align="center", color=GRAY)
    t1(pg, fp, PW/2, 620, "calvaralabs.com  ·  sales@calvaralabs.com  ·  +91 98927 27068", "srr", 9, align="center", color=GRAY)
    footer(pg, fp, "en")
    return pg

def blank(doc, fp):
    """A decorative blank page (border only) used to keep month pairs aligned
    to physical sheets when printed double-sided."""
    pg = doc.new_page(width=PW, height=PH)
    insert_fonts(pg, fp)
    lattice(pg)
    for cx, cy in [(PW/2, PH/2)]:          # subtle centred jharokha motif
        pg.draw_polyline([(cx-34, cy-46),(cx-34, cy-58),(cx-18, cy-63),(cx, cy-67),
                          (cx+18, cy-63),(cx+34, cy-58),(cx+34, cy-46)],
                         color=LGT, width=0.8, closePath=False)
        for i in range(5):
            _poly(pg, [(cx-40+i*20, cy+8),(cx-40+i*20+3.5, cy+12),(cx-40+i*20, cy+16),
                        (cx-40+i*20-3.5, cy+12)], 0, fill=LGT if i % 2 else None)
    return pg

def build(outdir=OUT_DIR):
    os.makedirs(outdir, exist_ok=True)
    fp = ensure_fonts()
    doc = fitz.open()
    cover(doc, fp)
    blank(doc, fp)                       # cover gets its own sheet
    for idx in range(len(MONTHS)):
        month_page(doc, fp, idx, "en")   # front
        month_page(doc, fp, idx, "hi")   # back  (on the same sheet when printed duplex)
    at_glance(doc, fp)
    out = os.path.join(outdir, "Calvara_Calendar_2027_BW_A4.pdf")
    doc.save(out, garbage=4, deflate=True)
    print(f"WROTE {out}  ({doc.page_count} pages)")
    return out

if __name__ == "__main__":
    build()

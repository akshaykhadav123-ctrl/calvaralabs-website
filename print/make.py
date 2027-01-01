import asyncio, base64, io, qrcode, qrcode.image.svg
from pathlib import Path
from urllib.parse import quote
from playwright.async_api import async_playwright
SRC=Path("/home/claude/calvaralabs-website/source/src"); OUT=Path("out"); OUT.mkdir(exist_ok=True)
F=SRC/"assets"/"fonts"
def b64(p): return base64.b64encode(Path(p).read_bytes()).decode()
FONTS=f"""@font-face{{font-family:CalJ;font-weight:100 900;src:url(data:font/woff2;base64,{b64(F/'jost.woff2')})}}
@font-face{{font-family:Plex;font-weight:400;src:url(data:font/woff2;base64,{b64(F/'plex-sans-400.woff2')})}}
@font-face{{font-family:Plex;font-weight:500;src:url(data:font/woff2;base64,{b64(F/'plex-sans-500.woff2')})}}
@font-face{{font-family:Plex;font-weight:600;src:url(data:font/woff2;base64,{b64(F/'plex-sans-600.woff2')})}}
*{{box-sizing:border-box;margin:0;padding:0}}body{{font-family:Plex,sans-serif;color:#13202E;-webkit-print-color-adjust:exact;print-color-adjust:exact}}"""
LOGO=(SRC/"brand"/"logo-horizontal.svg").read_text(); LOGOW=(SRC/"brand"/"logo-horizontal-white.svg").read_text(); MARK=(SRC/"brand"/"mark.svg").read_text()
def qr_svg(data, fg):
    q=qrcode.QRCode(border=0,error_correction=qrcode.constants.ERROR_CORRECT_M); q.add_data(data); q.make()
    m=q.get_matrix(); n=len(m)
    rects="".join(f'<rect x="{x}" y="{y}" width="1.02" height="1.02"/>' for y,r in enumerate(m) for x,v in enumerate(r) if v)
    return f'<svg viewBox="0 0 {n} {n}" xmlns="http://www.w3.org/2000/svg" shape-rendering="crispEdges" fill="{fg}">{rects}</svg>'
WA="https://wa.me/919892727068?text="+quote("Hello Akshay, I have your card. I would like to ask about hydrated lime.")
OFFICE="54 Patrakar Colony, Section 7 Extension, New Power House Road, Jodhpur, Rajasthan 342003"
WORKS="Ransigaon, Tehsil Bilara, District Jodhpur, Rajasthan"

# ---------- business card: 3.5 x 2 in trim + 3 mm bleed ----------
W,H,BL=88.9,50.8,3
card=f"""<html><head><style>{FONTS}
@page{{size:{W+2*BL}mm {H+2*BL}mm;margin:0}}
.pg{{width:{W+2*BL}mm;height:{H+2*BL}mm;position:relative;overflow:hidden;page-break-after:always}}
.safe{{position:absolute;left:{BL+4.5}mm;top:{BL+4.5}mm;right:{BL+4.5}mm;bottom:{BL+4.5}mm}}
.front{{background:#fff}}
.front .logo svg{{height:8.2mm;width:auto;display:block}}
.front .nm{{position:absolute;left:0;top:13.5mm;font-family:CalJ;font-weight:600;font-size:13.5pt;letter-spacing:.1px}}
.front .cr{{position:absolute;left:0;top:20.2mm;font-size:6.6pt;color:#4A5562}}
.front .ct{{position:absolute;left:0;bottom:0;font-size:7pt;line-height:1.5}}
.front .ct b{{font-weight:600}}
.front .ct span{{color:#B5271F;display:inline-block;width:5.5mm;font-weight:600;font-size:6pt}}
.front .strip{{position:absolute;right:0;top:0;bottom:0;width:{BL+2.2}mm;background:#D9342D}}
.back{{background:#13202E;color:#fff}}
.back .logo svg{{height:7.4mm;width:auto;display:block}}
.back .tg{{position:absolute;left:0;top:12mm;font-family:CalJ;font-size:10pt;line-height:1.25;width:60mm}}
.back .ad{{position:absolute;left:0;bottom:0;font-size:5.6pt;line-height:1.45;color:#C9D0D8;width:52mm}}
.back .ad b{{color:#fff;font-weight:500}}
.back .qr{{position:absolute;right:0;bottom:0;width:19mm;text-align:center;font-size:5.2pt;color:#C9D0D8}}
.back .qr div{{background:#fff;padding:1.4mm;border-radius:1.2mm;margin-bottom:1mm}}
.back .qr svg{{display:block;width:100%;height:auto}}
</style></head><body>
<div class="pg front"><div class="strip"></div><div class="safe">
<div class="logo">{LOGO}</div>
<div class="nm">Akshay Khadav</div>
<div class="cr">B.Tech Chemical Engineering, IIT Bombay</div>
<div class="ct"><span>Tel</span><b>+91 98927 27068</b> &nbsp;(WhatsApp)<br><span>Mail</span>akshaykhadav123@gmail.com<br><span>Web</span>calvaralabs.com</div>
</div></div>
<div class="pg back"><div class="safe">
<div class="logo">{LOGOW}</div>
<div class="tg">Hydrated lime, grades 80 to 92 %.<br>Hydroxyapatite.</div>
<div class="ad"><b>Office</b> {OFFICE}<br><b>Works</b> {WORKS}<br>GSTIN 08ETMPK7731R1ZN</div>
<div class="qr"><div>{qr_svg(WA,'#13202E')}</div>Scan to WhatsApp</div>
</div></div>
</body></html>"""

# ---------- letterhead A4 ----------
def lh(body=""):
    return f"""<html><head><style>{FONTS}
@page{{size:A4;margin:0}}
.pg{{width:210mm;height:297mm;position:relative}}
.hd{{position:absolute;left:20mm;right:20mm;top:14mm;display:flex;justify-content:space-between;align-items:flex-end;padding-bottom:5mm;border-bottom:.35mm solid #13202E}}
.hd .logo svg{{height:13mm;width:auto;display:block}}
.hd .c{{text-align:right;font-size:8.3pt;line-height:1.5;color:#4A5562}}
.hd .c b{{color:#13202E;font-weight:600}}
.dia{{position:absolute;left:20mm;top:calc(14mm + 18.3mm);width:2.6mm;height:2.6mm;background:#D9342D;transform:rotate(45deg)}}
.ft{{position:absolute;left:20mm;right:20mm;bottom:11mm;padding-top:3.2mm;border-top:.25mm solid #BCC2CA;display:grid;grid-template-columns:1.25fr 1fr 1fr;gap:6mm;font-size:6.9pt;line-height:1.45;color:#4A5562}}
.ft b{{display:block;color:#13202E;font-weight:600;font-size:6.6pt;letter-spacing:.2px}}
.bd{{position:absolute;left:20mm;right:20mm;top:44mm;font-size:10.5pt;line-height:1.55}}
</style></head><body><div class="pg">
<div class="hd"><div class="logo">{LOGO}</div><div class="c"><b>+91 98927 27068</b><br>akshaykhadav123@gmail.com<br>calvaralabs.com</div></div>
<div class="ft"><div><b>Office</b>{OFFICE}, India</div><div><b>Works</b>{WORKS}, India</div><div><b>Registrations</b>GSTIN 08ETMPK7731R1ZN<br>IEC ETMPK7731R · UDYAM-RJ-22-0227773</div></div>
<div class="bd">{body}</div>
</div></body></html>"""

async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page()
        await pg.set_content(card); await pg.evaluate('document.fonts.ready.then(()=>1)')
        await pg.pdf(path=str(OUT/"Calvara-Business-Card-print.pdf"),width=f"{W+2*BL}mm",height=f"{H+2*BL}mm",print_background=True)
        await pg.set_content(lh()); await pg.evaluate('document.fonts.ready.then(()=>1)')
        await pg.pdf(path=str(OUT/"Calvara-Letterhead-A4.pdf"),format="A4",print_background=True)
        # previews
        pv=await b.new_page(viewport={"width":794,"height":1123},device_scale_factor=2)
        await pv.set_content(lh("<p>Date: 3 December 2026</p><br><p>To,<br>The Purchase Manager</p><br><p>Subject: Quotation for hydrated lime, grade 90</p><br><p>Dear Sir,</p><p>Thank you for your enquiry. ...</p>")); await pv.evaluate('document.fonts.ready.then(()=>1)')
        await pv.screenshot(path="lh_prev.png")
        # header/footer images for docx
        await pv.set_content(lh()); await pv.evaluate('document.fonts.ready.then(()=>1)')
        await pv.screenshot(path="lh_head.png",clip={"x":0,"y":0,"width":794,"height":145})
        await pv.screenshot(path="lh_foot.png",clip={"x":0,"y":1123-95,"width":794,"height":95})
        pc=await b.new_page(viewport={"width":int((W+2*BL)*3.78),"height":int((H+2*BL)*3.78*2)},device_scale_factor=3)
        await pc.set_content(card.replace("page-break-after:always","")); await pc.evaluate('document.fonts.ready.then(()=>1)')
        await pc.screenshot(path="card_prev.png",full_page=True)
        # logo png for xlsx
        lp=await b.new_page(viewport={"width":856,"height":186}); await lp.set_content(f"<body style='margin:0'>{LOGO.replace('<svg ','<svg width=856 height=186 ')}</body>")
        await lp.screenshot(path="logo.png",omit_background=True)
        await b.close()
asyncio.run(main())

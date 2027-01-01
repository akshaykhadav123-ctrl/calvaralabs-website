"""404 page: guesses the page the visitor wanted, and a small load-the-truck game. Called from build.py."""
import json

CSS = '''<style>
.nf{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:36px;align-items:center;padding-top:36px;padding-bottom:44px}
.nf h1{font-size:clamp(34px,4.2vw,52px)}
.nf-text{display:flex;flex-direction:column;gap:16px}
.nf-text p{margin:0}
.nf-guess{border-left:4px solid var(--red);padding:4px 0 4px 14px;font-size:18px}
.nf-guess a{font-weight:600}
.nf-game{border:1px solid var(--line);border-radius:14px;overflow:hidden;background:#F3E6D3}
.nf-bar{display:flex;justify-content:space-between;gap:12px;padding:10px 16px;background:#fff;border-bottom:1px solid var(--line);font-size:16px}
.nf-bar b{font-variant-numeric:tabular-nums}
.nf-game canvas{display:block;width:100%;height:340px;touch-action:manipulation;cursor:pointer}
.nf-foot{display:flex;align-items:center;gap:14px;padding:12px 16px;background:#fff;border-top:1px solid var(--line)}
.nf-foot p{margin:0;font-size:15px;line-height:1.4;flex:1}
.nf-foot .btn{min-width:148px;justify-content:center;touch-action:manipulation}
@media (max-width:860px){.nf{grid-template-columns:minmax(0,1fr);gap:22px;padding-top:22px;padding-bottom:26px}.nf-game canvas{height:300px}}
</style>'''

JS = r'''
(function(){
var P=__PAGES__, A=__ALIAS__, hi=/^\/hi(\/|$)/.test(location.pathname), $=function(i){return document.getElementById(i)};
var T=hi?{h:"यह पेज ट्रक से गिर गया",l:"पता पुराना है या टाइप करने में गलती हो गई। कोई बात नहीं, सबसे होती है।",g:"क्या आप यह ढूँढ रहे थे: ",b1:"हाइड्रेटेड लाइम",b2:"संपर्क करें",s:"खेल शुरू करें",d:"बोरी गिराएँ",a:"फिर से खेलें",how:"बोरी ट्रक के ऊपर आए तब दबाएँ। तीन बोरियाँ गिरीं तो खेल खत्म।",n:"बोरियाँ",x:"गिरीं",r:"सबसे ज़्यादा",full:"ट्रक भर गया! अगला ट्रक आ रहा है।",miss:"अरे, गिर गई!",over:"खेल खत्म। लोड की गई बोरियाँ: "}
:{h:"",l:"",g:"Were you looking for ",b1:"",b2:"",s:"Start the game",d:"Drop the bag",a:"Play again",how:"Press when the bag is over the truck. Drop three on the ground and the game ends.",n:"Loaded",x:"Dropped",r:"Best",full:"Truck full! Here comes the next one.",miss:"Oops, that one missed.",over:"Game over. Bags loaded: "};
if(hi){document.documentElement.lang="hi";$("nf-h").textContent=T.h;$("nf-l").textContent=T.l;$("nf-b1").textContent=T.b1;$("nf-b1").href="/hi/hydrated-lime/";$("nf-b2").textContent=T.b2;$("nf-b2").href="/hi/contact/"}
$("nf-how").textContent=T.how;$("nf-go").textContent=T.s;$("nf-n").textContent=T.n;$("nf-x").textContent=T.x;$("nf-r").textContent=T.r;

/* guess the page */
function lev(a,b){var p=[],i,j,c,t;for(j=0;j<=b.length;j++)p[j]=j;for(i=1;i<=a.length;i++){c=p[0];p[0]=i;for(j=1;j<=b.length;j++){t=p[j];p[j]=Math.min(p[j]+1,p[j-1]+1,c+(a[i-1]===b[j-1]?0:1));c=t}}return p[b.length]}
var raw=location.pathname;try{raw=decodeURIComponent(raw)}catch(e){}
var seg=raw.toLowerCase().replace(/^\/hi(\/|$)/,"/").replace(/\.(html?|php)$/,"").split("/").map(function(s){return s.replace(/[\s_+]+/g,"-").replace(/[^a-z0-9-]/g,"")}).filter(Boolean).slice(-3).map(function(s){return s.slice(0,80)});
var best=null,bs=1;
seg.reverse().forEach(function(s,k){
  if(A[s]){if(k*.3<bs){bs=k*.3;best=A[s]}return}
  Object.keys(P).forEach(function(u){var n=u.split("/").pop(),d=lev(s,n)/Math.max(s.length,n.length);
    if(s.length>3&&(n.indexOf(s)>=0||(n.length>4&&s.indexOf(n)>=0)))d=Math.min(d,.22+Math.abs(n.length-s.length)/400);
    d+=k*.3;if(d<bs){bs=d;best=u}})});
if(best&&bs<=.4){var a=document.createElement("a"),p=$("nf-guess"),H=P[best][1];a.href=(hi&&H?"/hi/":"/")+best+"/";a.textContent=(hi&&H)||P[best][0];p.textContent=T.g;p.appendChild(a);p.appendChild(document.createTextNode("?"));p.hidden=false}

/* the game */
var cv=$("nf-c"),g=cv.getContext("2d");if(!g)return;
var W=0,H=0,BW=50,BH=26,still=matchMedia("(prefers-reduced-motion:reduce)").matches;
var st="idle",t=0,last=0,cols,loaded,spill,total,top_=0,fall=null,dust=[],waste=[],tx=0,dir=0,say="",sayT=0;
try{top_=+localStorage.getItem("calvara-truck")||0}catch(e){}
function size(){var r=cv.getBoundingClientRect(),d=Math.min(devicePixelRatio||1,2);W=r.width;H=r.height;cv.width=W*d;cv.height=H*d;g.setTransform(d,0,0,d,0,0)}
function reset(){cols=[0,0,0,0];loaded=0;spill=0;total=0;fall=null;dust=[];waste=[];tx=0;t=0}
function show(){$("nf-nv").textContent=total;$("nf-xv").textContent=spill+" / 3";$("nf-rv").textContent=top_}
function bed(){return (W-4*BW-74)/2}
function floor(){return H-34}
function bedY(){return floor()-34}
function craneX(){if(st==="idle")return W/2+(still?0:Math.sin(t*1.1)*W*.2);var sp=1.25+Math.min(total,40)*.035;return W/2+Math.sin(t*sp)*(W/2-BW/2-6)}
function tell(s){say=s;sayT=1.6;$("nf-live").textContent=s}
function rr(x,y,w,h,r){g.beginPath();g.moveTo(x+r,y);g.arcTo(x+w,y,x+w,y+h,r);g.arcTo(x+w,y+h,x,y+h,r);g.arcTo(x,y+h,x,y,r);g.arcTo(x,y,x+w,y,r);g.closePath()}
function bag(x,y,rot){g.save();g.translate(x,y);g.rotate(rot||0);rr(-BW/2+1.5,-BH/2+1,BW-3,BH-2,7);g.fillStyle="#fff";g.fill();g.lineWidth=2;g.strokeStyle="#2B1E18";g.stroke();g.fillStyle="#B5271F";g.beginPath();g.moveTo(0,-6);g.lineTo(7,0);g.lineTo(0,6);g.lineTo(-7,0);g.closePath();g.fill();g.restore()}
function wheel(x,y,a){g.save();g.translate(x,y);g.rotate(a);g.fillStyle="#2B1E18";g.beginPath();g.arc(0,0,14,0,7);g.fill();g.fillStyle="#F3E6D3";g.beginPath();g.arc(0,0,6,0,7);g.fill();g.fillStyle="#2B1E18";g.fillRect(-6,-1,12,2);g.restore()}
function truck(ox){var x=bed()+ox,y=bedY(),w=4*BW,i,j,a=ox/14;
  for(i=0;i<4;i++)for(j=0;j<cols[i];j++)bag(x+BW*(i+.5),y-BH*(j+.5));
  g.lineWidth=2;g.strokeStyle="#2B1E18";g.fillStyle="#5B4A42";g.fillRect(x-6,y,w+14,12);g.strokeRect(x-6,y,w+14,12);
  var c=x+w+8;g.fillStyle="#B5271F";g.beginPath();g.moveTo(c,y+20);g.lineTo(c,y-42);g.lineTo(c+34,y-42);g.lineTo(c+52,y-14);g.lineTo(c+64,y-10);g.lineTo(c+64,y+20);g.closePath();g.fill();g.stroke();
  g.fillStyle="#fff";g.beginPath();g.moveTo(c+12,y-34);g.lineTo(c+31,y-34);g.lineTo(c+43,y-14);g.lineTo(c+12,y-14);g.closePath();g.fill();g.stroke();
  g.fillStyle="#E0B25B";g.fillRect(c+58,y-3,6,8);wheel(x+26,floor()-14,a);wheel(x+60,floor()-14,a);wheel(c+38,floor()-14,a)}
function puff(x,y,n){for(var i=0;i<n;i++)dust.push({x:x,y:y,vx:(Math.random()-.5)*130,vy:-Math.random()*70,r:3+Math.random()*7,l:1})}
function draw(){g.clearRect(0,0,W,H);var f=floor(),i;
  g.fillStyle="#E9D6BA";[[.1,64,118],[.27,50,92],[.9,58,108]].forEach(function(k){var x=W*k[0],w=k[1],h=k[2];g.beginPath();g.moveTo(x-w/2,f);g.lineTo(x-w*.32,f-h);g.lineTo(x+w*.32,f-h);g.lineTo(x+w/2,f);g.fill()});
  g.fillStyle="#D9BE95";g.fillRect(0,f,W,H-f);g.fillStyle="#2B1E18";g.fillRect(0,f,W,2);
  g.fillStyle="#E0B25B";g.fillRect(0,18,W,12);g.fillStyle="#2B1E18";g.fillRect(0,16,W,2);g.fillRect(0,30,W,2);for(i=10;i<W;i+=24){g.fillRect(i,18,2,12)}
  for(i=0;i<waste.length;i++)bag(waste[i].x,f-BH/2+1,waste[i].a);
  truck(tx);
  var x=craneX();rr(x-20,10,40,24,5);g.fillStyle="#B5271F";g.fill();g.lineWidth=2;g.strokeStyle="#2B1E18";g.stroke();
  var ready=!fall&&st!=="drive"&&st!=="over";g.beginPath();g.moveTo(x,34);g.lineTo(x,ready?60:50);g.stroke();
  if(ready){g.beginPath();g.moveTo(x-16,74);g.lineTo(x,60);g.lineTo(x+16,74);g.stroke();bag(x,84)}
  if(fall)bag(fall.x,fall.y,fall.a);
  for(i=0;i<dust.length;i++){g.globalAlpha=dust[i].l*.8;g.fillStyle="#fff";g.beginPath();g.arc(dust[i].x,dust[i].y,dust[i].r,0,7);g.fill()}g.globalAlpha=1;
  if(sayT>0||st==="over"){g.font='600 19px Jost,sans-serif';var m=g.measureText(say).width+28;rr((W-m)/2,104,m,36,8);g.fillStyle="#2B1E18";g.fill();g.fillStyle="#fff";g.textAlign="center";g.textBaseline="middle";g.fillText(say,W/2,123)}}
function land(){var x=bed(),c=Math.floor((fall.x-x)/BW),y=bedY();
  if(fall.c===undefined){fall.c=(c>=0&&c<4&&cols[c]<3)?c:-1}
  if(fall.c>=0){var ty=y-BH*(cols[fall.c]+.5);fall.x+=(x+BW*(fall.c+.5)-fall.x)*.25;if(fall.y>=ty){cols[fall.c]++;loaded++;total++;puff(fall.x,ty+BH/2,5);fall=null;if(total>top_){top_=total;try{localStorage.setItem("calvara-truck",top_)}catch(e){}}show();if(loaded===12){st="drive";dir=1;tell(T.full)}}}
  else{var hit=c>=0&&c<4?y-BH*3.5:(c>=4&&fall.x<x+4*BW+60?y-50:1e9);
    if(!fall.b&&fall.y>=hit){fall.b=1;fall.vy=-150;fall.vx=(fall.x<x+2*BW?-1:1)*190}
    if(fall.y>=floor()-BH/2){puff(fall.x,floor(),16);waste.push({x:Math.max(20,Math.min(W-20,fall.x)),a:(Math.random()-.5)*.5});fall=null;spill++;show();if(spill>=3){st="over";say=T.over+total;$("nf-live").textContent=say;$("nf-go").textContent=T.a;lock=Date.now()}else tell(T.miss)}}}
var lock=0;
function step(dt){t+=dt;if(sayT>0)sayT-=dt;
  if(fall){fall.vy+=1500*dt;fall.y+=fall.vy*dt;fall.x+=(fall.vx||0)*dt;if(fall.b)fall.a+=dt*5;land()}
  dust=dust.filter(function(d){d.l-=dt*1.5;d.x+=d.vx*dt;d.y+=d.vy*dt;d.r+=dt*12;return d.l>0});
  if(st==="drive"){tx+=dir*dt*Math.max(260,W*.75);if(dir===1&&tx>W){cols=[0,0,0,0];loaded=0;waste=[];tx=-W;}if(tx<0&&tx+dt*W>=0){tx=0;st="play";}}}
function act(){if(st==="idle"){reset();st="play";t=0;$("nf-go").textContent=T.d;show();run();return}
  if(st==="over"){if(Date.now()-lock<500)return;reset();st="play";$("nf-go").textContent=T.d;show();return}
  if(st==="play"&&!fall)fall={x:craneX(),y:84,vy:0,a:0}}
var on=false,seen=true;
function frame(n){if(!on)return;var dt=Math.min((n-last)/1000||0,.033);last=n;step(dt);draw();if(!seen||(still&&st==="idle")){on=false;return}requestAnimationFrame(frame)}
function run(){if(!on){on=true;last=performance.now();requestAnimationFrame(frame)}}
$("nf-go").addEventListener("click",act);cv.addEventListener("pointerdown",function(e){e.preventDefault();act()});
addEventListener("resize",function(){size();draw()});
if("IntersectionObserver" in window)new IntersectionObserver(function(e){seen=e[e.length-1].isIntersecting;if(seen)run()}).observe(cv);
reset();size();show();draw();run();
window.nfState=function(){return{st:st,total:total,spill:spill,x:craneX(),bed:bed(),cols:cols,BW:BW,fall:!!fall}};
})();
'''


def build(B):
    import guides as G
    root = "/" if B.MODE == "live" else ""
    pages = {"hydrated-lime": ["Hydrated lime", "हाइड्रेटेड लाइम"], "hydroxyapatite": ["Hydroxyapatite", "हाइड्रॉक्सीएपेटाइट"],
             "export": ["Prices and export", "भाव और एक्सपोर्ट"], "industries": ["Industries", "उद्योग"], "about": ["About us", "हमारे बारे में"],
             "contact": ["Contact", "संपर्क"], "calendar": ["2027 calendar", "2027 कैलेंडर"], "documents": ["Documents", ""],
             "guides": ["Articles", ""], "about/akshay-khadav": ["Akshay Khadav", ""]}
    import html
    for s in B.IND_ORDER:
        pages["industries/" + s] = [html.unescape(B.IND_CONTENT[s]["title"]), ""]
    for g in G.GUIDES:
        pages["guides/" + g["slug"]] = [html.unescape(g["h1"]).split("?")[0], ""]
    alias = {"lime": "hydrated-lime", "chuna": "hydrated-lime", "calcium-hydroxide": "hydrated-lime", "products": "hydrated-lime", "product": "hydrated-lime",
             "hap": "hydroxyapatite", "nano-hydroxyapatite": "hydroxyapatite", "price": "export", "prices": "export", "pricing": "export", "rate": "export",
             "articles": "guides", "article": "guides", "blog": "guides", "blogs": "guides", "news": "guides", "brochure": "documents", "brochures": "documents",
             "certificates": "documents", "coa": "documents", "about-us": "about", "contact-us": "contact", "panchang": "calendar", "quote": "contact"}
    js = JS.replace("__PAGES__", json.dumps(pages, ensure_ascii=False).replace("</", "<\\/")).replace("__ALIAS__", json.dumps(alias))
    body = f'''{CSS}<div class="wrap nf">
<div class="nf-text">
<h1 id="nf-h">This page fell off the truck</h1>
<p class="lede" id="nf-l">The address is old or has a typing mistake. No problem, it happens to everyone.</p>
<p class="nf-guess" id="nf-guess" hidden></p>
<div class="btn-row"><a class="btn btn-solid" id="nf-b1" href="{B.href(root, 'hydrated-lime')}">Hydrated lime grades</a><a class="btn btn-line" id="nf-b2" href="{B.href(root, 'contact')}">Contact us</a></div>
</div>
<div class="nf-game">
<div class="nf-bar"><span><span id="nf-n">Loaded</span> <b id="nf-nv">0</b></span><span><span id="nf-x">Dropped</span> <b id="nf-xv">0 / 3</b></span><span><span id="nf-r">Best</span> <b id="nf-rv">0</b></span></div>
<canvas id="nf-c" role="img" aria-label="Game: a crane swings bags of lime over a truck"></canvas>
<div class="nf-foot"><p id="nf-how"></p><button type="button" class="btn btn-solid" id="nf-go">Start the game</button></div>
<p class="sr-only" id="nf-live" aria-live="polite" style="position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)"></p>
</div>
</div><script>{js}</script>'''
    B.page("404.html", root, "", "Page not found | Calvara Labs & Minerals", "Page not found.", body, noindex=True)

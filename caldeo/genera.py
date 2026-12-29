#!/usr/bin/env python3
"""Genera le pagine pubbliche del rito caldeo dai dati PRAYERS di ../index.html:
caldeo/index.html (scelta), caldeo/domenica/ e caldeo/feriale/.
Uso: python3 caldeo/genera.py   (rigenera tutto)"""
import json, re, html, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
PR = json.loads(re.search(r"const PRAYERS = (\[.*?\]);\n", src).group(1))
RITI = json.loads(re.search(r"const RITI=(\[.*?\]);", src).group(1))
import sys, subprocess
RID = sys.argv[1] if len(sys.argv) > 1 else "all"
if RID == "all":
    for r in ("caldeo", "caldeo-fer", "scelta"):
        subprocess.run([sys.executable, os.path.abspath(__file__), r], check=True)
    sys.exit()
e = lambda x: html.escape(x or "")
def bil(it, en):
    return f'<span class="it">{e(it)}</span><span class="en">{e(en)}</span>'
if RID == "scelta":
    cards = ""
    for r, sub in (("caldeo", "domenica/"), ("caldeo-fer", "feriale/")):
        q = next(x for x in RITI if x[0] == r)
        cards += (f'<a class="card" data-b="{sub}" href="{sub}"><span class="ca" dir="rtl" lang="ar">{e(q[2])}</span>'
                  f'<span class="ci tx">{bil(q[1], q[3])}</span><span class="cs tx">{bil(q[5], q[6])}</span></a>')
    q = RITI[0]
    page = f"""<!DOCTYPE html>
<html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>الطَّقْسُ الكَلْدَانِيُّ · Rito caldeo</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Lora:ital,wght@0,400;0,600;1,400&family=Noto+Naskh+Arabic:wght@400;600;700&display=swap" rel="stylesheet">
<style>
body{{margin:0;background:#f8ecd4;color:#1f2a44;font-family:Lora,serif}}
header{{background:linear-gradient(135deg,#0a2a63,#0d47a1);color:#fff;text-align:center;padding:26px 16px 20px;border-bottom:3px solid #c9962c}}
header .ha{{font-family:"Noto Naskh Arabic",serif;font-size:32px;font-weight:700;display:block}}
header .hs{{font-family:"Noto Naskh Arabic",serif;font-size:19px;display:block;color:#f3dfae}}
header .hi{{font-style:italic;font-size:17px;display:block;margin-top:4px}}
.bar{{background:#fdf6e8;border-bottom:1px solid #e3c98f;display:flex;gap:8px;justify-content:center;padding:8px}}
.bar button{{font:inherit;font-size:14px;border:1px solid #c9962c;background:#fff;color:#0a2a63;border-radius:999px;padding:5px 14px;cursor:pointer}}
.bar button.on{{background:#0a2a63;color:#fff;border-color:#0a2a63}}
main{{max-width:620px;margin:0 auto;padding:22px 16px 40px}}
.card{{display:block;text-align:center;text-decoration:none;color:#0a2a63;background:#fdf6e8;border:2px solid #d9a840;border-radius:18px;padding:18px 14px;margin:0 0 16px;box-shadow:0 4px 12px rgba(120,70,0,.15)}}
.card .ca{{display:block;font-family:"Noto Naskh Arabic",serif;font-size:27px;font-weight:700}}
.card .ci{{display:block;font-style:italic;font-size:18px}}.card .cs{{display:block;font-size:14px;color:#7a5a2a;margin-top:2px}}
body.en .it,body:not(.en) .en{{display:none}}body.ar .tx{{display:none}}
footer{{text-align:center;font-size:13px;color:#7a5a2a;padding:20px}}
</style></head><body>
<header><span class="ha">الطَّقْسُ الكَلْدَانِيُّ</span><span class="hs">{e(q[4])}</span>
<span class="hi tx">{bil("Rito caldeo · " + q[5], "Chaldean rite · " + q[6])}</span></header>
<div class="bar"><button id="bit" class="on">Italiano</button><button id="ben">English</button><button id="bar" lang="ar">العَرَبِيَّةُ فَقَط</button></div>
<main>{cards}</main><footer>ترانيم · Canti</footer>
<script>
const B=document.body,q=s=>document.getElementById(s);
if(location.hash.startsWith("#caldeo-"))location.replace("domenica/"+location.search+location.hash);
function setL(m){{B.classList.toggle("en",m==="en");B.classList.toggle("ar",m==="ar");for(const k of ["it","en","ar"])q("b"+k).classList.toggle("on",k===m);document.documentElement.lang=m;document.querySelectorAll("[data-b]").forEach(a=>a.href=a.dataset.b+"?lang="+m)}}
q("bit").onclick=()=>setL("it");q("ben").onclick=()=>setL("en");q("bar").onclick=()=>setL("ar");
const nl=navigator.language||"";const pm=new URLSearchParams(location.search).get("lang");setL(pm||(nl.startsWith("ar")?"ar":nl.startsWith("en")?"en":"it"));
</script></body></html>
"""
    open(os.path.join(ROOT, "caldeo", "index.html"), "w", encoding="utf-8").write(page)
    print("ok scelta")
    sys.exit()
OUT = {"caldeo": "caldeo/domenica/index.html", "caldeo-fer": "caldeo/feriale/index.html"}[RID]
ALT = {"caldeo": ("../feriale/", "قُدَّاسُ أَيَّامِ الأُسْبُوعِ", "Messa feriale (lunedì–sabato)", "Weekday Mass (Monday–Saturday)"),
       "caldeo-fer": ("../domenica/", "قُدَّاسُ الأَحَدِ وَالأَعْيَادِ", "Messa della domenica e delle feste", "Sunday and feast-day Mass")}[RID]
rito = next(r for r in RITI if r[0] == RID)
secs = [p for p in PR if p.get("rito") == RID]
WHO = {"K": ("الكَاهِنُ", "Sacerdote", "Priest"), "S": ("الشَّعْبُ", "Popolo", "People"),
       "D": ("الشَّمَّاسُ", "Diacono", "Deacon"), "L": ("القَارِئُ", "Lettore", "Reader")}
e = lambda x: html.escape(x or "")

def tr_html(t):
    out = []
    for w in (t or "").replace("ʾ", "’").split(" "):
        x = e(w).replace("ع", '<span class="ain">ع</span>')
        out.append(f'<span class="nw">{x}</span>' if "-" in w else x)
    return " ".join(out)

def bil(it, en):
    return f'<span class="it">{e(it)}</span><span class="en">{e(en)}</span>'

def lines(L, cur=None):
    out = []
    for l in L:
        r = l.get("r", "")
        if r == "rub":
            out.append(f'<p class="rub"><span class="rar" dir="rtl" lang="ar">{e(l.get("rar"))}</span>'
                       f'<span class="rtr">{bil(l["it"], l["en"])}</span></p>')
        elif r == "inc":
            inner, _ = lines(l["lines"], cur)
            out.append(f'<details class="box"><summary><span class="sa" dir="rtl" lang="ar">{e(l.get("ar"))}</span>'
                       f'<span class="si">{bil(l["it"], l["en"])}</span></summary>{inner}</details>')
        else:
            w = l.get("w")
            lab = ""
            if w:
                cur = w
                a, i, en = WHO[w]
                lab = f'<div class="who w{w}"><span class="wi">{bil(i, en)}</span><span class="wa" dir="rtl" lang="ar">{a}</span></div>'
            out.append(f'<div class="v w{cur or "x"}">{lab}<div class="a" dir="rtl" lang="ar">{e(l.get("ar"))}</div>'
                       f'<div class="t">{tr_html(l.get("tr"))}</div><div class="i">{bil(l["it"], l["en"])}</div></div>')
    return "".join(out), cur

toc, body, parte = [], [], None
for p in secs:
    if p["parte"] != parte:
        parte = p["parte"]
        toc.append(f'<li class="tp"><span dir="rtl" lang="ar">{e(parte[0])}</span><span class="tx"> · {bil(parte[1], parte[2])}</span></li>')
        body.append(f'<h2 class="parte"><span class="pa" dir="rtl" lang="ar">{e(parte[0])}</span><span class="pi">{bil(parte[1], parte[2])}</span></h2>')
    toc.append(f'<li><a href="#{p["id"]}"><span dir="rtl" lang="ar">{e(p["ar"])}</span><span class="tx"> · {bil(p["it"], p["en"])}</span></a></li>')
    inner, _ = lines(p["lines"])
    body.append(f'<section id="{p["id"]}" data-ar="{e(p["ar"])}" data-it="{e(p["it"])}" data-en="{e(p["en"])}"><h3><span class="ha" dir="rtl" lang="ar">{e(p["ar"])}</span>'
                f'<span class="hi">{bil(p["it"], p["en"])}</span></h3>{inner}'
                f'<a class="top" href="#indice">▲ <span dir="rtl" lang="ar">الفِهْرِس</span><span class="tx"> · {bil("Indice", "Contents")}</span></a></section>')
n0 = secs[0]
page = f"""<!DOCTYPE html>
<html lang="it"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>الطَّقْسُ الكَلْدَانِيُّ · {e(rito[2])} · Rito caldeo</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Lora:ital,wght@0,400;0,600;1,400&family=Noto+Naskh+Arabic:wght@400;600;700&display=swap" rel="stylesheet">
<style>
:root{{--bg:#f8ecd4;--card:#fdf6e8;--ink:#1f2a44;--muted:#7a5a2a;--line:#e3c98f;--navy:#0a2a63;--gold:#c9962c;--red:#e0201b}}
*{{box-sizing:border-box}}html{{scroll-behavior:smooth}}
body{{margin:0;background:var(--bg);color:var(--ink);font-family:Lora,serif;line-height:1.5}}
header{{background:linear-gradient(135deg,#0a2a63,#0d47a1);color:#fff;text-align:center;padding:22px 16px 18px;border-bottom:3px solid var(--gold)}}
header .ha{{font-family:"Noto Naskh Arabic",serif;font-size:30px;font-weight:700;display:block}}
header .hs{{font-family:"Noto Naskh Arabic",serif;font-size:19px;display:block;color:#f3dfae}}
header .alt{{display:inline-block;margin-top:10px;color:#fff;border:1px solid #d9a840;border-radius:999px;padding:4px 14px;font-size:14px;text-decoration:none}}header .alt [lang=ar]{{font-family:"Noto Naskh Arabic",serif}}
header .hi{{font-style:italic;font-size:17px;display:block;margin-top:4px}}
.bar{{background:var(--card);border-bottom:1px solid var(--line);display:flex;flex-wrap:wrap;gap:8px;justify-content:center;padding:8px}}
.sbar{{position:sticky;top:0;z-index:6;display:flex;align-items:center;gap:6px;background:#0a2a63;color:#fff;padding:6px 8px;border-bottom:2px solid var(--gold);box-shadow:0 2px 8px rgba(0,0,0,.2)}}
.sbar button{{flex:0 0 auto;width:42px;height:38px;border-radius:10px;border:1px solid #d9a840;background:#13408f;color:#fff;font-size:22px;line-height:1;cursor:pointer}}
.sbar button:disabled{{opacity:.3;cursor:default}}
.sbar .st{{flex:1;min-width:0;text-align:center;cursor:pointer;line-height:1.2}}
.sbar .sa{{display:block;font-family:"Noto Naskh Arabic",serif;font-size:17px;font-weight:700;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
.sbar .si{{display:block;font-style:italic;font-size:13px;color:#f3dfae;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
body.ar .sbar .si{{display:none}}
.sbar .hm{{display:inline-block;margin-top:3px;padding:1px 10px;border-radius:999px;border:1px solid rgba(255,255,255,.35);background:rgba(255,255,255,.1);color:#fff;font-size:12px;font-weight:600;text-decoration:none}}
section{{scroll-margin-top:62px}}#indice{{scroll-margin-top:62px}}
.bar button{{font:inherit;font-size:14px;border:1px solid var(--gold);background:#fff;color:var(--navy);border-radius:999px;padding:5px 14px;cursor:pointer}}
.bar button.on{{background:var(--navy);color:#fff;border-color:var(--navy)}}
main{{max-width:760px;margin:0 auto;padding:10px 16px 40px}}
.note{{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:10px 14px;font-style:italic;color:var(--muted);font-size:15px;margin:14px 0}}
.note .na{{font-family:"Noto Naskh Arabic",serif;font-style:normal;display:block;text-align:right}}
#indice ol{{list-style:none;padding:0;margin:0}}#indice li{{padding:4px 0;border-bottom:1px dotted var(--line)}}
#indice li.tp{{margin-top:12px;font-weight:600;color:var(--muted);border:none}}
#indice a{{color:var(--navy);text-decoration:none}}#indice [lang=ar]{{font-family:"Noto Naskh Arabic",serif;font-size:1.1em}}
h2.parte{{margin:34px 0 4px;text-align:center;color:var(--muted);border-top:2px solid var(--gold);padding-top:14px}}
h2 .pa,h3 .ha{{display:block;font-family:"Noto Naskh Arabic",serif}}h2 .pa{{font-size:24px}}h2 .pi{{font-size:17px;font-style:italic;font-weight:400}}
section{{margin-top:26px}}h3{{margin:0 0 6px;text-align:center;color:var(--navy)}}h3 .ha{{font-size:26px}}h3 .hi{{font-size:16px;font-style:italic;font-weight:400}}
.v{{padding:8px 0 10px;border-bottom:1px solid var(--line)}}
.who{{display:flex;justify-content:space-between;align-items:baseline;margin-top:6px;color:var(--navy);font-weight:700;font-size:13px}}
.who .wi{{font-family:system-ui,"Segoe UI",Roboto,sans-serif;text-transform:uppercase;letter-spacing:.08em}}
.who .wa{{font-family:system-ui,"Noto Sans Arabic",sans-serif;font-size:15px}}
.a{{font-family:"Noto Naskh Arabic",serif;font-size:23px;line-height:1.8;text-align:right}}
.t{{font-size:18px;color:var(--navy);margin-top:2px}}.ain{{font-size:.9em}}.nw{{white-space:nowrap}}
.i{{font-style:italic;color:var(--muted);font-size:15px;padding-left:2.2em;margin-top:2px}}
.wK .a,.wK .t,.who.wK{{color:var(--red)}}
.wD .a,.wD .t{{color:#6d5a3a;font-size:.92em}}.who.wD{{color:#6d5a3a}}
.rub{{margin:12px 0 4px;color:var(--muted);font-style:italic;font-size:15px}}
.rub .rar{{display:block;font-family:"Noto Naskh Arabic",serif;font-style:normal;font-size:17px;text-align:right}}
.box{{margin:12px 0;border:1px solid var(--line);border-inline-start:3px solid var(--navy);border-radius:10px;background:var(--card);padding:0 12px}}
.box summary{{cursor:pointer;padding:10px 0;display:flex;justify-content:space-between;align-items:baseline;gap:10px;color:var(--muted);font-weight:600}}
.box summary .sa{{font-family:"Noto Naskh Arabic",serif;font-size:18px;order:2}}.box summary .si{{font-style:italic}}
.box[open] summary{{border-bottom:1px solid var(--line)}}.box .v:last-child{{border-bottom:none}}
.top{{display:block;text-align:center;margin:14px 0 0;font-size:14px;color:var(--navy);text-decoration:none}}
body.en .it,body:not(.en) .en{{display:none}}
body.notr .t{{display:none}}body.ar .t,body.ar .i,body.ar .rtr,body.ar .hi,body.ar .pi,body.ar .si,body.ar .wi,body.ar .tx,body.ar #btr,body.ar header .hi{{display:none}}body.ar .who{{justify-content:flex-end}}body.ar .box summary{{justify-content:flex-end}}body.notrad .i{{display:none}}
footer{{text-align:center;font-size:13px;color:var(--muted);padding:20px}}
</style></head>
<body>
<header><span class="ha">الطَّقْسُ الكَلْدَانِيُّ</span><span class="hs">{e(rito[2])}</span>
<span class="hi tx">{bil("Rito caldeo · " + rito[1], "Chaldean rite · " + rito[3])}</span><span class="hi tx">{bil(rito[5], rito[6])}</span>
<a class="alt" data-b="../" href="../">‹ <span dir="rtl" lang="ar">الطَّقْسُ الكَلْدَانِيُّ</span><span class="tx"> · {bil("Rito caldeo", "Chaldean rite")}</span></a> <a class="alt" data-b="{ALT[0]}" href="{ALT[0]}"><span dir="rtl" lang="ar">{ALT[1]}</span><span class="tx"> · {bil(ALT[2], ALT[3])}</span> ›</a></header>
<div class="bar"><button id="bit" class="on">Italiano</button><button id="ben">English</button><button id="bar" lang="ar">العَرَبِيَّةُ فَقَط</button>
<button id="btr" class="on">{bil("Traslitterazione", "Transliteration")}</button></div>
<div class="sbar" id="sbar"><button id="sprev" aria-label="prev">‹</button><div class="st" id="stit"><span class="sa" id="sa"></span><span class="si" id="si"></span><a class="hm" href="#indice" id="shm"></a></div><button id="snext" aria-label="next">›</button></div>
<main>
<div class="note"><span class="na" dir="rtl" lang="ar">{e(n0.get("note_ar"))}</span><span class="tx">{bil(n0.get("note"), n0.get("note_en"))}
{bil(" Testo arabo, traslitterazione e traduzione italiana e inglese. I riquadri (testi in aramaico, Credo, Padre nostro) si aprono toccandoli.", " Arabic text, transliteration and Italian and English translation. The boxes (Aramaic texts, Creed, Our Father) open when tapped.")}</span></div>
<nav id="indice"><h3><span class="ha" dir="rtl" lang="ar">الفِهْرِس</span><span class="hi">{bil("Indice", "Contents")}</span></h3><ol>{"".join(toc)}</ol></nav>
{"".join(body)}
</main>
<footer>ترانيم · Canti</footer>
<script>
const B=document.body,q=s=>document.getElementById(s);
function setL(m){{B.classList.toggle("en",m==="en");B.classList.toggle("ar",m==="ar");for(const k of ["it","en","ar"])q("b"+k).classList.toggle("on",k===m);document.documentElement.lang=m;document.querySelectorAll("[data-b]").forEach(a=>a.href=a.dataset.b+"?lang="+m);B.dir=m==="ar"?"rtl":"ltr"}}
q("bit").onclick=()=>setL("it");q("ben").onclick=()=>setL("en");q("bar").onclick=()=>setL("ar");
q("btr").onclick=()=>{{const h=B.classList.toggle("notr");q("btr").classList.toggle("on",!h)}};
const SECS=[...document.querySelectorAll("main section")];let cur=-1;
function lang(){{return B.classList.contains("ar")?"ar":B.classList.contains("en")?"en":"it"}}
function paint(){{const l=lang(),s=SECS[cur];
 q("shm").textContent="☰ "+(l==="ar"?"الفِهْرِس":l==="en"?"Index":"Indice");q("sa").textContent=s?s.dataset.ar:"الفِهْرِس";q("si").textContent=s?(l==="en"?s.dataset.en:s.dataset.it):(l==="en"?"Contents":"Indice");
 q("sprev").disabled=cur<0;q("snext").disabled=cur>=SECS.length-1;
 const rtl=l==="ar";q("sprev").textContent=rtl?"›":"‹";q("snext").textContent=rtl?"‹":"›";
 q("sprev").title=rtl?"السَّابِق":l==="en"?"Previous":"Precedente";q("snext").title=rtl?"التَّالِي":l==="en"?"Next":"Successiva"}}
function where(){{const y=q("sbar").getBoundingClientRect().bottom+30;let i=-1;SECS.forEach((s,k)=>{{if(s.getBoundingClientRect().top<=y)i=k}});if(i!==cur){{cur=i;paint()}}}}
function go(i){{const t=i<0?q("indice"):SECS[i];if(t)t.scrollIntoView({{behavior:"smooth",block:"start"}})}}
q("sprev").onclick=()=>go(cur-1);q("snext").onclick=()=>go(cur+1);q("stit").onclick=e=>{{e.preventDefault();go(-1)}};
addEventListener("scroll",where,{{passive:true}});
for(const b of ["bit","ben","bar"])q(b).addEventListener("click",paint);
where();paint();
const nl=navigator.language||"";const pm=new URLSearchParams(location.search).get("lang");setL(pm||(nl.startsWith("ar")?"ar":nl.startsWith("en")?"en":"it"));
</script>
</body></html>
"""
os.makedirs(os.path.dirname(os.path.join(ROOT, OUT)), exist_ok=True)
open(os.path.join(ROOT, OUT), "w", encoding="utf-8").write(page)
print("ok", len(secs), "sezioni", len(page) // 1024, "KB")

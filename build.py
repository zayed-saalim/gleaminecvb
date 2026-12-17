import os,json,re,pathlib
URL="https://gleamine.com"
EMAIL=""          # verified contact address
FORM_ENDPOINT=""  # e.g. your form service URL
FOUNDER={"name":"","title":"","sameAs":[]}  # verified facts only
OUT=pathlib.Path("site")
def put(p,s):
    f=OUT/p; f.parent.mkdir(parents=True,exist_ok=True); f.write_text(s)
def mark(c="currentColor",cls="mark"):
    return f'<svg class="{cls}" viewBox="0 0 64 64" aria-hidden="true"><path d="M46.1 15.1A22 22 0 1 0 54 32H32" fill="none" stroke="{c}" stroke-width="8"/></svg>'
NAV=[("/","Home"),("/about/","About"),("/collections/","Collections"),("/brand-philosophy/","Brand Philosophy"),("/founder/","Founder"),("/contact/","Contact")]
def sec(h,*ps): return f'<section class="row"><h2>{h}</h2><div>{"".join(f"<p>{p}</p>" for p in ps)}</div></section>'
def a(u,t): return f'<a href="{u}">{t}</a>'
def ph(t): return f'<span class="ph">[{t}]</span>'
P={}
def page(path,name,title,desc,h1,lead,body,index=True,kind="WebPage"):
    P[path]=(name,title,desc,h1,lead,body,index,kind)

page("/","Home","GLEAMINE | Care for the things you keep","GLEAMINE is a developing brand built around the quiet practice of looking after things well.","Light, well kept.","GLEAMINE is being shaped around one idea: good things deserve to be looked after.",
 '<section class="plate"><p>A shine you maintain means more than a shine you buy.</p></section>'
 +sec("Where we stand","We are exploring well-made tools for the upkeep of shoes, clothing and home surfaces. No products are on sale yet.",a("/collections/","See the proposed collections"))
 +sec("The idea","A gleam is what light does on a surface someone has cared for. It comes from attention, repeated.",a("/brand-philosophy/","Read our philosophy"))
 +sec("How we speak","We say what is ready and what is still being worked out.",a("/faq/","Questions and answers")))
page("/about/","About","About GLEAMINE | Purpose, vision and values","The purpose, vision and values behind GLEAMINE.","About GLEAMINE","A young brand with a long view.",
 sec("Purpose","To help people keep what they own for longer, and enjoy doing it.")+sec("Vision","To be the name people trust for the care of everyday fine things.")+sec("Mission","To make care simple, with considered tools and plain guidance.")+sec("Values","Patience. Plain speaking. Proportion. Proof before claims.")+sec("Next",a("/founder/","Meet the leadership")+" or "+a("/contact/","get in touch")+"."))
page("/brand-philosophy/","Brand Philosophy","GLEAMINE Philosophy | Keep, care, continue","Four principles that guide how GLEAMINE designs, writes and decides.","Keep, care, continue","The principles we test every decision against.",
 sec("Keep before replace","The most considered object is often the one you already own.")+sec("Fewer, better","A tool earns its place by doing its job for years.")+sec("Show the method","Instructions are part of the product, written for a first attempt.")+sec("Claim only what we can show","No material, origin or sustainability claim appears without evidence.")+sec("In practice",a("/collections/","How this shapes the collections")))
page("/collections/","Collections","Collections in development | GLEAMINE","Three proposed GLEAMINE care collections for shoes, garments and home surfaces. In development.","Collections","Three directions under study. None is available to buy yet.",
 '<ul class="shelf"><li><i class="s1"></i><h2>Leather and shoes</h2><p>Brushes and buffing cloths.</p></li><li><i class="s2"></i><h2>Garments</h2><p>Clothes brushes and knit combs.</p></li><li><i class="s3"></i><h2>Home surfaces</h2><p>Woven cloths for glass, metal and wood.</p></li></ul>'+sec("Interested?",a("/contact/","Tell us what you look after")+"."))
f=FOUNDER
who=f["name"] or ph("Founder’s full name"); role=f["title"] or ph("Official title")
page("/founder/","Founder","Founder & Leadership | GLEAMINE","The leadership, vision and principles behind GLEAMINE.","Founder and leadership","The person responsible for where GLEAMINE goes.",
 f'<section class="founder"><div class="portrait">Portrait to come</div><div><h2>{who}</h2><p>{role}</p><p>{ph("Two-sentence introduction in the founder’s words")}</p></div></section>'
 +"".join(sec(h,ph(t)) for h,t in [("The story","How GLEAMINE began"),("Vision and motivation","What prompted it and what should change"),("Leadership","How you make decisions and work with people"),("Brand-building principles","Two or three rules you will not bend"),("The long view","Where GLEAMINE should be in ten years"),("In their words","An approved quotation"),("Profiles","Official links")]),index=bool(f["name"]))
Q=[("What is GLEAMINE?","A developing brand focused on the care of things you keep."),("Can I buy anything yet?","No. The collections are proposals under development."),("Is GLEAMINE connected to Gleamin, the skincare brand?","No. GLEAMINE is a separate project and does not offer skincare."),("How do I get in touch?","Through the contact page.")]
page("/faq/","FAQ","GLEAMINE FAQ | Common questions","Direct answers about what GLEAMINE is and what is available.","Questions","Short, direct answers.","".join(sec(q,x) for q,x in Q)+sec("Still unsure?",a("/contact/","Contact us")),kind="FAQPage")
dis="" if FORM_ENDPOINT else "disabled"
page("/contact/","Contact","Contact GLEAMINE","Send GLEAMINE an enquiry about the brand, partnerships or the collections.","Contact","For enquiries, partnerships and early interest.",
 f'<form method="post" action="{FORM_ENDPOINT}"><label>Name<input name="name" autocomplete="name" required></label><label>Email<input type="email" name="email" autocomplete="email" required></label><label>Message<textarea name="message" rows="5" required></textarea></label><input name="_gotcha" tabindex="-1" autocomplete="off" hidden><button {dis}>Send message</button>'+("" if FORM_ENDPOINT else "<p>The form is not connected yet.</p>")+'<p>How we handle details: '+a("/privacy-policy/","Privacy Policy")+'</p></form>'+sec("Email",a("mailto:"+EMAIL,EMAIL) if EMAIL else ph("Verified email address")))
page("/privacy-policy/","Privacy Policy","Privacy Policy | GLEAMINE","How GLEAMINE handles personal information.","Privacy Policy","Draft for legal review.",
 sec("Who we are",ph("Legal entity, address, privacy contact"))+sec("What we collect","Details you send through the contact form. "+ph("Hosting logs and any analytics"))+sec("Why","To answer your enquiry.")+sec("Sharing and retention",ph("Providers, countries and retention period"))+sec("Your rights","You may ask to see, correct or delete your information, subject to applicable law. "+a("/contact/","Contact us")+"."),index=False)
page("/terms-and-conditions/","Terms","Terms & Conditions | GLEAMINE","Terms for using the GLEAMINE website.","Terms and Conditions","Draft for legal review.",
 sec("Use of this site","The site is for information. Do not misuse it or disrupt it.")+sec("No sales","Nothing here is an offer to sell. Product descriptions are proposals and may change.")+sec("Ownership","Site content belongs to its owner and may not be copied without permission.")+sec("Legal details",ph("Legal entity, governing law, liability terms")),index=False)

CSS='''@view-transition{navigation:auto}
:root{--bg:#F3F5F4;--ink:#17232B;--line:#C5CDD0;--blue:#2742B8;--plate:#2742B8;color-scheme:light dark}
@media(prefers-color-scheme:dark){:root{--bg:#101A21;--ink:#F3F5F4;--line:#33444F;--blue:#A9B8FF;--plate:#1D2F7C}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:1.125rem/1.65 Newsreader,Georgia,serif}
a{color:var(--blue);text-underline-offset:.2em}a:hover{text-decoration-thickness:2px}:focus-visible{outline:2px solid var(--blue);outline-offset:3px}
h1,h2,nav,.brand,button,label{font-family:"Schibsted Grotesk",Arial,sans-serif}h1{font-size:clamp(2.8rem,9vw,7.5rem);line-height:.95;letter-spacing:-.045em;margin:0;font-weight:500}h2{font-size:1.25rem;font-weight:500;margin:0}
.wrap{max-width:74rem;margin:auto;padding:0 clamp(1.25rem,5vw,4rem)}
header{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;padding-block:1.25rem;border-bottom:1px solid var(--line)}
.brand{display:flex;gap:.6rem;align-items:center;letter-spacing:.2em;font-weight:600;color:var(--ink);text-decoration:none}.mark{width:28px}
nav{display:flex;gap:1.6rem;font-size:.95rem}nav a,footer a,.crumbs a{color:inherit;text-decoration:none}nav a[aria-current]{border-bottom:2px solid var(--blue)}
#menu{display:none}@media(max-width:760px){.js #menu{display:block}.js nav{display:none}.js nav.open{display:flex}nav{flex-direction:column;width:100%;gap:.5rem;padding-top:1rem}}
.crumbs{font-size:.9rem;margin-top:1.5rem}.hero{display:grid;grid-template-columns:2fr 1fr;gap:2rem;align-items:end;padding-block:clamp(3rem,10vw,8rem)}.hero p{font-size:1.4rem;max-width:32ch}.big{width:100%;color:var(--blue)}
.big path{stroke-dasharray:130;animation:draw 1.4s ease both}@keyframes draw{from{stroke-dashoffset:130}}@media(prefers-reduced-motion:reduce){*{animation:none!important}@view-transition{navigation:none}}
.row{display:grid;grid-template-columns:1fr 2fr;gap:1.5rem;padding-block:2.5rem;border-top:1px solid var(--line)}.row p{margin:0 0 .8rem;max-width:60ch}
.plate{background:var(--plate);color:#fff;padding:clamp(2rem,8vw,6rem);margin-bottom:3rem}.plate p{font-size:clamp(1.8rem,4vw,3.2rem);line-height:1.2;margin:0;max-width:20ch}
.shelf{list-style:none;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:1.5rem}.shelf i{display:block;aspect-ratio:3/4;background:var(--plate);margin-bottom:1rem}.shelf .s2{background:var(--line);border-radius:50% 50% 0 0}.shelf .s3{background:linear-gradient(135deg,var(--plate) 50%,var(--line) 50%)}
.founder{display:grid;grid-template-columns:1fr 1fr;gap:3rem;margin-bottom:3rem}.portrait{aspect-ratio:4/5;border:1px dashed var(--line);display:grid;place-items:center}
.ph{border-bottom:1px dashed var(--blue)}form{max-width:34rem;margin-bottom:3rem}label{display:block;margin-bottom:1rem}input,textarea{display:block;width:100%;padding:.75rem;background:none;color:inherit;border:1px solid var(--line);font:inherit}
button{background:var(--ink);color:var(--bg);border:0;padding:.8rem 1.4rem;font-size:1rem;cursor:pointer}button:disabled{opacity:.6;cursor:default}
footer{border-top:1px solid var(--ink);padding-block:3rem;margin-top:3rem;font-size:.95rem}footer a{margin-right:1.4rem;display:inline-block}
@media(max-width:760px){.hero,.row,.shelf,.founder{grid-template-columns:1fr}.big{width:9rem}}'''
put("assets/style.css",CSS)
def ld(d): return '<script type="application/ld+json">'+json.dumps(d).replace("<","\\u003c")+'</script>'
def render(path,v):
    name,title,desc,h1,lead,body,index,kind=v; u=URL+path
    org={"@type":"Organization","@id":URL+"/#org","name":"GLEAMINE","url":URL+"/","logo":URL+"/assets/symbol.svg"}
    w={"@type":kind,"@id":u+"#page","url":u,"name":title,"description":desc,"isPartOf":{"@id":URL+"/#site"}}
    g=[org,{"@type":"WebSite","@id":URL+"/#site","url":URL+"/","name":"GLEAMINE","publisher":{"@id":org["@id"]}},w]
    if kind=="FAQPage": w["mainEntity"]=[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":x}} for q,x in Q]
    if path=="/founder/" and f["name"]:
        w["@type"]="ProfilePage"; w["mainEntity"]={"@type":"Person","name":f["name"],"jobTitle":f["title"],"sameAs":f["sameAs"],"worksFor":{"@id":org["@id"]}}
    crumb=""
    if path not in("/","/404"):
        g.append({"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":x} for i,(n,x) in enumerate([("Home",URL+"/"),(name,u)])]})
        crumb=f'<div class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> / {name}</div>'
    nav="".join(f'<a href="{x}"{" aria-current=page" if x==path else ""}>{n}</a>' for x,n in NAV)
    foot="".join(a(x,n) for x,n in NAV+[("/faq/","FAQ"),("/privacy-policy/","Privacy"),("/terms-and-conditions/","Terms")])
    art=mark(cls="big") if path=="/" else ""
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><meta name="description" content="{desc}">{"" if index else '<meta name="robots" content="noindex">'}<link rel="canonical" href="{u}"><meta property="og:type" content="website"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{u}"><link rel="icon" href="/assets/favicon.svg"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Newsreader:opsz,wght@6..72,400&family=Schibsted+Grotesk:wght@400;500;600&display=swap"><link rel="stylesheet" href="/assets/style.css"><script>document.documentElement.className="js"</script>{ld({"@context":"https://schema.org","@graph":g})}</head><body><div class="wrap"><header><a class="brand" href="/">{mark()}GLEAMINE</a><button id="menu" aria-expanded="false" aria-controls="nav">Menu</button><nav id="nav" aria-label="Main">{nav}</nav></header><main>{crumb}<div class="hero"><div><h1>{h1}</h1><p>{lead}</p></div>{art}</div>{body}</main><footer>{foot}<p>© 2026 GLEAMINE. Care for the things you keep.</p></footer></div><script>menu.onclick=()=>menu.setAttribute("aria-expanded",nav.classList.toggle("open"))</script></body></html>'''
for p,v in P.items(): put(p.strip("/")+"/index.html" if p!="/" else "index.html",render(p,v))
put("404.html",render("/404",("Not found","Page not found | GLEAMINE","This page does not exist.","Page not found","The address may have changed.",sec("Try",a("/","Return home")),False,"WebPage")))
put("sitemap.xml",'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+"".join(f"<url><loc>{URL}{p}</loc></url>" for p,v in P.items() if v[6])+'</urlset>')
put("robots.txt",f"User-agent: *\nAllow: /\nSitemap: {URL}/sitemap.xml\n")
def svg(body,vb="0 0 64 64"): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">{body}</svg>'
g=lambda c:f'<path d="M46.1 15.1A22 22 0 1 0 54 32H32" fill="none" stroke="{c}" stroke-width="8"/>'
word=lambda c,x,y,an="start":f'<text x="{x}" y="{y}" text-anchor="{an}" font-family="Schibsted Grotesk,Arial" font-weight="600" font-size="28" letter-spacing="6" fill="{c}">GLEAMINE</text>'
put("assets/symbol.svg",svg(g("#17232B")))
put("assets/symbol-reversed.svg",svg(g("#F3F5F4")))
put("assets/favicon.svg",svg('<rect width="64" height="64" fill="#2742B8"/>'+g("#fff")))
for n,c in [("logo","#17232B"),("logo-reversed","#F3F5F4"),("logo-black","#000")]: put(f"assets/{n}.svg",svg(g(c)+word(c,76,42),"0 0 290 64"))
put("assets/logo-stacked.svg",svg('<g transform="translate(78)">'+g("#17232B")+'</g>'+word("#17232B",110,104,"middle"),"0 0 220 116"))
for h in OUT.rglob("*.html"):
    for l in re.findall(r'(?:href|src)="(/[^"]*)"',h.read_text()):
        t=OUT/l.strip("/"); assert t.is_file() or (t/"index.html").is_file(),(h,l)
print("links ok",len(P))

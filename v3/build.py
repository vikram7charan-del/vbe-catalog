#!/usr/bin/env python3
"""VBE वेबसाइट v3 बनाओ — मोबाइल पहले, 6 अंक मॉडल नंबर (CC-SS-NN), WhatsApp कार्ट।

चलाओ:  python3 v3/build.py [बाहर-फ़ोल्डर]      (डिफ़ॉल्ट v3/out — git में नहीं)
डेटा:  v3/data/catalog.json   फोटो: v3/photos/<मॉडल>/<n>-1200.webp, <n>-400.webp  (v3/photos.py से)
आख़िर में पहरा चलता है: भाव-चिह्न/₹, दूसरा मोबाइल, आर्मी दावा, ख़रीद भाव — कुछ मिला तो बिल्ड फ़ेल।
"""
import html, json, os, re, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.join(HERE, "out")
DATA = json.load(open(os.path.join(HERE, "data", "catalog.json"), encoding="utf-8"))
WA = "919509553600"
E = lambda s: html.escape(str(s), quote=True)

CATS = DATA["categories"]
SUBS = DATA["subcategories"]
ITEMS = sorted(DATA["items"], key=lambda i: i["model"])


def check_data():
    seen = set()
    rx = re.compile(r"^\d{2}-\d{2}-\d{2}$")
    sub_codes = {s["code"] for s in SUBS}
    cat_codes = {c["cc"] for c in CATS}
    for s in SUBS:
        assert s["code"][:2] in cat_codes, f"उप-श्रेणी {s['code']} की श्रेणी नहीं"
    for it in ITEMS:
        m = it["model"]
        assert rx.match(m), f"मॉडल नंबर ग़लत: {m}"
        assert m not in seen, f"मॉडल नंबर दोहरा: {m}"
        seen.add(m)
        assert m[:5] in sub_codes, f"{m} की उप-श्रेणी दर्ज नहीं"
        assert len(it.get("photos", [])) <= 4, f"{m}: 4 से ज़्यादा फोटो"
        for k in ("cost", "buy", "purchase", "kharid"):
            assert k not in it, f"{m}: ख़रीद भाव का खाना '{k}' — वेबसाइट पर कभी नहीं"


def bi(en, hi, tag="span", cls="bi"):
    return f'<{tag} class="{cls}">{E(en)}<span class="h">{E(hi)}</span></{tag}>'


def ph(it, size="400"):
    p = it.get("photos") or []
    return f"photos/{it['model']}/{p[0]['n']}-{size}.webp" if p else ""


def specline(it):
    return it.get("line") or " · ".join(s[2] for s in it.get("specs", [])[:3])


def url(it):
    return f"m/{it['model']}.html"


ICON = {
 "search": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/></svg>',
 "cart": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><path d="M3 4h2.2l2.1 10.2a1.5 1.5 0 0 0 1.5 1.2h8.6a1.5 1.5 0 0 0 1.5-1.1L21 8H6.1"/><circle cx="9.5" cy="19.5" r="1.4"/><circle cx="17" cy="19.5" r="1.4"/></svg>',
 "wa": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.1l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.9 11.9 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.8-1.3 2.2 2.2 0 0 0 .2-1.3c-.1-.1-.3-.2-.5-.3z"/></svg>',
 "cam": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><rect x="3" y="6" width="18" height="13" rx="2"/><circle cx="12" cy="12.5" r="3.6"/><path d="M8.5 6l1.4-2h4.2l1.4 2"/></svg>',
 "l": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg>',
 "r": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg>',
}


def page(root, title, desc, body, bar=False, active=""):
    cls = ' class="has-bar"' if bar else ""
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{E(title)}</title>
<meta name="claude:search" content="Vande Bharat Enterprises (VBE) product catalogue website, mobile first. Browse categories, open a product page with photo slider and specifications, add items to a cart and send a quotation request on WhatsApp. Bilingual English and Hindi, navy and cream design.">
<meta name="description" content="{E(desc)}">
<meta name="theme-color" content="#0B1A33">
<link rel="icon" href="{root}assets/favicon-32.png"><link rel="apple-touch-icon" href="{root}assets/app-icon-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600&family=Mukta:wght@400;500;600;700;800&display=swap">
<link rel="stylesheet" href="{root}assets/app.css">
</head><body data-root="{root}"{cls}>
<a class="sr" href="#main">Skip to content</a>
<header class="top"><div class="wrap">
 <a class="brand" href="{root}index.html" aria-label="VBE home / मुख्य पेज"><img src="{root}assets/vbe-mark-simple-cream.svg" alt="" width="26" height="32">
  <span><b>VBE</b><small>Vande Bharat Enterprises · Barmer</small></span></a>
 <div class="ic">
  <button class="icb" type="button" data-act="search" aria-expanded="false" aria-controls="srch" aria-label="Search / खोजें">{ICON['search']}</button>
  <a class="icb" href="{root}cart.html" aria-label="Cart / कार्ट">{ICON['cart']}<span class="cnt" data-cnt hidden>0</span></a>
 </div></div></header>
<div class="srch" id="srch" hidden><div class="wrap"><form role="search">
 <label class="sr" for="q">Search by name or model number / नाम या मॉडल नंबर से खोजें</label>
 <input id="q" type="search" inputmode="search" autocomplete="off" placeholder="Name or Model No. (e.g. 100201) / नाम या मॉडल नंबर">
 <button class="btn btn-p" type="submit" style="min-height:50px">{ICON['search']}<span class="sr">Search</span></button>
 </form><ul class="res" id="res" aria-live="polite"></ul></div></div>
<main id="main">{body}</main>
<footer class="foot"><div class="wrap">
 <a class="brand" href="{root}index.html"><img src="{root}assets/vbe-mark-simple-cream.svg" alt="" width="26" height="32"><span><b>VBE</b><small>Vande Bharat Enterprises</small></span></a>
 <p>Manufacturer &amp; supplier · Jalipa Cantt, Barmer, Rajasthan<br>निर्माता व सप्लायर · जालीपा कैंट, बाड़मेर, राजस्थान</p>
 <p>Contact: Vikram · WhatsApp <a href="https://wa.me/{WA}">95095 53600</a><br>संपर्क: विक्रम · WhatsApp 95095 53600</p>
 <p>Email: <a href="mailto:vikramcharan3600@gmail.com">vikramcharan3600@gmail.com</a></p>
 <p>GSTIN: available on WhatsApp / WhatsApp पर माँगें</p>
 <a class="btn btn-g wa" href="https://wa.me/{WA}">{ICON['wa']}<span class="bi">Chat on WhatsApp<span class="h">WhatsApp पर बात करें</span></span></a>
</div></footer>
<a class="fcart" href="{root}cart.html" hidden>{ICON['cart']}<span class="bi">Cart<span class="h">कार्ट</span></span><span class="n">0</span></a>
<script src="{root}assets/idx.js"></script><script src="{root}assets/app.js" defer></script>
</body></html>
"""


def slide(root, it, en=None, hi=None, n=None, first=False, home=False):
    phs = it.get("photos") or []
    if phs:
        p = phs[n or 0]
        src = f"{root}photos/{it['model']}/{p['n']}"
        img = (f'<img src="{src}-1200.webp" srcset="{src}-400.webp 400w, {src}-1200.webp 1200w" '
               f'sizes="(min-width:700px) 600px, 100vw" alt="{E(it["en"])}" '
               f'{"fetchpriority=\"high\"" if first else "loading=\"lazy\""} decoding="async">')
    else:
        img = f'<div class="ph0">{ICON["cam"]}Photo coming soon<br>फ़ोटो जल्द</div>'
    cap_t = en or it["en"]
    cap_h = hi or it["hi"]
    link = f'<a href="{root}{url(it)}" style="color:inherit;text-decoration:none">' if home else ""
    endl = "</a>" if home else ""
    return (f'<figure class="sl-c">{link}<div class="fr">{img}</div>'
            f'<figcaption><span class="m">Model No. {it["model"]}</span>'
            f'<span class="t">{E(cap_t)}</span><span class="h">{E(cap_h)}</span>'
            f'<span class="s">{E(specline(it))}</span></figcaption>{endl}</figure>')


def slider(cells, label, home=False):
    return (f'<section class="sld{" sl-home" if home else ""}" aria-roledescription="carousel" aria-label="{E(label)}" tabindex="0">'
            f'<div class="sl-tr">{"".join(cells)}</div>'
            f'<button class="sl-a l" type="button" aria-label="Previous / पिछला">{ICON["l"]}</button>'
            f'<button class="sl-a r" type="button" aria-label="Next / अगला">{ICON["r"]}</button>'
            f'<div class="sl-d"></div></section>')


def ask_url(it):
    from urllib.parse import quote
    msg = f"नमस्ते विक्रम जी, मुझे Model {it['model']} – {it['wa']} के बारे में जानकारी चाहिए।"
    return f"https://wa.me/{WA}?text={quote(msg)}"


def price_html(it):
    if it.get("price"):
        return f'<div class="price"><b>{E(it["price"])}</b></div>'
    return '<div class="price"><b>Price on request</b><span class="h">भाव के लिए संपर्क करें</span></div>'


def card(root, it):
    p = ph(it)
    img = f'<img src="{root}{p}" alt="" loading="lazy" decoding="async">' if p else ICON["cam"]
    m = it["model"]
    return (f'<article class="card" data-card="{m}"><a class="ph" href="{root}{url(it)}" tabindex="-1" aria-hidden="true">{img}</a>'
            f'<div class="bd"><span class="m">Model No. {m}</span>'
            f'<a class="t bi" href="{root}{url(it)}">{E(it["en"])}<span class="h">{E(it["hi"])}</span></a>'
            f'<span class="pr">{"Price on request · भाव के लिए संपर्क करें" if not it.get("price") else E(it["price"])}</span>'
            f'<button class="btn btn-p add" type="button" data-act="add" data-m="{m}"><span class="bi">Add to Cart<span class="h">कार्ट में डालें</span></span></button>'
            f'<div class="qty" role="group" aria-label="Quantity / मात्रा" hidden><button type="button" data-act="dec" data-m="{m}" aria-label="Less / कम">−</button>'
            f'<output>0</output><button type="button" data-act="inc" data-m="{m}" aria-label="More / ज़्यादा">+</button></div></div></article>')


def cat_of(code):
    return next(c for c in CATS if c["cc"] == code[:2])


def sub_of(code):
    return next(s for s in SUBS if s["code"] == code[:5])


def crumbs(root, parts):
    out = [f'<a href="{root}index.html">Home</a>']
    for href, label in parts:
        out.append('<span aria-hidden="true">›</span>')
        out.append(f'<a href="{root}{href}">{E(label)}</a>' if href else f'<span>{E(label)}</span>')
    return f'<nav class="crumb" aria-label="Breadcrumb">{"".join(out)}</nav>'


def product(it):
    r = "../"
    m = it["model"]
    c, s = cat_of(m), sub_of(m)
    phs = it.get("photos") or []
    cells = [slide(r, it, n=k, first=(k == 0)) for k in range(len(phs))] or [slide(r, it)]
    specs = "".join(f'<tr><th>{E(a)}<span class="h">{E(b)}</span></th><td>{E(x)}<span class="h">{E(y)}</span></td></tr>' for a, b, x, y in it.get("specs", []))
    body = f"""<div class="wrap pd">
{crumbs(r, [(f"c/{c['cc']}.html", c['en']), (f"s/{s['code']}.html", s['en'])])}
<div class="pd-grid">
{slider(cells, "Photos of Model " + m + " / फ़ोटो")}
<div>
 <div class="pd-head">
  <div class="eyebrow">{E(s['en'])} · {E(s['hi'])}</div>
  <h1 style="margin-top:8px">{E(it['en'])}<span class="h">{E(it['hi'])}</span></h1>
  <div class="chips"><span class="chip">Model No. {m}</span><span class="chip sku">SKU {E(it['sku'])}</span></div>
  <p class="lead">{E(it.get('lead_en',''))}<span class="h">{E(it.get('lead_hi',''))}</span></p>
 </div>
 {price_html(it)}
 <div class="buy">
  <div class="qty" role="group" aria-label="Quantity / मात्रा"><button type="button" data-act="pddec" aria-label="Less / कम">−</button>
   <input id="pdq" type="number" inputmode="numeric" min="1" max="999" value="1" aria-label="Quantity / मात्रा">
   <button type="button" data-act="pdinc" aria-label="More / ज़्यादा">+</button></div>
  <button class="btn btn-p" type="button" data-act="pdadd" data-m="{m}">{ICON['cart']}<span class="bi">Add to Cart<span class="h">कार्ट में डालें</span></span></button>
 </div>
 <div class="added" data-incart="{m}" aria-live="polite"></div>
 <a class="btn btn-o full ask" href="{ask_url(it)}" target="_blank" rel="noopener" data-act="ask" data-m="{m}">{ICON['wa']}<span class="bi">Ask about this model<span class="h">💬 इस मॉडल के बारे में पूछें</span></span></a>
</div></div>
<section class="sec"><h2>Specifications<span class="h">स्पेसिफ़िकेशन</span></h2>
 <table class="spec"><tbody><tr><th>Model No.<span class="h">मॉडल नंबर</span></th><td>{m}</td></tr><tr><th>SKU</th><td>{E(it['sku'])}</td></tr>{specs}</tbody></table>
 <p class="note">Size, power and finish can be confirmed on WhatsApp.<br>नाप, बिजली और फ़िनिश WhatsApp पर पक्का करें।</p>
</section>
<section class="sec"><h2>How to order<span class="h">ऑर्डर कैसे करें</span></h2>
 <ul class="trust">
  <li><div><b>Add to cart, choose quantity</b><span>कार्ट में डालें, मात्रा चुनें</span></div></li>
  <li><div><b>Send the list on WhatsApp</b><span>सूची WhatsApp पर भेजें — मॉडल नंबर अपने-आप जाता है</span></div></li>
  <li><div><b>Get a quotation from Vikram</b><span>विक्रम जी से कोटेशन पाएँ — ऑनलाइन भुगतान नहीं</span></div></li>
 </ul></section>
</div>
<div class="bar" role="region" aria-label="Order / ऑर्डर"><div class="wrap">
 <a class="icw" href="{ask_url(it)}" target="_blank" rel="noopener" data-act="ask" data-m="{m}" aria-label="Ask about this model on WhatsApp / इस मॉडल के बारे में पूछें">{ICON['wa']}</a>
 <button class="btn btn-o" type="button" data-act="add" data-m="{m}"><span class="bi">Add to Cart<span class="h">कार्ट में डालें</span></span></button>
 <a class="btn btn-p" href="../cart.html"><span class="bi">View Cart<span class="h">कार्ट देखें</span></span></a>
</div></div>"""
    return page(r, f"Model {m} – {it['en']} | VBE", f"Model No. {m} ({m.replace('-', '')}) – {it['en']}. {it['hi']}. Request a quotation on WhatsApp.", body, bar=True)


def subpage(s):
    r = "../"
    c = cat_of(s["code"])
    its = [i for i in ITEMS if i["model"].startswith(s["code"] + "-")]
    body = f"""<div class="wrap">{crumbs(r, [(f"c/{c['cc']}.html", c['en']), ("", s['en'])])}
<div class="eyebrow" style="margin-top:8px">{s['code']}</div><h1 style="margin-top:6px">{E(s['en'])}<span class="h">{E(s['hi'])}</span></h1>
<div class="grid">{''.join(card(r, i) for i in its) or '<p class="empty">Products coming soon. / सामान जल्द।</p>'}</div></div>"""
    return page(r, f"{s['code']} {s['en']} | VBE", f"{s['en']} – {s['hi']}", body)


def catpage(c):
    r = "../"
    subs = [s for s in SUBS if s["code"].startswith(c["cc"] + "-")]
    li = []
    for s in subs:
        n = sum(1 for i in ITEMS if i["model"].startswith(s["code"] + "-"))
        li.append(f'<li><a href="{r}s/{s["code"]}.html"><span class="cc">{s["code"]}</span><span class="t bi">{E(s["en"])}<span class="h">{E(s["hi"])}</span></span><span class="n">{n} model{"s" if n != 1 else ""}</span></a></li>')
    body = f"""<div class="wrap">{crumbs(r, [("", c['en'])])}
<div class="eyebrow" style="margin-top:8px">Category {c['cc']}</div><h1 style="margin-top:6px">{E(c['en'])}<span class="h">{E(c['hi'])}</span></h1>
<ul class="subs">{''.join(li) or '<li class="empty">Products coming soon. / सामान जल्द।</li>'}</ul></div>"""
    return page(r, f"{c['cc']} {c['en']} | VBE", f"{c['en']} – {c['hi']}", body)


def home():
    r = ""
    cells = []
    for hs in DATA.get("home_slides", []):
        it = next(i for i in ITEMS if i["model"] == hs["model"])
        cells.append(slide(r, it, hs.get("en"), hs.get("hi"), first=not cells, home=True))
    tiles = []
    for c in CATS:
        n = sum(1 for i in ITEMS if i["model"].startswith(c["cc"] + "-"))
        tiles.append(f'<a class="cat{"" if n else " off"}" href="c/{c["cc"]}.html"><span class="cc">{c["cc"]}</span>'
                     f'<span class="t bi">{E(c["en"])}<span class="h">{E(c["hi"])}</span></span>'
                     f'<span class="n">{f"{n} model" + ("s" if n != 1 else "") if n else "Coming soon · जल्द"}</span></a>')
    body = f"""<div class="wrap"><section class="hero">
<div class="eyebrow">Manufacturer · Supplier · Barmer</div>
<h1 style="margin-top:8px">One Partner. Every Need.<span class="h">हर ज़रूरत के लिए एक भरोसेमंद साथी</span></h1>
<p>We make and supply kitchen &amp; mess equipment, furniture, RO plants, coolers and more.<span class="h">हम किचन व मेस उपकरण, फर्नीचर, RO प्लांट, कूलर और बहुत कुछ बनाते व सप्लाई करते हैं।</span></p>
</section>
{slider(cells, "Featured products / चुनिंदा सामान", home=True) if cells else ""}
<section class="sec"><h2>Categories<span class="h">श्रेणियाँ</span></h2><div class="cats">{''.join(tiles)}</div></section>
<section class="sec"><h2>New models<span class="h">नए मॉडल</span></h2><div class="grid">{''.join(card(r, i) for i in ITEMS[-8:])}</div></section>
</div>"""
    return page(r, "VBE – Vande Bharat Enterprises | Manufacturer & Supplier, Barmer", "Kitchen & mess equipment, furniture, RO plants, coolers. Request a quotation on WhatsApp.", body)


def cartpage():
    body = f"""<div class="wrap">{crumbs("", [("", "Cart")])}
<h1 style="margin-top:6px">Your Cart<span class="h">आपका कार्ट</span></h1>
<div id="cartPage"></div>
<div id="cartSend" hidden>
 <div class="who" id="who"><b class="bi" style="color:var(--navy)">Your details (optional)<span class="h">आपकी जानकारी (चाहें तो)</span></b>
  <label>Name<span class="h">नाम</span><input name="name" autocomplete="name" maxlength="60"></label>
  <label>Unit / Organisation<span class="h">यूनिट / संस्था</span><input name="unit" autocomplete="organization" maxlength="60"></label>
  <label>City<span class="h">शहर</span><input name="city" autocomplete="address-level2" maxlength="60"></label>
 </div>
 <div class="send">
  <a class="btn btn-g full" href="https://wa.me/{WA}" target="_blank" rel="noopener" data-act="quote">{ICON['wa']}<span class="bi">Request Quotation on WhatsApp<span class="h">कोटेशन माँगें</span></span></a>
  <button class="btn btn-o full" type="button" data-act="clear"><span class="bi">Clear cart<span class="h">कार्ट ख़ाली करें</span></span></button>
 </div>
 <p class="note">This message will open in WhatsApp to 95095 53600 (Vikram). No online payment.<br>यह संदेश WhatsApp में 95095 53600 (विक्रम) को खुलेगा। ऑनलाइन भुगतान नहीं।</p>
 <div class="msgpv" id="msgpv" aria-label="Message preview / संदेश की झलक"></div>
</div></div>"""
    return page("", "Cart – Request Quotation | VBE", "Your selected products. Send the list on WhatsApp for a quotation.", body)


def guard(out):
    bad = []
    rx_money = re.compile(r"₹\s?\d|Rs\.?\s?\d|INR\s?\d", re.I)
    rx_phone = re.compile(r"(?<!\d)[6-9]\d{9}(?!\d)")
    rx_claim = re.compile(r"army\s+approved|\bISO\s?\d{3,5}|indian\s+army\s+logo|सेना\s+द्वारा\s+स्वीकृत", re.I)
    for dp, _, fs in os.walk(out):
        for f in fs:
            if not f.endswith((".html", ".js", ".json")):
                continue
            t = open(os.path.join(dp, f), encoding="utf-8").read()
            rel = os.path.relpath(os.path.join(dp, f), out)
            if rx_money.search(t):
                bad.append(f"{rel}: भाव/₹")
            for n in set(rx_phone.findall(t)) - {"9509553600"}:
                bad.append(f"{rel}: दूसरा मोबाइल {n}")
            if rx_claim.search(t):
                bad.append(f"{rel}: प्रमाणपत्र/आर्मी दावा")
            if "@" in t and re.search(r"[\w.]+@(?!.*vikramcharan3600@gmail\.com)[\w.]+\.\w+", t.replace("vikramcharan3600@gmail.com", "")):
                bad.append(f"{rel}: दूसरा ईमेल")
    return bad


def main():
    check_data()
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    for d in ("m", "c", "s", "assets", "photos"):
        os.makedirs(os.path.join(OUT, d), exist_ok=True)
    for f in os.listdir(os.path.join(HERE, "assets")):
        shutil.copy(os.path.join(HERE, "assets", f), os.path.join(OUT, "assets", f))
    for it in ITEMS:
        src = os.path.join(HERE, "photos", it["model"])
        if it.get("photos") and os.path.isdir(src):
            dst = os.path.join(OUT, "photos", it["model"])
            os.makedirs(dst, exist_ok=True)
            for p in it["photos"]:
                for sz in ("400", "1200"):
                    fn = f"{p['n']}-{sz}.webp"
                    assert os.path.getsize(os.path.join(src, fn)) <= 80 * 1024, f"{it['model']}/{fn} 80 KB से बड़ी"
                    shutil.copy(os.path.join(src, fn), os.path.join(dst, fn))
    idx = [{"m": i["model"], "sku": i["sku"], "en": i["en"], "hi": i["hi"], "wa": i["wa"], "url": url(i), "img": ph(i)} for i in ITEMS]
    open(os.path.join(OUT, "assets", "idx.js"), "w", encoding="utf-8").write("window.VBE=" + json.dumps({"items": idx}, ensure_ascii=False) + ";\n")
    w = lambda p, t: open(os.path.join(OUT, p), "w", encoding="utf-8").write(t)
    w("index.html", home())
    w("cart.html", cartpage())
    for c in CATS:
        w(f"c/{c['cc']}.html", catpage(c))
    for s in SUBS:
        w(f"s/{s['code']}.html", subpage(s))
    for it in ITEMS:
        w(url(it), product(it))
    bad = guard(OUT)
    if bad:
        print("⛔ पहरा:", *bad, sep="\n  ")
        sys.exit(1)
    n = sum(len(fs) for _, _, fs in os.walk(OUT))
    size = sum(os.path.getsize(os.path.join(dp, f)) for dp, _, fs in os.walk(OUT) for f in fs)
    print(f"✅ v3 बनी: {OUT} · {n} फ़ाइल · {size/1024:.0f} KB · {len(ITEMS)} मॉडल · पहरा पास")


if __name__ == "__main__":
    main()

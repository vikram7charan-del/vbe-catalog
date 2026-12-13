#!/usr/bin/env python3
"""कदम 3: VBE वेबसाइट की नमूना स्क्रीनें (फ़ोन 360px + डेस्कटॉप होम) — कैनवास artboards।"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
B = json.load(open(os.path.join(HERE, 'blobs.json')))
OUT = sys.argv[1]
WA = '9509553600'


def I(n):
    return '/_blob/' + B[n]


GF = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cinzel:wght@500;700&amp;family=Tiro+Devanagari+Hindi&amp;family=Mukta:wght@400;600;800&amp;display=swap">'
CSS = """body{margin:0;background:#FFFFFF}
.ph{width:360px;box-sizing:border-box;position:relative;background:#FFFFFF;color:#141B2D;font-family:Mukta,sans-serif;overflow:hidden}
.bar{height:56px;background:#0F1E3D;border-bottom:2px solid #C9A24A;display:flex;align-items:center;gap:8px;padding:0 6px 0 14px}
.ib{width:44px;height:44px;border:0;background:transparent;color:#F4EAD2;display:flex;align-items:center;justify-content:center;position:relative;padding:0;text-decoration:none}
.ib svg{width:22px;height:22px}.cnt{position:absolute;top:6px;right:3px;min-width:18px;height:18px;border-radius:9px;background:#C9A24A;color:#0F1E3D;font:800 11px/18px Mukta,sans-serif;text-align:center}
.chip{display:inline-flex;align-items:center;height:30px;padding:0 12px;border-radius:999px;border:1px solid #E4E1D8;background:#F7F5F0;font:600 13px/18px Mukta,sans-serif;color:#141B2D;white-space:nowrap}
.oem{background:#0F1E3D;border-color:#C9A24A;color:#F4EAD2}.gem{background:#E6F3EC;border-color:#E6F3EC;color:#2E7D5B}
.opt{min-height:44px;padding:4px 12px;border-radius:12px;border:1px solid #E4E1D8;background:#FFFFFF;font:600 14px/18px Mukta,sans-serif;color:#141B2D;text-align:center;cursor:pointer}
.opt.on{background:#0F1E3D;border-color:#0F1E3D;color:#FFFFFF}
.tick{display:flex;align-items:center;gap:10px;min-height:48px;padding:0 12px;border:1px solid #E4E1D8;border-radius:12px;background:#FFFFFF;font:600 14px/20px Mukta,sans-serif;color:#141B2D;cursor:pointer;width:100%;text-align:left}
.tick .bx{width:22px;height:22px;border-radius:6px;border:2px solid #9AA1B0;flex:none;display:flex;align-items:center;justify-content:center;color:#FFFFFF}
.tick.on{border-color:#0F1E3D;background:#F7F5F0}.tick.on .bx{background:#0F1E3D;border-color:#0F1E3D}
.sec{font:800 17px/24px Mukta,sans-serif;margin:0;color:#0F1E3D}.mut{color:#4B5468}
.btn{min-height:48px;border-radius:12px;border:1px solid #0F1E3D;background:#0F1E3D;color:#FFFFFF;font:600 16px/22px Mukta,sans-serif;display:flex;align-items:center;justify-content:center;gap:8px;padding:0 16px;text-decoration:none;cursor:pointer}
.btn.gh{background:#FFFFFF;color:#0F1E3D;border-color:#E4E1D8}.btn.gd{background:#F6EDD6;border-color:#C9A24A;color:#141B2D}
.card{border:1px solid #E4E1D8;border-radius:16px;overflow:hidden;background:#FFFFFF;text-decoration:none;color:#141B2D;display:block}
.eb{font:500 11px/16px Cinzel,serif;letter-spacing:.16em;color:#8A6A1F;text-transform:uppercase}
.h1{margin:2px 0 0;font:700 25px/30px Cinzel,serif;color:#0F1E3D}.hi{margin:2px 0 0;font:400 18px/26px 'Tiro Devanagari Hindi',serif}
.fld{display:flex;flex-direction:column;gap:4px;font:600 13px/18px Mukta,sans-serif;color:#4B5468}
.fld input,.fld textarea{font:400 16px/22px Mukta,sans-serif;color:#141B2D;border:1px solid #D5D2C8;border-radius:12px;padding:12px;min-height:48px;box-sizing:border-box;background:#FFFFFF}
"""

ICON = {
 'back': '<path d="M15 5l-7 7 7 7"/>',
 'search': '<circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/>',
 'list': '<path d="M7 4h10l2 3v13H5V7z"/><path d="M9 11h6M9 15h4"/>',
 'wa': '<path d="M4 20l1.3-4A8 8 0 1 1 8.5 19z"/><path d="M9 9.5c.5 2.5 2.5 4.5 5 5l1.2-1.2 2 1-.6 1.6c-3.6.4-8.4-4.4-8-8l1.6-.6 1 2z"/>',
 'sofa': '<path d="M4 13h16v4H4zM6 13V9a2 2 0 0 1 2-2h8a2 2 0 0 1 2 2v4M5 17v2M19 17v2M3 12v5M21 12v5"/>',
 'drop': '<path d="M12 3q6 7 6 11a6 6 0 0 1-12 0q0-4 6-11z"/><path d="M9.5 14.5a2.5 2.5 0 0 0 2.5 2.5"/>',
 'cooler': '<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M8 7h8M8 10h8M8 13h8M9 17h6"/>',
 'pc': '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M9 20h6M12 16v4"/>',
 'pot': '<path d="M4 10h16v3a6 6 0 0 1-6 6h-4a6 6 0 0 1-6-6z"/><path d="M2 10h20M9 6c0-1 1-2 3-2s3 1 3 2"/>',
 'paint': '<rect x="4" y="3" width="13" height="6" rx="1.5"/><path d="M17 6h2v5h-7v3"/><rect x="10.5" y="14" width="3" height="7" rx="1"/>',
 'spray': '<path d="M9 8h6v13H9zM10 8V5h4v3M14 5h3M16 2v2"/>',
 'pen': '<path d="M5 19l1-4L16 5l3 3L9 18zM14 7l3 3"/>',
 'spice': '<path d="M6 8h12l-1 12H7z"/><path d="M8 8V5h8v3M10 12h4"/>',
 'train': '<circle cx="12" cy="7" r="3"/><path d="M5 21v-3a7 7 0 0 1 14 0v3M9 14l3 3 3-3"/>',
 'frame': '<rect x="4" y="4" width="16" height="16" rx="1"/><path d="M4 12h16M12 4v16"/>',
 'wall': '<rect x="3" y="4" width="18" height="16" rx="1"/><path d="M3 9h18M3 15h18M9 4v5M15 9v6M9 15v5"/>',
 'check': '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
 'plus': '<path d="M12 5v14M5 12h14"/>',
 'home': '<path d="M4 11l8-7 8 7v9H4z"/><path d="M10 20v-6h4v6"/>',
 'grid': '<rect x="4" y="4" width="7" height="7" rx="1.5"/><rect x="13" y="4" width="7" height="7" rx="1.5"/><rect x="4" y="13" width="7" height="7" rx="1.5"/><rect x="13" y="13" width="7" height="7" rx="1.5"/>',
}


def ic(name, size=22, color='currentColor', sw=1.7):
    return f'<svg viewBox="0 0 24 24" width="{size}" height="{size}" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON[name]}</svg>'


CATS = [('sofa', 'हेरिटेज फर्नीचर', 'सागवान · शीशम', 'S3-Category.dc.html'), ('drop', 'RO वॉटर प्लांट', 'हम बनाते हैं', 'S3-Item.dc.html'),
        ('cooler', 'डेज़र्ट कूलर', 'हम बनाते हैं', ''), ('pc', 'कंप्यूटर और IT', 'UPS · LAN · प्रिंटर', 'S3-Computer.dc.html'),
        ('pot', 'मेस मशीनें', 'Ambala Frost', 'AFI-Mobile-Rice.dc.html'), ('paint', 'पेंट', '1 L से 20 L', ''),
        ('spray', 'सफ़ाई-हाइजीन', 'फ़िनाइल · हैंडवॉश', ''), ('pen', 'स्टेशनरी', 'A4 · लीगल रीम', ''),
        ('spice', 'मसाले-राशन', 'मेस के लिए', ''), ('train', 'ट्रेनिंग सामान', 'मैदान · क्लास', ''),
        ('frame', 'एल्युमिनियम काम', 'खिड़की · पार्टीशन', ''), ('wall', 'वॉलपेपर-पैनल', 'लगाकर देते हैं', '')]


def appbar(count=2, back=None, title=None):
    left = (f'<a class="ib" href="{back}" aria-label="पीछे" style="margin-left:-10px">{ic("back")}</a>' if back else '')
    mid = (f'<span style="font:600 15px/20px Mukta,sans-serif;color:#F4EAD2;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">{title}</span>' if title else
           f'<img src="{I("vbe-tile")}" alt="" style="width:34px;height:29px"><span style="display:flex;flex-direction:column"><span style="font:700 14px/16px Cinzel,serif;letter-spacing:.12em;color:#E2C27A">VBE</span><span style="font:400 11px/14px Mukta,sans-serif;color:#C8BFA6">वंदे भारत एंटरप्राइजेज</span></span>')
    return f"""<div class="bar">{left}{mid}
<a class="ib" href="#" aria-label="खोजें" style="margin-left:auto">{ic('search')}</a>
<a class="ib" href="S3-Quote.dc.html" aria-label="कोटेशन सूची, {count} सामान">{ic('list')}<span class="cnt">{count}</span></a></div>"""


def tabbar(active):
    items = [('home', 'होम', 'S3-Home.dc.html'), ('grid', 'श्रेणियाँ', 'S3-Category.dc.html'), ('list', 'कोटेशन', 'S3-Quote.dc.html'), ('wa', 'WhatsApp', f'https://wa.me/91{WA}')]
    out = []
    for k, t, h in items:
        on = k == active
        out.append(f'<a href="{h}" style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;min-height:56px;text-decoration:none;color:{"#0F1E3D" if on else "#4B5468"};font:{"800" if on else "600"} 12px/16px Mukta,sans-serif">{ic(k, 22, "currentColor", 2 if on else 1.6)}{t}</a>')
    return '<nav style="position:absolute;left:0;right:0;bottom:0;display:flex;background:#FFFFFF;border-top:1px solid #E4E1D8;box-shadow:0 -6px 20px rgba(15,30,61,0.06)">' + ''.join(out) + '</nav>'


def wrap(title, w, h, body, logic='renderVals() {\nreturn {};\n}', props='', extra_css=''):
    return f"""<!doctype html>
<html lang="hi">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
{GF}
<style>
{CSS}{extra_css}</style>
</helmet>
{body}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{w},"height":{h}}}{props}}}'>
class Component extends DCLogic {{
{logic}
}}
</script>
</body>
</html>
"""


def slot(label, ratio='4 / 3', extra=''):
    return f'<div data-picture-slot style="width:100%;aspect-ratio:{ratio};background:#F7F5F0;display:flex;align-items:center;justify-content:center;color:#6B6455;font:600 13px/18px Mukta,sans-serif;text-align:center;{extra}">{label}</div>'


# ---------- 1. होम ----------
def home():
    tiles = ''.join(
        f'<a href="{href or "#"}" style="display:flex;flex-direction:column;align-items:center;gap:6px;padding:12px 4px 10px;border:1px solid #E4E1D8;border-radius:16px;background:#FFFFFF;text-decoration:none;color:#141B2D;min-height:44px">'
        f'<span style="width:46px;height:46px;border-radius:23px;background:#F7F5F0;border:1px solid #E9DFC4;display:flex;align-items:center;justify-content:center;color:#0F1E3D">{ic(k, 24)}</span>'
        f'<span style="font:700 13px/17px Mukta,sans-serif;text-align:center">{t}</span><span style="font:400 11px/14px Mukta,sans-serif;color:#4B5468;text-align:center">{s}</span></a>'
        for k, t, s, href in CATS)
    body = f"""<div class="ph" style="height:2140px">
{appbar()}
<div style="padding:12px 14px 0"><a href="#" style="display:flex;align-items:center;gap:10px;height:48px;padding:0 14px;border:1px solid #D5D2C8;border-radius:12px;color:#4B5468;text-decoration:none;font:400 15px/20px Mukta,sans-serif">{ic('search', 20)}सामान खोजें — सोफ़ा, RO, कंप्यूटर…</a></div>
<section style="margin:14px 14px 0;border-radius:20px;overflow:hidden;background:#0F1E3D;color:#F4EAD2;position:relative">
{slot('आपके शीशम/सागवान फर्नीचर का बड़ा फोटो यहाँ', '16 / 10', 'background:#3B1D14;color:#E2C27A;border-bottom:2px solid #C9A24A')}
<div style="padding:16px 16px 18px">
<div class="eb" style="color:#E2C27A">Vande Bharat Enterprises · Jalipa Cantt</div>
<h1 style="margin:6px 0 0;font:400 25px/34px 'Tiro Devanagari Hindi',serif;color:#FFFFFF">विरासत की कारीगरी, भरोसे की आपूर्ति।</h1>
<p style="margin:6px 0 12px;font:400 15px/22px Mukta,sans-serif;color:#D9CDB0">मेस, ऑफिस और बैरक का हर सामान एक जगह। सागवान-शीशम फर्नीचर, RO प्लांट और कूलर हम ख़ुद बनाते हैं।</p>
<div style="display:flex;gap:8px"><a class="btn" href="S3-Category.dc.html" style="background:#C9A24A;border-color:#C9A24A;color:#0F1E3D;flex:1">सामान देखें</a><a class="btn gh" href="https://wa.me/91{WA}" style="background:transparent;color:#F4EAD2;border-color:#6F5A2A">{ic('wa', 20)}पूछें</a></div>
</div></section>
<div style="padding:22px 14px 0;display:flex;align-items:baseline;justify-content:space-between"><h2 class="sec">श्रेणियाँ</h2><a href="#" style="font:600 13px/18px Mukta,sans-serif;color:#8A6A1F;min-height:44px;display:flex;align-items:center">सब देखें</a></div>
<div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;padding:4px 14px 0">{tiles}</div>
<section style="margin:22px 14px 0;padding:16px;border-radius:20px;background:#F7F5F0;border:1px solid #E9DFC4">
<div style="display:flex;align-items:center;gap:8px"><span class="chip oem">हम बनाते हैं (OEM)</span></div>
<h2 style="margin:10px 0 4px;font:400 21px/30px 'Tiro Devanagari Hindi',serif">अपनी वर्कशॉप, अपना काम</h2>
<p class="mut" style="margin:0 0 12px;font:400 14px/21px Mukta,sans-serif">पीतल-जड़ाई, जाली और नक्काशी वाला फर्नीचर, RO प्लांट और डेज़र्ट कूलर — नाप और लकड़ी आप चुनिए।</p>
<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px">
<a class="card" href="S3-Furniture.dc.html">{slot('फर्नीचर फोटो', '1 / 1')}<div style="padding:8px 10px;font:700 14px/19px Mukta,sans-serif">फर्नीचर बनवाइए ›</div></a>
<a class="card" href="S3-Item.dc.html">{slot('RO प्लांट फोटो', '1 / 1')}<div style="padding:8px 10px;font:700 14px/19px Mukta,sans-serif">RO वॉटर प्लांट ›</div></a>
</div></section>
<section style="margin:16px 14px 0;border:1px solid #E4E1D8;border-top:3px solid #2456A6;border-radius:20px;overflow:hidden">
<div style="display:flex;align-items:center;gap:10px;padding:12px 14px"><img src="{I('afi-logo')}" alt="Ambala Frost Industries लोगो" style="height:34px"><div><div style="font:800 15px/20px Mukta,sans-serif">मेस, कुक-हाउस और बेकरी मशीनें</div><div class="mut" style="font:400 12px/16px Mukta,sans-serif">Ambala Frost Industries — हमारी सहयोगी कंपनी</div></div></div>
<a href="AFI-Mobile-Rice.dc.html" style="display:flex;align-items:center;gap:12px;padding:0 14px 14px;text-decoration:none;color:#141B2D"><img src="{I('rice-60')}" alt="Rice Cooking Machine" style="width:96px;height:96px;object-fit:contain;border:1px solid #E4E1D8;border-radius:12px;background:#FFFFFF"><div><div style="font:700 15px/20px Mukta,sans-serif">Rice Cooking Machine</div><div class="mut" style="font:400 13px/18px Mukta,sans-serif">10 से 60 kg · गैस या बिजली</div><div style="margin-top:6px;font:600 13px/18px Mukta,sans-serif;color:#8A6A1F">पूरा हिस्सा देखें ›</div></div></a>
</section>
<section style="margin:16px 14px 0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;text-align:center">
<div style="padding:12px 6px;border:1px solid #E4E1D8;border-radius:14px"><div style="color:#2E7D5B;display:flex;justify-content:center">{ic('check', 22, 'currentColor', 2.2)}</div><div style="font:700 13px/17px Mukta,sans-serif;margin-top:4px">GeM पर उपलब्ध</div></div>
<div style="padding:12px 6px;border:1px solid #E4E1D8;border-radius:14px"><div style="color:#0F1E3D;display:flex;justify-content:center">{ic('list', 22)}</div><div style="font:700 13px/17px Mukta,sans-serif;margin-top:4px">भाव कोटेशन पर</div></div>
<div style="padding:12px 6px;border:1px solid #E4E1D8;border-radius:14px"><div style="color:#0F1E3D;display:flex;justify-content:center">{ic('wa', 22)}</div><div style="font:700 13px/17px Mukta,sans-serif;margin-top:4px">WhatsApp पर बात</div></div>
</section>
<footer style="margin-top:22px;background:#0F1E3D;color:#D9CDB0;padding:18px 16px 90px;font:400 13px/20px Mukta,sans-serif">
<div style="display:flex;align-items:center;gap:10px"><img src="{I('vbe-tile')}" alt="" style="width:40px;height:34px"><div><div style="font:700 13px/18px Cinzel,serif;letter-spacing:.14em;color:#E2C27A">VANDE BHARAT ENTERPRISES</div><div>वंदे भारत एंटरप्राइजेज · जालीपा कैंट, बाड़मेर</div></div></div>
<div style="margin-top:10px;color:#F4EAD2">WhatsApp / कॉल: <b>{WA}</b></div>
<div>साथ की फर्म: Shree Hinglaj Infratech · Best Choice Traders · Bright India Enterprises · Ujjwal Bharat Infratech</div>
</footer>
{tabbar('home')}
</div>"""
    return wrap('VBE होम (फ़ोन)', 360, 2140, body)


# ---------- 2. श्रेणी ----------
def category():
    items = [('शीशम सोफ़ा सेट', 'पीतल-जड़ाई, 3+1+1', 'Officer\'s Mess'), ('सागवान पलंग', 'नक्काशी वाला सिरहाना', 'ऑफिस गेस्ट रूम'),
             ('डाइनिंग सेट 6 कुर्सी', 'शीशम, जाली की पीठ', 'Officer\'s Mess'), ('दीवान', 'ब्रास स्टड, गद्दी सहित', 'JCO Mess'),
             ('कॉफ़ी टेबल / चौकी', 'जाली और पीतल', 'ऑफिस'), ('अलमारी / बार यूनिट', 'सागवान, शीशे के दरवाज़े', 'Officer\'s Mess')]
    cards = ''.join(f"""<a class="card" href="S3-Furniture.dc.html">{slot(n + ' का फोटो', '1 / 1')}
<div style="padding:8px 10px 10px"><div style="font:700 14px/19px Mukta,sans-serif">{n}</div><div class="mut" style="font:400 12px/16px Mukta,sans-serif">{s}</div>
<div style="display:flex;flex-wrap:wrap;gap:4px;margin-top:6px"><span class="chip oem" style="height:24px;font-size:11px;padding:0 8px">OEM</span><span class="chip" style="height:24px;font-size:11px;padding:0 8px">{u}</span></div></div></a>""" for n, s, u in items)
    chips = ''.join(f'<span class="chip" style="{"background:#0F1E3D;border-color:#0F1E3D;color:#FFFFFF" if i == 0 else ""}">{t}</span>' for i, t in enumerate(['सब 42', 'सोफ़ा', 'पलंग', 'डाइनिंग', 'दीवान', 'कुर्सी', 'अलमारी']))
    body = f"""<div class="ph" style="height:1380px">
{appbar(back='S3-Home.dc.html', title='हेरिटेज फर्नीचर')}
<div style="padding:14px 14px 0">
<div class="eb">Heritage Furniture · Sagwan &amp; Sheesham</div>
<h1 class="h1">Heritage Furniture</h1>
<p class="hi">सागवान और शीशम का हेरिटेज फर्नीचर — हमारी अपनी वर्कशॉप</p>
<div style="display:flex;flex-wrap:wrap;gap:6px;margin-top:8px"><span class="chip oem">हम बनाते हैं (OEM)</span><span class="chip gem">✓ GeM पर उपलब्ध</span></div>
</div>
<div style="display:flex;gap:8px;padding:12px 14px;overflow:hidden">{chips}</div>
<div style="display:flex;gap:8px;padding:0 14px 12px"><button class="btn gh" type="button" style="flex:1;min-height:44px;font-size:14px">कहाँ काम आता है ▾</button><button class="btn gh" type="button" style="flex:1;min-height:44px;font-size:14px">लकड़ी ▾</button></div>
<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;padding:0 14px">{cards}</div>
<a href="S3-Furniture.dc.html" style="display:block;margin:14px 14px 0;padding:14px 16px;border-radius:16px;background:#F6EDD6;border:1px solid #C9A24A;text-decoration:none;color:#141B2D"><div style="font:800 15px/20px Mukta,sans-serif">अपने नाप का बनवाइए ›</div><div class="mut" style="font:400 13px/18px Mukta,sans-serif">लकड़ी, फ़िनिश, पीतल का काम और नाप चुनें — कोटेशन WhatsApp पर</div></a>
{tabbar('grid')}
</div>"""
    return wrap('VBE श्रेणी — हेरिटेज फर्नीचर (फ़ोन)', 360, 1380, body)


# ---------- 3. सामान-पेज (RO प्लांट, नमूना आँकड़े) ----------
def item():
    logic = """state = { cap: 1 };
renderVals() {
const caps = ['25 LPH', '50 LPH', '100 LPH', '250 LPH', '500 LPH'];
const use = ['छोटी यूनिट / ऑफिस', 'JCO Mess', 'Officer\\'s Mess', 'Cook House', 'बैरक (पूरी)'];
const c = this.state.cap ?? 1;
return {
caps: caps.map((t, i) => ({ t, cls: i === c ? 'opt on' : 'opt', pick: () => this.setState({ cap: i }) })),
capName: caps[c], useFor: use[c]
};
}"""
    body = f"""<div class="ph" style="height:1360px">
{appbar(back='S3-Home.dc.html', title='RO वॉटर प्लांट')}
<div style="position:relative">{slot('RO प्लांट का बड़ा फोटो (सफ़ेद पृष्ठभूमि)', '1 / 1', 'background:#FFFFFF;border-bottom:1px solid #E4E1D8')}
<div style="position:absolute;right:12px;bottom:10px;display:flex;align-items:center;gap:5px;color:#0F1E3D;opacity:.45"><img src="{I('vbe-mark')}" alt="" style="width:24px;height:20px"><span style="font:700 10px/1 Cinzel,serif;letter-spacing:.2em">VBE</span></div></div>
<div style="display:flex;gap:8px;padding:10px 14px 0">{''.join(f'<div style="width:60px;flex:none">{slot(str(i), "1 / 1", "border-radius:10px;border:" + ("2px solid #0F1E3D" if i == 1 else "1px solid #E4E1D8"))}</div>' for i in range(1, 6))}</div>
<div style="padding:14px 14px 0;display:flex;flex-direction:column;gap:12px">
<div><div class="eb">RO Plant · VBE OEM</div><h1 class="h1">RO Water Plant</h1><p class="hi">आरओ वॉटर प्लांट — स्टेनलेस फ़्रेम</p></div>
<div style="display:flex;flex-wrap:wrap;gap:6px"><span class="chip oem">हम बनाते हैं (OEM)</span><span class="chip gem">✓ GeM पर उपलब्ध</span></div>
<div style="border:1px solid #E4E1D8;border-radius:20px;padding:14px;display:flex;flex-direction:column;gap:10px">
<p class="sec">क्षमता चुनें</p>
<div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px"><sc-for list="{{{{caps}}}}" as="c" hint-placeholder-count="5"><button type="button" class="{{{{c.cls}}}}" onClick="{{{{c.pick}}}}">{{{{c.t}}}}</button></sc-for></div>
<div style="background:#F7F5F0;border-radius:12px;padding:10px 12px;font:400 14px/21px Mukta,sans-serif"><span class="mut">चुना:</span> <b>{{{{capName}}}}</b> · <span class="mut">ठीक रहेगा:</span> <b>{{{{useFor}}}}</b></div>
</div>
<div><p class="sec" style="margin-bottom:8px">कहाँ काम आता है</p><div style="display:flex;flex-wrap:wrap;gap:6px"><span class="chip">Officer's Mess</span><span class="chip">JCO Mess</span><span class="chip">Cook House</span><span class="chip">बैरक</span><span class="chip">ऑफिस</span></div></div>
<div><p class="sec" style="margin-bottom:8px">खास बातें</p>
<ul style="margin:0;padding:0 0 0 18px;font:400 15px/23px Mukta,sans-serif"><li>[मेम्ब्रेन/फ़िल्टर का ब्योरा — विक्रम जी देंगे]</li><li>[टंकी की क्षमता]</li><li>[बिजली की ज़रूरत]</li><li>लगाने और चालू करने का काम हमारी टीम का</li></ul>
<p class="mut" style="margin:8px 0 0;font:400 12px/17px Mukta,sans-serif">क्षमता के आँकड़े नमूने के हैं — असली मॉडल-सूची आने पर बदलेंगे।</p></div>
</div>
<div style="position:absolute;left:0;right:0;bottom:0;padding:10px 14px 14px;background:#FFFFFF;border-top:1px solid #E4E1D8;box-shadow:0 -8px 24px rgba(15,30,61,0.08);display:flex;gap:10px">
<a class="btn gh" href="https://wa.me/91{WA}" aria-label="WhatsApp पर पूछें" style="width:52px;padding:0;flex:none">{ic('wa')}</a>
<a class="btn" href="S3-Quote.dc.html" style="flex:1">कोटेशन में जोड़ें · {{{{capName}}}}</a></div>
</div>"""
    return wrap('VBE सामान-पेज — RO प्लांट (फ़ोन)', 360, 1360, body, logic)


# ---------- 4. कंप्यूटर कॉन्फ़िगरेटर ----------
def computer():
    logic = """state = { cpu: 1, ram: 1, ssd: 1, scr: 1, ex: { ups: true, wifi: false, office: false, cam: false } };
renderVals() {
const G = (key, opts) => opts.map((t, i) => ({ t, cls: i === this.state[key] ? 'opt on' : 'opt', pick: () => this.setState({ [key]: i }) }));
const cpu = ['Core i3', 'Core i5', 'Core i7'], ram = ['8 GB', '16 GB', '32 GB'], ssd = ['256 GB', '512 GB', '1 TB'], scr = ['19.5 इंच', '21.5 इंच', '24 इंच'];
const exL = [['ups', 'UPS (600 VA)'], ['wifi', 'Wi-Fi'], ['office', 'MS Office'], ['cam', 'वेबकैम + स्पीकर']];
const ex = this.state.ex;
const extras = exL.map(([k, t]) => ({ t, cls: ex[k] ? 'tick on' : 'tick', mark: ex[k] ? '✓' : '', pick: () => this.setState({ ex: { ...ex, [k]: !ex[k] } }) }));
const chosen = exL.filter(([k]) => ex[k]).map(([, t]) => t);
return {
cpus: G('cpu', cpu), rams: G('ram', ram), ssds: G('ssd', ssd), scrs: G('scr', scr), extras,
summary: cpu[this.state.cpu] + ' · ' + ram[this.state.ram] + ' RAM · ' + ssd[this.state.ssd] + ' SSD · ' + scr[this.state.scr] + (chosen.length ? ' · ' + chosen.join(', ') : '')
};
}"""
    def group(title, var):
        return f'<div><p class="sec" style="margin-bottom:8px">{title}</p><div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px"><sc-for list="{{{{{var}}}}}" as="o" hint-placeholder-count="3"><button type="button" class="{{{{o.cls}}}}" onClick="{{{{o.pick}}}}">{{{{o.t}}}}</button></sc-for></div></div>'
    body = f"""<div class="ph" style="height:1120px">
{appbar(back='S3-Home.dc.html', title='अपना कंप्यूटर बनाइए')}
<div style="padding:14px 14px 0;display:flex;flex-direction:column;gap:16px">
<div><div class="eb">Desktop Computer · Build your own</div><h1 class="h1">Build your Computer</h1><p class="hi">जो चाहिए वो चुनिए, कोटेशन हम भेजेंगे</p></div>
<div style="display:flex;flex-wrap:wrap;gap:6px"><span class="chip">ऑफिस</span><span class="chip">ट्रेनिंग एरिया</span><span class="chip gem">✓ GeM पर उपलब्ध</span></div>
{group('प्रोसेसर', 'cpus')}
{group('RAM', 'rams')}
{group('SSD (स्टोरेज)', 'ssds')}
{group('स्क्रीन', 'scrs')}
<div><p class="sec" style="margin-bottom:8px">साथ में</p><div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px">
<sc-for list="{{{{extras}}}}" as="x" hint-placeholder-count="4"><button type="button" class="{{{{x.cls}}}}" onClick="{{{{x.pick}}}}"><span class="bx">{{{{x.mark}}}}</span>{{{{x.t}}}}</button></sc-for></div></div>
<div style="border-radius:16px;background:#0F1E3D;color:#F4EAD2;padding:14px 16px"><div style="font:600 12px/16px Mukta,sans-serif;color:#E2C27A;letter-spacing:.04em">आपका चुनाव</div><div style="font:600 15px/22px Mukta,sans-serif;margin-top:4px">{{{{summary}}}}</div></div>
</div>
<div style="position:absolute;left:0;right:0;bottom:0;padding:10px 14px 14px;background:#FFFFFF;border-top:1px solid #E4E1D8;box-shadow:0 -8px 24px rgba(15,30,61,0.08);display:flex;gap:10px">
<a class="btn gh" href="https://wa.me/91{WA}" aria-label="WhatsApp पर पूछें" style="width:52px;padding:0;flex:none">{ic('wa')}</a>
<a class="btn" href="S3-Quote.dc.html" style="flex:1">कोटेशन में जोड़ें</a></div>
</div>"""
    return wrap('VBE कंप्यूटर बनाइए (फ़ोन)', 360, 1120, body, logic)


# ---------- 5. फर्नीचर: लकड़ी/फ़िनिश ----------
def furniture():
    logic = """state = { wood: 1, fin: 1, work: { brass: true, jaali: false, carve: true }, size: 1 };
renderVals() {
const woods = [['सागवान (टीक)', '#9A6B3C'], ['शीशम', '#6B3A22']];
const fins = [['प्राकृतिक', '#B98A55'], ['अखरोटी', '#5C2A1E'], ['गहरा महोगनी', '#3E1A14'], ['हल्का हनी', '#C99B5B']];
const workL = [['brass', 'पीतल के बटन / जड़ाई'], ['jaali', 'जाली'], ['carve', 'हाथ की नक्काशी']];
const sizes = ['3+1+1', '3+2', '3+1+1+1'];
const w = this.state.work;
const tone = fins[this.state.fin][1];
return {
woods: woods.map(([t, c], i) => ({ t, cls: i === this.state.wood ? 'opt on' : 'opt', pick: () => this.setState({ wood: i }) })),
fins: fins.map(([t, c], i) => ({ t, sw: 'width:44px;height:44px;border-radius:22px;background:' + c + ';border:3px solid ' + (i === this.state.fin ? '#C9A24A' : '#FFFFFF') + ';box-shadow:0 0 0 1px #D5D2C8', lbl: i === this.state.fin ? 'font:800 12px/16px Mukta,sans-serif;color:#0F1E3D' : 'font:400 12px/16px Mukta,sans-serif;color:#4B5468', pick: () => this.setState({ fin: i }) })),
works: workL.map(([k, t]) => ({ t, cls: w[k] ? 'tick on' : 'tick', mark: w[k] ? '✓' : '', pick: () => this.setState({ work: { ...w, [k]: !w[k] } }) })),
sizes: sizes.map((t, i) => ({ t, cls: i === this.state.size ? 'opt on' : 'opt', pick: () => this.setState({ size: i }) })),
tone,
summary: 'सोफ़ा सेट ' + sizes[this.state.size] + ' · ' + woods[this.state.wood][0] + ' · ' + fins[this.state.fin][0] + ' फ़िनिश' + (workL.filter(([k]) => w[k]).length ? ' · ' + workL.filter(([k]) => w[k]).map(([, t]) => t).join(', ') : '')
};
}"""
    body = f"""<div class="ph" style="height:1300px">
{appbar(back='S3-Category.dc.html', title='फर्नीचर बनवाइए')}
<div style="position:relative;height:220px;background:#3B1D14;border-bottom:2px solid #C9A24A;display:flex;align-items:center;justify-content:center">
<svg viewBox="0 0 240 150" width="250" height="156" role="img" aria-label="चुनी फ़िनिश में सोफ़े का चित्र"><path d="M30 78h180v40H30zM40 78V46q0-16 18-16h124q18 0 18 16v32" fill="{{{{tone}}}}" stroke="#E2C27A" stroke-width="2.5"/><path d="M16 74q14-6 22 8v36H16zM224 74q-14-6-22 8v36h22z" fill="{{{{tone}}}}" stroke="#E2C27A" stroke-width="2.5"/><path d="M36 118v14M204 118v14" stroke="#E2C27A" stroke-width="4"/><circle cx="120" cy="52" r="6" fill="#C9A24A"/><circle cx="80" cy="52" r="3" fill="#C9A24A"/><circle cx="160" cy="52" r="3" fill="#C9A24A"/></svg>
<span style="position:absolute;right:12px;bottom:10px;font:700 10px/1 Cinzel,serif;letter-spacing:.2em;color:#C9A24A;opacity:.75">VBE</span></div>
<div style="padding:14px 14px 0;display:flex;flex-direction:column;gap:16px">
<div><div class="eb">Sofa Set · Made to order</div><h1 class="h1">Heritage Sofa Set</h1><p class="hi">लकड़ी, फ़िनिश और काम आप चुनिए</p></div>
<div style="display:flex;flex-wrap:wrap;gap:6px"><span class="chip oem">हम बनाते हैं (OEM)</span><span class="chip">Officer's Mess</span><span class="chip">ऑफिस</span></div>
<div><p class="sec" style="margin-bottom:8px">लकड़ी</p><div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px"><sc-for list="{{{{woods}}}}" as="o" hint-placeholder-count="2"><button type="button" class="{{{{o.cls}}}}" onClick="{{{{o.pick}}}}">{{{{o.t}}}}</button></sc-for></div></div>
<div><p class="sec" style="margin-bottom:8px">फ़िनिश (रंग)</p><div style="display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:6px"><sc-for list="{{{{fins}}}}" as="f" hint-placeholder-count="4"><button type="button" onClick="{{{{f.pick}}}}" style="display:flex;flex-direction:column;align-items:center;gap:6px;background:transparent;border:0;padding:4px 0;cursor:pointer"><span style="{{{{f.sw}}}}"></span><span style="{{{{f.lbl}}}}">{{{{f.t}}}}</span></button></sc-for></div></div>
<div><p class="sec" style="margin-bottom:8px">कारीगरी</p><div style="display:flex;flex-direction:column;gap:8px"><sc-for list="{{{{works}}}}" as="x" hint-placeholder-count="3"><button type="button" class="{{{{x.cls}}}}" onClick="{{{{x.pick}}}}"><span class="bx">{{{{x.mark}}}}</span>{{{{x.t}}}}</button></sc-for></div></div>
<div><p class="sec" style="margin-bottom:8px">सेट</p><div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px"><sc-for list="{{{{sizes}}}}" as="o" hint-placeholder-count="3"><button type="button" class="{{{{o.cls}}}}" onClick="{{{{o.pick}}}}">{{{{o.t}}}}</button></sc-for></div></div>
<div style="border-radius:16px;background:#F6EDD6;border:1px solid #C9A24A;padding:14px 16px"><div style="font:600 12px/16px Mukta,sans-serif;color:#8A6A1F">आपका चुनाव</div><div style="font:600 15px/22px Mukta,sans-serif;margin-top:4px">{{{{summary}}}}</div></div>
</div>
<div style="position:absolute;left:0;right:0;bottom:0;padding:10px 14px 14px;background:#FFFFFF;border-top:1px solid #E4E1D8;box-shadow:0 -8px 24px rgba(15,30,61,0.08);display:flex;gap:10px">
<a class="btn gh" href="https://wa.me/91{WA}" aria-label="WhatsApp पर पूछें" style="width:52px;padding:0;flex:none">{ic('wa')}</a>
<a class="btn" href="S3-Quote.dc.html" style="flex:1">कोटेशन में जोड़ें</a></div>
</div>"""
    return wrap('VBE फर्नीचर बनवाइए (फ़ोन)', 360, 1300, body, logic)


# ---------- 6. कोटेशन सूची ----------
def quote():
    logic = """state = { q: [1, 2, 6] };
renderVals() {
const L = [['RO Water Plant', '100 LPH', 'drop'], ['Heritage Sofa Set', 'शीशम · अखरोटी · 3+1+1 · पीतल, नक्काशी', 'sofa'], ['Nozzle Set 24 Pc', 'Ambala Frost (सहयोगी)', 'pot']];
const q = this.state.q;
const rows = L.map(([n, d], i) => ({ n, d, q: q[i], minus: () => this.setState({ q: q.map((v, j) => j === i ? Math.max(1, v - 1) : v) }), plus: () => this.setState({ q: q.map((v, j) => j === i ? v + 1 : v) }) }));
return { rows, total: q.reduce((a, b) => a + b, 0) };
}"""
    body = f"""<div class="ph" style="height:1100px">
{appbar(count=3, back='S3-Home.dc.html', title='कोटेशन सूची')}
<div style="padding:14px 14px 0;display:flex;flex-direction:column;gap:14px">
<div><h1 style="margin:0;font:400 24px/32px 'Tiro Devanagari Hindi',serif;color:#0F1E3D">आपकी कोटेशन सूची</h1><p class="mut" style="margin:2px 0 0;font:400 14px/20px Mukta,sans-serif">3 सामान · कुल {{{{total}}}} नग · भाव हम WhatsApp पर भेजेंगे</p></div>
<div style="display:flex;flex-direction:column;gap:10px">
<sc-for list="{{{{rows}}}}" as="r" hint-placeholder-count="3">
<div style="display:flex;gap:12px;padding:12px;border:1px solid #E4E1D8;border-radius:16px;align-items:center">
<div style="width:56px;height:56px;border-radius:12px;background:#F7F5F0;border:1px solid #E9DFC4;flex:none"></div>
<div style="flex:1;min-width:0"><div style="font:700 15px/20px Mukta,sans-serif">{{{{r.n}}}}</div><div class="mut" style="font:400 12.5px/17px Mukta,sans-serif">{{{{r.d}}}}</div>
<div style="display:flex;align-items:center;gap:6px;margin-top:6px"><button type="button" aria-label="एक कम" onClick="{{{{r.minus}}}}" style="width:44px;height:36px;border-radius:10px;border:1px solid #D5D2C8;background:#FFFFFF;font:700 18px/1 Mukta,sans-serif;color:#0F1E3D">−</button><span style="min-width:28px;text-align:center;font:800 16px/1 Mukta,sans-serif">{{{{r.q}}}}</span><button type="button" aria-label="एक ज़्यादा" onClick="{{{{r.plus}}}}" style="width:44px;height:36px;border-radius:10px;border:1px solid #D5D2C8;background:#FFFFFF;font:700 18px/1 Mukta,sans-serif;color:#0F1E3D">+</button></div></div>
</div>
</sc-for>
</div>
<div style="display:flex;flex-direction:column;gap:12px;padding:14px;border-radius:16px;background:#F7F5F0">
<p class="sec">आपकी जानकारी</p>
<label class="fld">नाम<input type="text" placeholder="आपका नाम"></label>
<label class="fld">मोबाइल<input type="tel" placeholder="10 अंक"></label>
<label class="fld">संस्था / विभाग<input type="text" placeholder="जैसे: मेस, ऑफिस, स्कूल"></label>
<label class="fld">कब तक चाहिए, कोई बात<textarea rows="2" placeholder="नाप, रंग या कोई ख़ास बात"></textarea></label>
</div>
<p class="mut" style="margin:0;font:400 12.5px/18px Mukta,sans-serif">"भेजें" दबाने पर पूरी सूची WhatsApp पर {WA} को जाएगी। आपका नंबर कहीं और नहीं दिखेगा।</p>
</div>
<div style="position:absolute;left:0;right:0;bottom:0;padding:10px 14px 14px;background:#FFFFFF;border-top:1px solid #E4E1D8;box-shadow:0 -8px 24px rgba(15,30,61,0.08)">
<a class="btn" href="https://wa.me/91{WA}" style="background:#C9A24A;border-color:#C9A24A;color:#0F1E3D">{ic('wa')}कोटेशन माँगें — WhatsApp पर भेजें</a></div>
</div>"""
    return wrap('VBE कोटेशन सूची (फ़ोन)', 360, 1100, body, logic)


# ---------- 7. डेस्कटॉप होम ----------
def desktop():
    tiles = ''.join(
        f'<a href="#" style="display:flex;align-items:center;gap:12px;padding:14px;border:1px solid #E4E1D8;border-radius:16px;background:#FFFFFF;text-decoration:none;color:#141B2D">'
        f'<span style="width:48px;height:48px;border-radius:24px;background:#F7F5F0;border:1px solid #E9DFC4;display:flex;align-items:center;justify-content:center;color:#0F1E3D;flex:none">{ic(k, 24)}</span>'
        f'<span><span style="display:block;font:700 15px/20px Mukta,sans-serif">{t}</span><span style="display:block;font:400 12.5px/17px Mukta,sans-serif;color:#4B5468">{s}</span></span></a>'
        for k, t, s, href in CATS)
    body = f"""<div style="box-sizing:border-box;width:100%;background:#FFFFFF;color:#141B2D;font-family:Mukta,sans-serif">
<header style="background:#0F1E3D;border-bottom:3px solid #C9A24A">
<div style="max-width:1200px;margin:0 auto;padding:12px 24px;display:flex;flex-wrap:wrap;align-items:center;gap:16px">
<img src="{I('vbe-tile')}" alt="VBE लोगो" style="width:52px;height:44px">
<div><div style="font:700 16px/20px Cinzel,serif;letter-spacing:.16em;color:#E2C27A">VANDE BHARAT ENTERPRISES</div><div style="font:400 13px/18px Mukta,sans-serif;color:#C8BFA6">वंदे भारत एंटरप्राइजेज · जालीपा कैंट, बाड़मेर</div></div>
<a href="#" style="flex:1 1 320px;display:flex;align-items:center;gap:10px;height:46px;padding:0 16px;border-radius:12px;background:#FFFFFF;color:#4B5468;text-decoration:none;font:400 15px/20px Mukta,sans-serif;min-width:240px">{ic('search', 20)}सामान खोजें — सोफ़ा, RO, कंप्यूटर…</a>
<a href="S3-Quote.dc.html" style="display:flex;align-items:center;gap:8px;min-height:46px;padding:0 16px;border-radius:12px;border:1px solid #6F5A2A;color:#F4EAD2;text-decoration:none;font:600 15px/20px Mukta,sans-serif">{ic('list', 20)}कोटेशन सूची (2)</a>
<a href="https://wa.me/91{WA}" style="display:flex;align-items:center;gap:8px;min-height:46px;padding:0 16px;border-radius:12px;background:#C9A24A;color:#0F1E3D;text-decoration:none;font:700 15px/20px Mukta,sans-serif">{ic('wa', 20)}{WA}</a>
</div></header>
<main style="max-width:1200px;margin:0 auto;padding:28px 24px 48px;display:flex;flex-direction:column;gap:40px">
<section style="display:flex;flex-wrap:wrap;gap:24px;align-items:stretch">
<div style="flex:1 1 420px;min-width:0;border-radius:24px;background:#0F1E3D;color:#F4EAD2;padding:40px;display:flex;flex-direction:column;justify-content:center;gap:14px">
<div class="eb" style="color:#E2C27A">Heritage craft · Trusted supply</div>
<h1 style="margin:0;font:400 40px/54px 'Tiro Devanagari Hindi',serif;color:#FFFFFF">विरासत की कारीगरी,<br>भरोसे की आपूर्ति।</h1>
<p style="margin:0;font:400 17px/27px Mukta,sans-serif;color:#D9CDB0;max-width:520px">मेस, ऑफिस, बैरक और ट्रेनिंग का हर सामान एक जगह। सागवान-शीशम का हेरिटेज फर्नीचर, RO प्लांट और डेज़र्ट कूलर हम ख़ुद बनाते हैं।</p>
<div style="display:flex;flex-wrap:wrap;gap:10px"><a class="btn" href="S3-Category.dc.html" style="background:#C9A24A;border-color:#C9A24A;color:#0F1E3D;padding:0 24px">सामान देखें</a><a class="btn" href="S3-Furniture.dc.html" style="background:transparent;border-color:#6F5A2A;color:#F4EAD2;padding:0 24px">फर्नीचर बनवाइए</a></div>
</div>
<div style="flex:1 1 420px;min-width:0;border-radius:24px;overflow:hidden;border:2px solid #C9A24A;min-height:380px;position:relative">{slot('आपके हेरिटेज फर्नीचर का बड़ा फोटो', '4 / 3', 'position:absolute;inset:0;width:auto;aspect-ratio:auto;background:#3B1D14;color:#E2C27A')}</div>
</section>
<section><div style="display:flex;align-items:baseline;justify-content:space-between;margin-bottom:14px"><h2 style="margin:0;font:700 26px/32px Cinzel,serif;color:#0F1E3D">Categories <span style="font:400 20px/28px 'Tiro Devanagari Hindi',serif;color:#141B2D">· श्रेणियाँ</span></h2><a href="#" style="font:600 14px/20px Mukta,sans-serif;color:#8A6A1F">सब देखें ›</a></div>
<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:12px">{tiles}</div></section>
<section style="display:grid;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));gap:20px">
<div style="border-radius:24px;background:#F7F5F0;border:1px solid #E9DFC4;padding:28px;display:flex;flex-direction:column;gap:10px"><span class="chip oem" style="align-self:flex-start">हम बनाते हैं (OEM)</span><h2 style="margin:0;font:400 26px/36px 'Tiro Devanagari Hindi',serif">अपनी वर्कशॉप, अपना काम</h2><p class="mut" style="margin:0;font:400 16px/25px Mukta,sans-serif">पीतल-जड़ाई, जाली और नक्काशी वाला फर्नीचर, RO प्लांट और डेज़र्ट कूलर — नाप, लकड़ी और फ़िनिश आप चुनिए।</p>
<div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin-top:6px">{slot('सोफ़ा', '1 / 1', 'border-radius:14px')}{slot('RO प्लांट', '1 / 1', 'border-radius:14px')}{slot('कूलर', '1 / 1', 'border-radius:14px')}</div></div>
<div style="border-radius:24px;border:1px solid #E4E1D8;border-top:4px solid #2456A6;padding:28px;display:flex;flex-direction:column;gap:12px"><div style="display:flex;align-items:center;gap:14px"><img src="{I('afi-logo')}" alt="Ambala Frost Industries लोगो" style="height:52px"><div><div style="font:800 18px/24px Mukta,sans-serif">मेस, कुक-हाउस और बेकरी मशीनें</div><div class="mut" style="font:400 13px/18px Mukta,sans-serif">Ambala Frost Industries — हमारी सहयोगी कंपनी</div></div></div>
<a href="AFI-Mobile-Rice.dc.html" style="display:flex;align-items:center;gap:16px;text-decoration:none;color:#141B2D"><img src="{I('rice-60')}" alt="Rice Cooking Machine" style="width:150px;height:150px;object-fit:contain;border:1px solid #E4E1D8;border-radius:16px"><div><div style="font:700 18px/24px Mukta,sans-serif">Rice Cooking Machine</div><div class="mut" style="font:400 14px/20px Mukta,sans-serif">10, 20, 30, 60 kg · गैस या बिजली</div><div style="margin-top:8px;display:flex;gap:6px;flex-wrap:wrap"><span class="chip">Cook House</span><span class="chip">Field Area</span></div></div></a>
<p class="mut" style="margin:0;font:400 12px/17px Mukta,sans-serif">AFI के अनुसार: An ISO 9001-2015 Certified Company · Army Approved Company</p></div>
</section>
</main>
<footer style="background:#0F1E3D;color:#D9CDB0;border-top:3px solid #C9A24A"><div style="max-width:1200px;margin:0 auto;padding:28px 24px;display:flex;flex-wrap:wrap;gap:24px;justify-content:space-between;font:400 14px/22px Mukta,sans-serif">
<div><div style="font:700 15px/20px Cinzel,serif;letter-spacing:.16em;color:#E2C27A">VANDE BHARAT ENTERPRISES</div><div>वंदे भारत एंटरप्राइजेज · जालीपा कैंट, बाड़मेर, राजस्थान</div></div>
<div>WhatsApp / कॉल: <b style="color:#F4EAD2">{WA}</b><br>भाव कोटेशन पर · ✓ GeM पर उपलब्ध</div>
<div style="max-width:380px">साथ की फर्म: Shree Hinglaj Infratech · Best Choice Traders · Bright India Enterprises · Ujjwal Bharat Infratech</div></div></footer>
</div>"""
    return wrap('VBE होम (डेस्कटॉप)', 1280, 1500, body)


for fn, fnc in [('S3-Home', home), ('S3-Category', category), ('S3-Item', item), ('S3-Computer', computer), ('S3-Furniture', furniture), ('S3-Quote', quote), ('S3-Home-Desktop', desktop)]:
    open(os.path.join(OUT, fn + '.dc.html'), 'w').write(fnc())
print('ok')

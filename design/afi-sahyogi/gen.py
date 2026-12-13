#!/usr/bin/env python3
"""AFI सहयोगी-हिस्सा: A4 (PDF + कैनवास) और मोबाइल (कैनवास) नमूना पेज बनाता है।"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
B = json.load(open(os.path.join(HERE, 'blobs.json')))
CROPS = '/home/user/afi-crops/'
FONTS = '/home/user/fonts/'
MODE = sys.argv[1] if len(sys.argv) > 1 else 'pdf'


def img(name):
    if MODE == 'pdf':
        ext = '.svg' if name.startswith('vbe-') else '.jpg'
        fn = {'vbe-tile': 'vbe-jharokha-navy-tile.svg', 'vbe-mark': 'vbe-jharokha-mark.svg'}.get(name, name + ext)
        return 'file://' + CROPS + fn
    return '/_blob/' + B[name]


PHONE = "9509553600"

CSS_A4 = """
.pg{width:794px;height:1123px;box-sizing:border-box;position:relative;background:#FFFFFF;color:#141B2D;font-family:Mukta,sans-serif;display:flex;flex-direction:column;overflow:hidden}
.hd{height:58px;background:#0F1E3D;display:flex;align-items:center;gap:12px;padding:0 36px;border-bottom:3px solid #C9A24A}
.hd img{width:40px;height:34px}.hd .nm{font:700 13px/1 Cinzel,serif;letter-spacing:.2em;color:#E2C27A}.hd .hi{font:400 14px/1 'Tiro Devanagari Hindi',serif;color:#F4EAD2;margin-left:auto}
.pt{display:flex;align-items:center;gap:14px;margin:14px 36px 0;padding:10px 14px;border:1px solid #E4E1D8;border-top:3px solid #2456A6;border-radius:12px}
.pt img{height:46px}.pt b{display:block;font:800 15px/20px Mukta,sans-serif}.pt small{display:block;font:400 11px/15px Mukta,sans-serif;color:#4B5468}
.gem{margin-left:auto;flex:none;display:inline-flex;align-items:center;gap:5px;height:24px;box-sizing:border-box;padding:0 12px;border-radius:999px;background:#E6F3EC;color:#2E7D5B;font:600 12px/16px Mukta,sans-serif}
.bd{padding:0 36px;flex:1 1 auto}.bd>*+*{margin-top:10px}
.eb{font:500 11px/14px Cinzel,serif;letter-spacing:.18em;color:#8A6A1F;margin:14px 0 0}
.t1{font:700 30px/34px Cinzel,serif;margin:2px 0 0;color:#0F1E3D}.t1s{font:600 14px/18px Mukta,sans-serif;letter-spacing:.06em;color:#4B5468;margin:2px 0 0}
.th{font:400 18px/26px 'Tiro Devanagari Hindi',serif;margin:2px 0 0}
.chips{display:flex;flex-wrap:wrap;gap:6px;align-items:center}.chip{display:inline-flex;align-items:center;height:24px;box-sizing:border-box;padding:0 11px;border-radius:999px;border:1px solid #E4E1D8;background:#F7F5F0;font:600 12px/16px Mukta,sans-serif}
.ft{height:40px;background:#0F1E3D;color:#F4EAD2;display:flex;align-items:center;gap:10px;padding:0 36px;font:400 12px/1 Mukta,sans-serif}
.ft b{color:#E2C27A;font-weight:600}.ft .pn{margin-left:auto;font:700 11px/1 Cinzel,serif;letter-spacing:.15em;color:#C9A24A}
.lineup{display:flex;align-items:flex-end;justify-content:space-between;gap:12px;padding:12px 20px 0;border-bottom:2px solid #C9A24A;background:#FFFFFF}
.lineup figure{margin:0;display:flex;flex-direction:column;align-items:center;gap:4px}.lineup figcaption{font:800 14px/18px Mukta,sans-serif;color:#0F1E3D;padding-bottom:6px}
.two{display:grid;grid-template-columns:1.25fr 1fr;gap:16px;align-items:start}
.fl{margin:0;padding:0;list-style:none;display:flex;flex-direction:column;gap:4px;font:400 13.5px/19px Mukta,sans-serif}
.fl li{padding-left:16px;position:relative}.fl li:before{content:"";position:absolute;left:2px;top:7px;width:6px;height:6px;border:1.5px solid #C9A24A;transform:rotate(45deg)}
.card{border:1px solid #E4E1D8;border-radius:12px;padding:10px 14px;background:#F7F5F0}
.card h4{margin:0 0 4px;font:800 13px/18px Mukta,sans-serif;color:#0F1E3D}
.tm{width:100%;border-collapse:collapse;font:400 13px/18px Mukta,sans-serif}.tm td{padding:3px 0;border-bottom:1px solid #E4E1D8}.tm td+td{text-align:right;font-weight:600}
.note{font:400 11px/15px Mukta,sans-serif;color:#4B5468;margin:6px 0 0}
.strip{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:8px}
.strip figure{margin:0}.strip img{width:100%;height:76px;object-fit:cover;border-radius:8px;display:block;border:1px solid #E4E1D8}
.strip figcaption{font:400 11px/14px Mukta,sans-serif;color:#4B5468;margin-top:3px}
.h3{font:800 14px/20px Mukta,sans-serif;margin:0;color:#0F1E3D}
.vt{width:100%;border-collapse:collapse;font:400 12.5px/17px Mukta,sans-serif;border:1px solid #E4E1D8}
.vt th{background:#0F1E3D;color:#F4EAD2;font:600 11px/14px Mukta,sans-serif;text-align:left;padding:7px 9px;border-bottom:2px solid #C9A24A}
.vt td{padding:6px 9px;border-top:1px solid #E4E1D8}.vt tr:nth-child(even) td{background:#F7F5F0}.vt td.n{text-align:right;font-variant-numeric:tabular-nums}
.grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;align-items:start}
.tl{border:1px solid #E4E1D8;border-radius:12px;overflow:hidden;background:#FFFFFF;display:flex;flex-direction:column}
.tl .ph{height:132px;display:flex;align-items:center;justify-content:center;padding:6px;box-sizing:border-box}.tl .ph img{max-width:150px;max-height:120px;object-fit:contain}
.tl .tx{padding:6px 10px 8px;border-top:1px solid #E4E1D8;background:#FBFAF6}
.tl b{display:block;font:600 12.5px/16px Mukta,sans-serif}.tl span{display:block;font:400 11.5px/15px Mukta,sans-serif;color:#4B5468}
.ask{display:flex;align-items:center;gap:14px;padding:12px 16px;border-radius:12px;background:#0F1E3D;color:#F4EAD2}
.ask b{font:400 17px/24px 'Tiro Devanagari Hindi',serif;color:#E2C27A}.ask span{font:400 12.5px/18px Mukta,sans-serif}
"""

HEADER = """<div class="hd"><img src="{tile}" alt="VBE लोगो"><span class="nm">VANDE BHARAT ENTERPRISES</span><span class="hi">मेस, कुक-हाउस और बेकरी मशीनें</span></div>"""
PARTNER = """<div class="pt"><img src="{afi}" alt="Ambala Frost Industries लोगो"><div><b>Ambala Frost Industries — हमारी सहयोगी कंपनी</b><small>AFI के अपने कैटलॉग के अनुसार: An ISO 9001-2015 Certified Company · Army Approved Company</small></div><span class="gem">✓ GeM पर उपलब्ध</span></div>"""
FOOTER = """<div class="ft"><span><b>भाव कोटेशन पर</b> · WhatsApp {ph}</span><span>· वंदे भारत एंटरप्राइजेज, जालीपा कैंट, बाड़मेर</span><span class="pn">{pn}</span></div>"""

ROWS = [("4 ट्रे, एक दरवाज़ा", 10, 96, 24, "0.61", "6 kW, 220V (सिंगल फेज़)"),
        ("8 ट्रे, एक दरवाज़ा", 20, 192, 48, "0.62", "9 kW, 380V/220V (थ्री फेज़)"),
        ("12 ट्रे, एक दरवाज़ा", 30, 288, 72, "0.64", "12 kW, 380V (थ्री फेज़)"),
        ("24 ट्रे, दो दरवाज़े", 60, 576, 144, "1.23", "24 kW, 380V (थ्री फेज़)")]

TOOLS = [("t-gloves", "Silver Cotton Gloves", "गर्मी से बचाने वाले दस्ताने"), ("t-piping-bag", "Disposable Piping Bag", "क्रीम भरने की थैली"),
         ("t-cookie-plain", "Cookie Cutter Plain", "गोल कुकी कटर सेट"), ("t-nozzle-set", "Nozzle Set 24 Pc", "सजावट नोज़ल, 24 पीस"),
         ("t-pizza-cutter", "Pizza Dough Cutter", "आटे में छेद करने का रोलर"), ("t-silpat", "Silicon Silpat", "बेकिंग की सिलिकॉन शीट"),
         ("t-cake-smoother", "Cake Smoother", "केक चिकना करने का औज़ार"), ("t-butter-brush", "Butter Brush", "मक्खन/तेल का ब्रश"),
         ("t-kitchen-timer", "Kitchen Timer", "रसोई की घड़ी"), ("t-oven-thermo", "Oven Thermometer", "ओवन का तापमापी"),
         ("t-measuring-spoon", "Measuring Spoon", "नाप के चम्मच"), ("t-cake-box", "Non Stick Cake Box", "केक के साँचे"),
         ("t-digital-thermo", "Digital Thermometer", "डिजिटल तापमापी"), ("t-square-pan", "Non Stick Square Cake Pan", "चौकोर केक पैन"),
         ("t-cake-leveler", "Cake Leveler", "केक की परतें काटने वाला"), ("t-cereal-double", "Cereal Dispenser Double", "दो डिब्बों का डिस्पेंसर")]


def page_rice():
    rows = "".join(f"<tr><td>{a}</td><td class=\"n\">{b}</td><td class=\"n\">{c}</td><td class=\"n\">{d}</td><td class=\"n\">{e}</td><td>{f}</td></tr>" for a, b, c, d, e, f in ROWS)
    return f"""<div class="pg">
{HEADER.format(tile=img('vbe-tile'))}
{PARTNER.format(afi=img('afi-logo'))}
<div class="bd">
<div><p class="eb">Mess · Cook House · Ambala Frost</p>
<h2 class="t1">Rice Cooking Machine</h2><p class="t1s">ENERGY SAVING FOOD STEAMER</p>
<p class="th">चावल पकाने की भाप-मशीन — 10, 20, 30, 60 kg · गैस (LPG) या बिजली</p></div>
<div class="chips"><span class="chip">Officer's Mess</span><span class="chip">JCO Mess</span><span class="chip">Cook House</span><span class="chip">Field Area / फ़ील्ड एरिया</span></div>
<div class="lineup">
<figure><img src="{img('rice-60')}" alt="60 kg मॉडल" style="height:192px"><figcaption>60 kg</figcaption></figure>
<figure><img src="{img('rice-30')}" alt="30 kg मॉडल" style="height:166px"><figcaption>30 kg</figcaption></figure>
<figure><img src="{img('rice-20')}" alt="20 kg मॉडल" style="height:140px"><figcaption>20 kg</figcaption></figure>
<figure><img src="{img('rice-10')}" alt="10 kg मॉडल" style="height:118px"><figcaption>10 kg</figcaption></figure>
</div>
<div class="two">
<div><p class="h3" style="margin-bottom:6px">खूबियाँ</p><ul class="fl">
<li>पूरा स्टेनलेस स्टील का ढाँचा, स्टेनलेस स्टील के हीटिंग एलिमेंट</li>
<li>मज़बूत डोर-लॉक — चलते समय दरवाज़ा नहीं खुलता</li>
<li>गर्मी रोकने वाली परत — कम ईंधन/बिजली में पकाए</li>
<li>पानी अपने-आप भरता है (Automatic Water Inlet)</li>
<li>इडली ट्रे: एक ट्रे में 24 इडली; सब्ज़ी ट्रे भी</li>
<li>इडली ट्रे और सब्ज़ी ट्रे अलग से मिलती हैं</li>
</ul></div>
<div class="card"><h4>पकने का समय</h4>
<table class="tm"><tr><td>10 kg · 4 ट्रे</td><td>25–30 मिनट</td></tr><tr><td>20 kg · 8 ट्रे</td><td>20–25 मिनट</td></tr><tr><td>30 kg · 12 ट्रे</td><td>20–25 मिनट</td></tr><tr><td>60 kg · 24 ट्रे</td><td>20–25 मिनट</td></tr></table>
<p class="note">AFI के अनुसार ऊर्जा की बचत 50% तक।</p></div>
</div>
<div class="strip">
<figure><img src="{img('rice-veg')}" alt=""><figcaption>चावल-सब्ज़ी</figcaption></figure>
<figure><img src="{img('rice-trays')}" alt=""><figcaption>ट्रे वाली बनावट</figcaption></figure>
<figure><img src="{img('rice-tray')}" alt=""><figcaption>तैयार चावल</figcaption></figure>
<figure><img src="{img('tray-veg')}" alt=""><figcaption>सब्ज़ी ट्रे</figcaption></figure>
<figure><img src="{img('tray-idli')}" alt=""><figcaption>इडली ट्रे</figcaption></figure>
</div>
<div><p class="h3" style="margin-bottom:6px">किस्में और नाप (गैस / बिजली दोनों में)</p>
<table class="vt"><thead><tr><th>किस्म</th><th>सूखा चावल (kg)</th><th>इडली (पीस)</th><th>ढोकला</th><th>LPG (m³/घं.)</th><th>बिजली</th></tr></thead><tbody>{rows}</tbody></table>
<p class="note">ब्योरा: Ambala Frost Industries कैटलॉग 2026-27, पेज 7। कोड बाद में (VBE कैटलॉग नंबर)।</p></div>
</div>
{FOOTER.format(ph=PHONE, pn='AFI · 01')}
</div>"""


def page_tools():
    tiles = "".join(f"<div class=\"tl\"><div class=\"ph\"><img src=\"{img(k)}\" alt=\"{en}\"></div><div class=\"tx\"><b>{en}</b><span>{hi}</span></div></div>" for k, en, hi in TOOLS)
    return f"""<div class="pg">
{HEADER.format(tile=img('vbe-tile'))}
<div class="bd">
<div style="display:flex;align-items:flex-end;gap:16px"><div><p class="eb">Bakery &amp; Kitchen Tools · Ambala Frost</p>
<h2 class="t1">Bakery &amp; Kitchen Tools</h2>
<p class="th">बेकरी और रसोई के छोटे औज़ार</p></div>
<img src="{img('afi-logo')}" alt="Ambala Frost Industries लोगो" style="height:44px;margin-left:auto;margin-bottom:6px"></div>
<div class="chips"><span class="chip">Cook House</span><span class="chip">Officer's Mess</span><span class="chip">JCO Mess</span><span class="gem" style="margin-left:0">✓ GeM पर उपलब्ध</span></div>
<div class="grid">{tiles}</div>
<div class="ask"><div><b>सूची भेजिए, कोटेशन हम देंगे</b><br><span>अलग-अलग या पूरा सेट · बाकी 40 से ज़्यादा औज़ार पूरे कैटलॉग में · Ambala Frost Industries (हमारी सहयोगी कंपनी) का माल</span></div></div>
</div>
{FOOTER.format(ph=PHONE, pn='AFI · 02')}
</div>"""


FONTFACE = "".join(
    f"@font-face{{font-family:{fam};font-weight:{w};src:url(file://{FONTS}{fn})}}"
    for fam, w, fn in [("Cinzel", 500, "Cinzel-500.ttf"), ("Cinzel", 700, "Cinzel-700.ttf"), ("Mukta", 400, "Mukta-400.ttf"),
                       ("Mukta", 600, "Mukta-600.ttf"), ("Mukta", 800, "Mukta-800.ttf"), ("'Tiro Devanagari Hindi'", 400, "Tiro-400.ttf")])

def write_pdf():
    html = f"""<!doctype html><html lang="hi"><head><meta charset="utf-8"><title>VBE — AFI सहयोगी हिस्सा (नमूना)</title>
<style>@page{{size:210mm 297mm;margin:0}}body{{margin:0}}{FONTFACE}{CSS_A4}.pg{{page-break-after:always}}.pg:last-child{{page-break-after:auto}}</style></head>
<body>{page_rice()}{page_tools()}</body></html>"""
    open(os.path.join(HERE, 'afi-a4.html'), 'w').write(html)
    from weasyprint import HTML
    HTML(string=html).write_pdf(os.path.join(HERE, 'VBE-AFI-namuna-A4.pdf'))
    print('pdf ok')

def write_dc(outdir):
    GF = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cinzel:wght@500;700&amp;family=Tiro+Devanagari+Hindi&amp;family=Mukta:wght@400;600;800&amp;display=swap">'
    for fn, body, title in [('AFI-A4-Rice.dc.html', page_rice(), 'AFI A4 — Rice Cooking Machine'), ('AFI-A4-Tools.dc.html', page_tools(), 'AFI A4 — छोटे औज़ार')]:
        doc = f"""<!doctype html>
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
body{{margin:0}}
{CSS_A4}
</style>
</helmet>
{body.replace('&', '&amp;').replace('&amp;amp;', '&amp;')}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":794,"height":1123}}}}'>
class Component extends DCLogic {{
renderVals() {{
return {{}};
}}
}}
</script>
</body>
</html>
"""
        open(os.path.join(outdir, fn), 'w').write(doc)
    print('dc ok')


if __name__ == '__main__':
    write_pdf() if MODE == 'pdf' else write_dc(sys.argv[2])

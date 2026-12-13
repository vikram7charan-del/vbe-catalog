#!/usr/bin/env python3
"""AFI सहयोगी-हिस्से के 2 मोबाइल (390px) नमूना पेज — कैनवास artboard।"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
B = json.load(open(os.path.join(HERE, 'blobs.json')))
OUT = sys.argv[1]
sys.argv = [sys.argv[0], 'dc', OUT]
import importlib.util
spec = importlib.util.spec_from_file_location('g', os.path.join(HERE, 'gen.py'))
g = importlib.util.module_from_spec(spec)
spec.loader.exec_module(g)
g.write_dc(OUT)  # A4 के dc भी


def I(n):
    return '/_blob/' + B[n]


GF = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cinzel:wght@500;700&amp;family=Tiro+Devanagari+Hindi&amp;family=Mukta:wght@400;600;800&amp;display=swap">'
CSS = """body{margin:0;background:#FFFFFF}
.ph{width:390px;box-sizing:border-box;position:relative;background:#FFFFFF;color:#141B2D;font-family:Mukta,sans-serif;overflow:hidden}
.bar{height:56px;background:#0F1E3D;border-bottom:2px solid #C9A24A;display:flex;align-items:center;gap:10px;padding:0 8px 0 16px}
.ib{width:44px;height:44px;border:0;background:transparent;color:#F4EAD2;display:flex;align-items:center;justify-content:center;position:relative;padding:0}
.ib svg{width:22px;height:22px}.cnt{position:absolute;top:6px;right:4px;min-width:18px;height:18px;border-radius:9px;background:#C9A24A;color:#0F1E3D;font:800 11px/18px Mukta,sans-serif}
.chip{display:inline-flex;align-items:center;height:30px;padding:0 12px;border-radius:999px;border:1px solid #E4E1D8;background:#F7F5F0;font:600 13px/18px Mukta,sans-serif;color:#141B2D;white-space:nowrap}
.opt{min-height:44px;padding:0 14px;border-radius:12px;border:1px solid #E4E1D8;background:#FFFFFF;font:600 15px/20px Mukta,sans-serif;color:#141B2D}
.opt.on{background:#0F1E3D;border-color:#0F1E3D;color:#FFFFFF}
.sec{font:800 16px/22px Mukta,sans-serif;margin:0 0 8px;color:#0F1E3D}
.btn{min-height:48px;border-radius:12px;border:1px solid #0F1E3D;background:#0F1E3D;color:#FFFFFF;font:600 16px/24px Mukta,sans-serif;display:flex;align-items:center;justify-content:center;gap:8px;padding:0 16px}
.btn.gh{background:#FFFFFF;color:#0F1E3D;border-color:#E4E1D8}
.add{position:absolute;right:8px;bottom:8px;width:44px;height:44px;border-radius:22px;border:1px solid #C9A24A;background:#F6EDD6;color:#0F1E3D;display:flex;align-items:center;justify-content:center;padding:0}
.add.on{background:#0F1E3D;border-color:#0F1E3D;color:#E2C27A}
"""

SEARCH = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/></svg>'
LIST = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 4h10l2 3v13H5V7z"/><path d="M9 11h6M9 15h4"/></svg>'
BACK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg>'
PLUS = '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M12 5v14M5 12h14"/></svg>'
TICK = '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
WA = '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" aria-hidden="true"><path d="M4 20l1.3-4A8 8 0 1 1 8.5 19z"/><path d="M9 9.5c.5 2.5 2.5 4.5 5 5l1.2-1.2 2 1-.6 1.6c-3.6.4-8.4-4.4-8-8l1.6-.6 1 2z"/></svg>'


def appbar(count):
    return f"""<div class="bar"><button class="ib" type="button" aria-label="पीछे" style="margin-left:-12px">{BACK}</button>
<img src="{I('vbe-tile')}" alt="VBE लोगो" style="width:34px;height:29px">
<span style="font:700 15px/1 Cinzel,serif;letter-spacing:.14em;color:#E2C27A">VBE</span>
<button class="ib" type="button" aria-label="खोजें" style="margin-left:auto">{SEARCH}</button>
<button class="ib" type="button" aria-label="कोटेशन सूची, {count} सामान">{LIST}<span class="cnt">{count}</span></button></div>"""


def partner(small=False):
    return f"""<div style="display:flex;align-items:center;gap:10px;margin:12px 16px 0;padding:8px 12px;border:1px solid #E4E1D8;border-top:3px solid #2456A6;border-radius:12px">
<img src="{I('afi-logo')}" alt="Ambala Frost Industries लोगो" style="height:36px">
<div style="min-width:0"><div style="font:800 14px/19px Mukta,sans-serif">Ambala Frost Industries</div>
<div style="font:400 12px/16px Mukta,sans-serif;color:#4B5468">हमारी सहयोगी कंपनी · AFI के अनुसार ISO 9001-2015, Army Approved Company</div></div></div>"""


def wrap(title, h, body):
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
{CSS}</style>
</helmet>
<div class="ph" style="height:{h}px">
{body}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":390,"height":{h}}}}}'>
class Component extends DCLogic {{
renderVals() {{
return {{}};
}}
}}
</script>
</body>
</html>
"""


def rice():
    rows = "".join(f'<tr><td style="padding:9px 10px;border-top:1px solid #E4E1D8;white-space:nowrap">{a}</td><td style="padding:9px 10px;border-top:1px solid #E4E1D8;text-align:right">{b}</td><td style="padding:9px 10px;border-top:1px solid #E4E1D8;text-align:right">{c}</td><td style="padding:9px 10px;border-top:1px solid #E4E1D8;text-align:right">{e}</td><td style="padding:9px 10px;border-top:1px solid #E4E1D8;white-space:nowrap">{f}</td></tr>' for a, b, c, d, e, f in g.ROWS)
    th = 'style="background:#0F1E3D;color:#F4EAD2;font:600 12px/16px Mukta,sans-serif;text-align:left;padding:9px 10px;border-bottom:2px solid #C9A24A;white-space:nowrap"'
    thumbs = "".join(f'<button type="button" aria-label="{lbl}" style="width:68px;height:60px;padding:2px;border-radius:10px;border:{"2px solid #0F1E3D" if i == 0 else "1px solid #E4E1D8"};background:#FFFFFF;flex:none"><img src="{I(k)}" alt="" style="width:100%;height:100%;object-fit:contain;display:block"></button>' for i, (k, lbl) in enumerate([('rice-60', '60 kg फोटो'), ('rice-30', '30 kg फोटो'), ('rice-veg', 'चावल-सब्ज़ी'), ('tray-idli', 'इडली ट्रे'), ('rice-trays', 'ट्रे')]))
    feats = "".join(f'<li style="padding-left:18px;position:relative"><span style="position:absolute;left:2px;top:8px;width:7px;height:7px;border:1.5px solid #C9A24A;transform:rotate(45deg)"></span>{t}</li>' for t in [
        "पूरा स्टेनलेस स्टील का ढाँचा और हीटिंग एलिमेंट", "मज़बूत डोर-लॉक — चलते समय दरवाज़ा नहीं खुलता", "गर्मी रोकने वाली परत — कम ईंधन/बिजली",
        "पानी अपने-आप भरता है", "इडली ट्रे: एक ट्रे में 24 इडली", "इडली ट्रे और सब्ज़ी ट्रे अलग से"])
    body = f"""{appbar(2)}
<p style="margin:10px 16px 0;font:400 13px/18px Mukta,sans-serif;color:#4B5468">मेस मशीनें › Ambala Frost</p>
{partner()}
<div style="position:relative;margin-top:12px;height:300px;background:#FFFFFF;display:flex;align-items:center;justify-content:center;border-bottom:1px solid #E4E1D8">
<img src="{I('rice-60')}" alt="Rice Cooking Machine, 60 kg" style="max-height:270px;max-width:320px;object-fit:contain">
<span style="position:absolute;left:16px;top:10px" class="chip">1 / 5</span></div>
<div style="display:flex;gap:8px;padding:12px 16px 0;overflow:hidden">{thumbs}</div>
<div style="padding:16px 16px 0;display:flex;flex-direction:column;gap:12px">
<div><div style="font:500 11px/16px Cinzel,serif;letter-spacing:.16em;color:#8A6A1F">MESS · COOK HOUSE · AMBALA FROST</div>
<h1 style="margin:4px 0 0;font:700 27px/32px Cinzel,serif;color:#0F1E3D">Rice Cooking Machine</h1>
<div style="font:600 13px/18px Mukta,sans-serif;letter-spacing:.06em;color:#4B5468">ENERGY SAVING FOOD STEAMER</div>
<p style="margin:6px 0 0;font:400 18px/27px 'Tiro Devanagari Hindi',serif">चावल पकाने की भाप-मशीन — गैस (LPG) या बिजली</p></div>
<div style="display:flex;flex-wrap:wrap;gap:6px"><span class="chip">Officer's Mess</span><span class="chip">JCO Mess</span><span class="chip">Cook House</span><span class="chip">Field Area / फ़ील्ड एरिया</span><span class="chip" style="background:#E6F3EC;border-color:#E6F3EC;color:#2E7D5B">✓ GeM पर उपलब्ध</span></div>
<div style="border:1px solid #E4E1D8;border-radius:20px;padding:14px;display:flex;flex-direction:column;gap:10px">
<p class="sec" style="margin:0">क्षमता चुनें</p>
<div style="display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px"><button class="opt" type="button">10 kg</button><button class="opt on" type="button" aria-pressed="true">20 kg</button><button class="opt" type="button">30 kg</button><button class="opt" type="button">60 kg</button></div>
<p class="sec" style="margin:4px 0 0">ईंधन</p>
<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px"><button class="opt" type="button">गैस (LPG)</button><button class="opt on" type="button" aria-pressed="true">बिजली</button></div>
<div style="background:#F7F5F0;border-radius:12px;padding:10px 12px;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:6px 12px;font:400 14px/20px Mukta,sans-serif">
<div><span style="color:#4B5468">ट्रे</span><br><b>8, एक दरवाज़ा</b></div><div><span style="color:#4B5468">एक बार में</span><br><b>20 kg चावल · 192 इडली</b></div>
<div><span style="color:#4B5468">बिजली</span><br><b>9 kW · 380V/220V</b></div><div><span style="color:#4B5468">पकने का समय</span><br><b>20–25 मिनट</b></div></div>
</div>
<div><p class="sec">खूबियाँ</p><ul style="margin:0;padding:0;list-style:none;display:flex;flex-direction:column;gap:6px;font:400 15px/22px Mukta,sans-serif">{feats}</ul>
<p style="margin:8px 0 0;font:400 13px/18px Mukta,sans-serif;color:#4B5468">AFI के अनुसार ऊर्जा की बचत 50% तक।</p></div>
<div><p class="sec">सारी किस्में</p>
<div style="overflow-x:auto;border:1px solid #E4E1D8;border-radius:12px">
<table style="border-collapse:collapse;min-width:520px;font:400 14px/20px Mukta,sans-serif">
<thead><tr><th {th}>किस्म</th><th {th}>चावल (kg)</th><th {th}>इडली</th><th {th}>LPG m³/घं.</th><th {th}>बिजली</th></tr></thead><tbody>{rows}</tbody></table></div>
<p style="margin:6px 0 0;font:400 12px/17px Mukta,sans-serif;color:#4B5468">तालिका को बाएँ सरकाएँ · ब्योरा AFI कैटलॉग 2026-27 से</p></div>
</div>
<div style="position:absolute;left:0;right:0;bottom:0;padding:12px 16px 16px;background:#FFFFFF;border-top:1px solid #E4E1D8;box-shadow:0 -8px 24px rgba(15,30,61,0.08);display:flex;gap:10px">
<button class="btn gh" type="button" aria-label="WhatsApp पर पूछें" style="width:52px;padding:0;flex:none">{WA}</button>
<button class="btn" type="button" style="flex:1">कोटेशन में जोड़ें · 20 kg बिजली</button></div>"""
    return wrap('AFI मोबाइल — Rice Cooking Machine', 1960, body)


def tools():
    tiles = []
    for i, (k, en, hi) in enumerate(g.TOOLS):
        on = i in (1, 5, 8)
        tiles.append(f"""<div style="border:1px solid #E4E1D8;border-radius:16px;overflow:hidden;background:#FFFFFF">
<div style="position:relative;height:138px;display:flex;align-items:center;justify-content:center;padding:8px;box-sizing:border-box"><img src="{I(k)}" alt="{en}" style="max-width:100%;max-height:118px;object-fit:contain">
<button class="add{' on' if on else ''}" type="button" aria-label="{en} {'सूची में है' if on else 'कोटेशन सूची में जोड़ें'}">{TICK if on else PLUS}</button></div>
<div style="padding:8px 10px 10px;border-top:1px solid #E4E1D8;background:#FBFAF6"><div style="font:600 14px/19px Mukta,sans-serif">{en}</div><div style="font:400 12.5px/17px Mukta,sans-serif;color:#4B5468">{hi}</div></div></div>""")
    filters = "".join(f'<span class="chip" style="{"background:#0F1E3D;border-color:#0F1E3D;color:#FFFFFF" if i == 0 else ""}">{t}</span>' for i, t in enumerate(["सब 16", "बेकिंग", "नाप-तौल", "सजावट", "परोसना"]))
    body = f"""{appbar(3)}
<p style="margin:10px 16px 0;font:400 13px/18px Mukta,sans-serif;color:#4B5468">मेस मशीनें › Ambala Frost › छोटे औज़ार</p>
{partner()}
<div style="padding:14px 16px 0">
<div style="font:500 11px/16px Cinzel,serif;letter-spacing:.16em;color:#8A6A1F">BAKERY · COOK HOUSE</div>
<h1 style="margin:4px 0 0;font:700 25px/30px Cinzel,serif;color:#0F1E3D">Bakery &amp; Kitchen Tools</h1>
<p style="margin:4px 0 0;font:400 18px/26px 'Tiro Devanagari Hindi',serif">बेकरी और रसोई के छोटे औज़ार</p>
<div style="display:flex;flex-wrap:wrap;gap:6px;margin-top:10px"><span class="chip">Cook House</span><span class="chip">Officer's Mess</span><span class="chip" style="background:#E6F3EC;border-color:#E6F3EC;color:#2E7D5B">✓ GeM पर उपलब्ध</span></div>
</div>
<div style="display:flex;gap:8px;padding:12px 16px;overflow:hidden">{filters}</div>
<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;padding:0 16px 100px">{''.join(tiles)}</div>
<div style="position:absolute;left:0;right:0;bottom:0;padding:12px 16px 16px;background:#FFFFFF;border-top:1px solid #E4E1D8;box-shadow:0 -8px 24px rgba(15,30,61,0.08)">
<a href="#" style="display:flex;align-items:center;justify-content:space-between;min-height:52px;padding:0 18px;border-radius:12px;background:#0F1E3D;color:#FFFFFF;text-decoration:none;font:600 16px/22px Mukta,sans-serif"><span>कोटेशन सूची · 3 सामान</span><span style="color:#E2C27A">भेजें ›</span></a></div>"""
    return wrap('AFI मोबाइल — छोटे औज़ार', 2140, body)


open(os.path.join(OUT, 'AFI-Mobile-Rice.dc.html'), 'w').write(rice())
open(os.path.join(OUT, 'AFI-Mobile-Tools.dc.html'), 'w').write(tools())
print('mobile ok')

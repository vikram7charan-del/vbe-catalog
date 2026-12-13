#!/usr/bin/env python3
"""कदम 4: VBE A4 PDF कैटलॉग — ढाँचा + नमूना पेज (WeasyPrint)।"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.argv = [sys.argv[0], 'pdf']
sys.path.insert(0, HERE)
import gen as g  # AFI के 2 पेज, CSS, फ़ॉन्ट

C = '/home/user/afi-crops/'
WA = g.PHONE


def f(n):
    return 'file://' + C + n


CSS4 = """
.slot{background:#F7F5F0;border:1px dashed #C9B98F;display:flex;align-items:center;justify-content:center;text-align:center;color:#6B6455;font:600 14px/20px Mukta,sans-serif;box-sizing:border-box;padding:10px}
.slot.dk{background:#2A1610;border:1.5px solid #C9A24A;color:#E2C27A}
.p15{font:400 16.5px/27px Mukta,sans-serif;margin:0}
.h2c{font:700 26px/32px Cinzel,serif;color:#0F1E3D;margin:0}.h2h{font:400 21px/30px 'Tiro Devanagari Hindi',serif;margin:2px 0 0}
.sh{font:800 16px/22px Mukta,sans-serif;color:#0F1E3D;margin:0 0 6px}
.cards3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
.oc{border:1px solid #E4E1D8;border-radius:14px;overflow:hidden}.oc .tx{padding:8px 12px 10px}.oc b{display:block;font:800 16px/22px Mukta,sans-serif}.oc span{display:block;font:400 14px/20px Mukta,sans-serif;color:#4B5468}
.oemb{display:inline-flex;align-items:center;height:26px;padding:0 12px;border-radius:999px;background:#0F1E3D;border:1px solid #C9A24A;color:#F4EAD2;font:600 12.5px/1 Mukta,sans-serif}
.firms{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:8px}
.firm{border:1px solid #E4E1D8;border-top:3px solid #C9A24A;border-radius:10px;padding:14px 8px;font:700 14px/19px Mukta,sans-serif;text-align:center;background:#FFFFFF}
.firm.lead{background:#0F1E3D;color:#F4EAD2;border-color:#0F1E3D;border-top-color:#C9A24A}
.toc{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:0 28px}
.tr{display:flex;align-items:center;gap:10px;padding:13px 0;border-bottom:1px solid #E4E1D8;font:400 17px/24px Mukta,sans-serif}
.tr .n{font:700 14px/22px Cinzel,serif;color:#8A6A1F;width:26px}.tr .d{flex:1;height:1px;border-bottom:1px dotted #C9B98F;margin:0 4px 6px;align-self:flex-end}.tr .pgn{font:600 14px/22px Mukta,sans-serif;color:#4B5468}
.steps{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
.st{border-radius:14px;background:#F7F5F0;padding:18px 16px}.st .k{width:34px;height:34px;border-radius:17px;background:#0F1E3D;color:#E2C27A;font:700 16px/34px Cinzel,serif;text-align:center}
.st b{display:block;margin-top:8px;font:800 16px/22px Mukta,sans-serif}.st span{display:block;font:400 14px/20px Mukta,sans-serif;color:#4B5468}
.lg{display:grid;grid-template-columns:auto 1fr;gap:12px 14px;align-items:center;font:400 15px/22px Mukta,sans-serif}
.sw{display:flex;flex-direction:column;align-items:center;gap:4px;font:600 12.5px/16px Mukta,sans-serif}.sw i{display:block;width:44px;height:44px;border-radius:22px;border:2px solid #FFFFFF;box-shadow:0 0 0 1px #C9B98F}
.ft2{height:40px;background:#0F1E3D;color:#F4EAD2;display:flex;align-items:center;gap:10px;padding:0 36px;font:400 13px/1 Mukta,sans-serif}.ft2 b{color:#E2C27A}.ft2 .pn{margin-left:auto;font:700 12px/1 Cinzel,serif;letter-spacing:.15em;color:#C9A24A}
"""


def hd(sub):
    return f'<div class="hd"><img src="{f("vbe-jharokha-navy-tile.svg")}" alt=""><span class="nm">VANDE BHARAT ENTERPRISES</span><span class="hi">{sub}</span></div>'


def ft(pn):
    return f'<div class="ft2"><span><b>भाव कोटेशन पर</b> · WhatsApp {WA}</span><span>· वंदे भारत एंटरप्राइजेज, जालीपा कैंट, बाड़मेर</span><span class="pn">{pn}</span></div>'


def cover():
    cats = ['हेरिटेज फर्नीचर', 'RO वॉटर प्लांट', 'डेज़र्ट कूलर', 'मेस मशीनें', 'कंप्यूटर और IT', 'पेंट', 'सफ़ाई-हाइजीन', 'स्टेशनरी', 'मसाले-राशन', 'ट्रेनिंग सामान', 'एल्युमिनियम काम', 'वॉलपेपर-पैनल']
    return f"""<div class="pg" style="background:#0F1E3D;color:#F4EAD2">
<div style="position:absolute;inset:22px;border:1.5px solid #C9A24A;border-radius:6px"></div>
<div style="position:absolute;inset:30px;border:0.6px solid #6F5A2A;border-radius:4px"></div>
<div style="position:relative;padding:70px 70px 0;display:flex;flex-direction:column;align-items:center;text-align:center">
<img src="{f('vbe-mark-gold.svg')}" alt="VBE झरोखा लोगो" style="width:150px;height:127px">
<div style="margin-top:18px;font:700 20px/26px Cinzel,serif;letter-spacing:.24em;color:#E2C27A">VANDE BHARAT ENTERPRISES</div>
<div style="margin-top:4px;font:400 30px/42px 'Tiro Devanagari Hindi',serif;color:#FFFFFF">वंदे भारत एंटरप्राइजेज</div>
<div style="margin:16px 0 0;width:120px;height:1px;background:#C9A24A"></div>
<div style="margin-top:16px;font:700 34px/40px Cinzel,serif;color:#F4EAD2">Product Catalogue 2026–27</div>
<div style="font:400 22px/32px 'Tiro Devanagari Hindi',serif;color:#D9CDB0">उत्पाद सूची · मेस, ऑफिस, बैरक और ट्रेनिंग के लिए</div>
</div>
<div class="slot dk" style="position:relative;margin:28px 90px 0;height:360px;border-radius:12px;font-size:16px">मुख्य फोटो — आपका हेरिटेज सोफ़ा / पलंग (सागवान-शीशम)</div>
<div style="position:relative;margin:24px 90px 0;display:flex;flex-wrap:wrap;justify-content:center;gap:6px 14px;font:600 14.5px/20px Mukta,sans-serif;color:#E9DFC4">{''.join(f'<span>◆ {c}</span>' for c in cats)}</div>
<div style="position:absolute;left:90px;right:90px;bottom:70px;display:flex;align-items:flex-end;justify-content:space-between;gap:20px">
<div style="font:400 15px/23px Mukta,sans-serif;color:#D9CDB0">हम बनाते हैं: <b style="color:#F4EAD2">सागवान-शीशम फर्नीचर · RO वॉटर प्लांट · डेज़र्ट कूलर</b><br>जालीपा कैंट, बाड़मेर (राजस्थान)<br><b style="color:#E2C27A;font-size:18px">WhatsApp {WA}</b></div>
<div style="text-align:right;font:600 13.5px/20px Mukta,sans-serif;color:#D9CDB0">✓ GeM पर उपलब्ध<br>भाव कोटेशन पर</div>
</div></div>"""


def about():
    firms = ['Vande Bharat Enterprises', 'Shree Hinglaj Infratech', 'Best Choice Traders', 'Bright India Enterprises', 'Ujjwal Bharat Infratech']
    return f"""<div class="pg">{hd('हमारे बारे में')}
<div class="bd" style="padding-top:22px">
<div><p class="eb">About us</p><h2 class="h2c">Heritage craft. Trusted supply.</h2><p class="h2h">विरासत की कारीगरी, भरोसे की आपूर्ति।</p></div>
<p class="p15">वंदे भारत एंटरप्राइजेज, जालीपा कैंट (बाड़मेर) से मेस, ऑफिस, बैरक और ट्रेनिंग एरिया का हर ज़रूरी सामान एक जगह देता है — फर्नीचर से कंप्यूटर तक, मसाले से मशीनों तक। कुछ सामान हम ख़ुद अपनी वर्कशॉप में बनाते हैं, बाकी भरोसेमंद कंपनियों से। हर ऑर्डर पर भाव कोटेशन से, WhatsApp पर सीधी बात।</p>
<div style="display:flex;align-items:center;gap:10px"><span class="oemb">हम बनाते हैं (OEM)</span><span class="mut" style="font:400 14px/20px Mukta,sans-serif">अपनी वर्कशॉप, अपना काम</span></div>
<div class="cards3">
<div class="oc"><div class="slot" style="height:230px;border:0;border-bottom:1px solid #E4E1D8">फर्नीचर फोटो</div><div class="tx"><b>हेरिटेज फर्नीचर</b><span>सागवान और शीशम · पीतल-जड़ाई, जाली, हाथ की नक्काशी · पलंग, सोफ़ा, दीवान, डाइनिंग, अलमारी</span></div></div>
<div class="oc"><div class="slot" style="height:230px;border:0;border-bottom:1px solid #E4E1D8">RO प्लांट फोटो</div><div class="tx"><b>RO वॉटर प्लांट</b><span>मेस और बैरक के लिए अलग-अलग क्षमता · लगाकर चालू करके देते हैं</span></div></div>
<div class="oc"><div class="slot" style="height:230px;border:0;border-bottom:1px solid #E4E1D8">कूलर फोटो</div><div class="tx"><b>डेज़र्ट कूलर</b><span>रेगिस्तान की गर्मी के हिसाब से · बड़े हॉल और बैरक के लिए</span></div></div>
</div>
<div><p class="sh">सेवाएँ</p><p class="p15" style="font-size:15px">वॉलपेपर और लकड़ी-फ़िनिश वॉल पैनल लगाना (डिज़ाइन आप चुनें, लगाना हमारी टीम का) · सिनेमा और ऑडिटोरियम की कुर्सियाँ — पूरा हॉल या कुर्सी बदलना · अपने नाप का फर्नीचर बनवाना।</p></div>
<div><p class="sh">हमारी फर्म</p><div class="firms">{''.join(f'<div class="firm{" lead" if i == 0 else ""}">{n}</div>' for i, n in enumerate(firms))}</div>
<p class="note" style="font-size:12.5px">पाँचों फर्म GeM पर — टेंडर/ऑर्डर की शर्त के हिसाब से सही फर्म से बिल।</p></div>
<div class="pt" style="margin:0"><img src="{f('afi-logo.jpg')}" alt=""><div><b>सहयोगी कंपनी: Ambala Frost Industries (अम्बाला कैंट)</b><small>मेस, कुक-हाउस और बेकरी मशीनें — उनका पूरा माल हम देते हैं। AFI के कैटलॉग के अनुसार: An ISO 9001-2015 Certified Company · Army Approved Company</small></div></div>
</div>{ft('02')}</div>"""


def contents():
    sec = [('हेरिटेज फर्नीचर (हम बनाते हैं)', '04'), ('RO वॉटर प्लांट (हम बनाते हैं)', '—'), ('डेज़र्ट कूलर (हम बनाते हैं)', '—'),
           ('मेस, कुक-हाउस और बेकरी मशीनें — AFI', '05'), ('कंप्यूटर और IT · UPS · LAN · प्रिंटर', '—'), ('पेंट · 1 L से 20 L', '—'),
           ('सफ़ाई और हाइजीन', '—'), ('स्टेशनरी · A4 · लीगल रीम', '—'), ('मसाले और राशन', '—'), ('ट्रेनिंग का सामान', '—'),
           ('एल्युमिनियम काम', '—'), ('वॉलपेपर, पैनल और सिनेमा कुर्सियाँ', '—')]
    rows = ''.join(f'<div class="tr"><span class="n">{i + 1:02d}</span><span>{t}</span><span class="d"></span><span class="pgn">{p}</span></div>' for i, (t, p) in enumerate(sec))
    return f"""<div class="pg">{hd('सूची · कैसे पढ़ें · कैसे मँगाएँ')}
<div class="bd" style="padding-top:22px">
<div><p class="eb">Contents</p><h2 class="h2c">What's inside</h2><p class="h2h">इस कैटलॉग में</p></div>
<div class="toc">{rows}</div>
<div><p class="sh" style="margin-top:6px">कैसे मँगाएँ</p><div class="steps">
<div class="st"><div class="k">1</div><b>सामान चुनें</b><span>पेज पर किस्म और कोड देखें, या वेबसाइट पर कोटेशन सूची बनाएँ</span></div>
<div class="st"><div class="k">2</div><b>कोटेशन माँगें</b><span>WhatsApp {WA} पर सूची भेजें — भाव हम भेजेंगे</span></div>
<div class="st"><div class="k">3</div><b>सप्लाई</b><span>GeM या सीधे ऑर्डर से, आपकी जगह तक</span></div>
</div></div>
<div><p class="sh">हर पेज कैसे पढ़ें</p><div class="lg">
<span class="oemb">हम बनाते हैं (OEM)</span><span>यह सामान हमारी अपनी वर्कशॉप में बनता है — नाप, लकड़ी, फ़िनिश बदल सकते हैं।</span>
<span class="gem" style="margin:0">✓ GeM पर उपलब्ध</span><span>GeM पोर्टल से भी मँगा सकते हैं।</span>
<span class="chip">Officer's Mess</span><span>कहाँ काम आता है — Officer's Mess · JCO Mess · Cook House · बैरक · ऑफिस · ट्रेनिंग एरिया · Field Area</span>
<span class="chip" style="font-family:Cinzel,serif">VBE/SF/001</span><span>सामान का पक्का कोड — कोटेशन में यही लिखें (श्रेणी-अक्षर + नंबर)।</span>
</div></div>
</div>{ft('03')}</div>"""


def furniture():
    rows = [('3+1+1', '5', 'सागवान / शीशम', 'पीतल बटन · जाली · नक्काशी'), ('3+2', '5', 'सागवान / शीशम', 'पीतल बटन · नक्काशी'),
            ('3+1+1+1', '6', 'सागवान / शीशम', 'पीतल-जड़ाई · जाली · नक्काशी'), ('2+1+1', '4', 'सागवान / शीशम', 'पीतल बटन · जाली')]
    tr = ''.join(f'<tr><td>{a}</td><td class="n">{b}</td><td>{c}</td><td>{d}</td><td style="font-family:Cinzel,serif">VBE/SF/—</td></tr>' for a, b, c, d in rows)
    sw = ''.join(f'<div class="sw"><i style="background:{c}"></i>{t}</div>' for t, c in [('प्राकृतिक', '#B98A55'), ('अखरोटी', '#5C2A1E'), ('गहरा महोगनी', '#3E1A14'), ('हल्का हनी', '#C99B5B')])
    return f"""<div class="pg">{hd('हेरिटेज फर्नीचर · हम बनाते हैं')}
<div class="bd" style="padding-top:18px">
<div style="display:flex;align-items:flex-end;gap:14px"><div><p class="eb">Heritage Furniture · Sofa Sets</p><h2 class="t1">Heritage Sofa Sets</h2><p class="th">हेरिटेज सोफ़ा सेट — सागवान और शीशम</p></div><span class="oemb" style="margin-left:auto;margin-bottom:6px">हम बनाते हैं (OEM)</span></div>
<div class="chips"><span class="chip">Officer's Mess</span><span class="chip">JCO Mess</span><span class="chip">ऑफिस</span><span class="chip">गेस्ट रूम</span><span class="gem" style="margin-left:0">✓ GeM पर उपलब्ध</span></div>
<div class="slot dk" style="height:380px;border-radius:12px;font-size:16px">बड़ा फोटो — सोफ़ा सेट अखरोटी पृष्ठभूमि पर, सुनहरे फ्रेम में (VBE वॉटरमार्क नीचे-दाएँ)</div>
<div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px">
<div class="slot" style="height:120px;border-radius:10px">पास से: हाथ की नक्काशी</div><div class="slot" style="height:120px;border-radius:10px">पास से: पीतल-जड़ाई</div><div class="slot" style="height:120px;border-radius:10px">पास से: जाली</div></div>
<div><p class="h3" style="margin-bottom:6px">सेट और विकल्प</p>
<table class="vt" style="font-size:14px"><thead><tr><th>सेट</th><th>सीटें</th><th>लकड़ी</th><th>कारीगरी</th><th>कोड</th></tr></thead><tbody>{tr}</tbody></table></div>
<div style="display:flex;align-items:center;gap:22px"><p class="h3" style="margin:0">फ़िनिश</p><div style="display:flex;gap:22px">{sw}</div></div>
<p class="note" style="font-size:12.5px">नाप, गद्दी का कपड़ा और रंग आपकी पसंद से · कोड बाद में भरे जाएँगे · फोटो और नाप विक्रम जी देंगे।</p>
</div>{ft('04')}</div>"""


def back():
    return f"""<div class="pg" style="background:#0F1E3D;color:#F4EAD2">
<div style="position:absolute;inset:22px;border:1.5px solid #C9A24A;border-radius:6px"></div>
<div style="position:relative;padding:80px 80px 0;display:flex;flex-direction:column;align-items:center;text-align:center">
<img src="{f('vbe-mark-gold.svg')}" alt="" style="width:96px;height:81px">
<div style="margin-top:14px;font:400 30px/42px 'Tiro Devanagari Hindi',serif;color:#FFFFFF">कोटेशन के लिए स्कैन करें</div>
<div style="font:400 16px/24px Mukta,sans-serif;color:#D9CDB0">सामान की सूची WhatsApp पर भेजिए — भाव हम भेजेंगे</div>
<div style="margin-top:28px;display:flex;gap:40px;justify-content:center;align-items:flex-start">
<div style="display:flex;flex-direction:column;align-items:center;gap:10px"><div style="background:#FFFFFF;padding:14px;border-radius:14px;border:2px solid #C9A24A"><img src="{f('qr-wa.png')}" alt="WhatsApp QR" style="width:210px;height:210px;display:block"></div><b style="font:700 18px/24px Mukta,sans-serif;color:#E2C27A">WhatsApp {WA}</b></div>
<div style="display:flex;flex-direction:column;align-items:center;gap:10px"><div style="width:238px;height:238px;border:1.5px dashed #C9A24A;border-radius:14px;display:flex;align-items:center;justify-content:center;font:600 15px/22px Mukta,sans-serif;color:#E2C27A;padding:20px;box-sizing:border-box">वेबसाइट का QR<br>(वेबसाइट बनते ही)</div><b style="font:700 18px/24px Mukta,sans-serif;color:#E2C27A">वेबसाइट</b></div>
</div>
<div style="margin-top:44px;width:120px;height:1px;background:#C9A24A"></div>
<div style="margin-top:22px;font:700 18px/24px Cinzel,serif;letter-spacing:.2em;color:#E2C27A">VANDE BHARAT ENTERPRISES</div>
<div style="font:400 22px/32px 'Tiro Devanagari Hindi',serif">वंदे भारत एंटरप्राइजेज</div>
<div style="margin-top:8px;font:400 16px/25px Mukta,sans-serif;color:#D9CDB0">जालीपा कैंट, बाड़मेर (राजस्थान) · WhatsApp / कॉल {WA}</div>
<div style="margin-top:18px;font:400 13.5px/21px Mukta,sans-serif;color:#C8BFA6;max-width:560px">साथ की फर्म: Shree Hinglaj Infratech · Best Choice Traders · Bright India Enterprises · Ujjwal Bharat Infratech<br>सहयोगी कंपनी: Ambala Frost Industries · ✓ GeM पर उपलब्ध · भाव कोटेशन पर</div>
</div></div>"""


html = f"""<!doctype html><html lang="hi"><head><meta charset="utf-8"><title>VBE उत्पाद सूची 2026-27 — नमूना</title>
<style>@page{{size:210mm 297mm;margin:0}}body{{margin:0}}{g.FONTFACE}{g.CSS_A4}{CSS4}.pg{{page-break-after:always}}.pg:last-child{{page-break-after:auto}}.mut{{color:#4B5468}}</style></head>
<body>{cover()}{about()}{contents()}{furniture()}{g.page_rice().replace('AFI · 01', '05').replace('AFI · 02', '06')}{g.page_tools().replace('AFI · 02', '06')}{back()}</body></html>"""
open(os.path.join(HERE, 'catalog-a4.html'), 'w').write(html)
from weasyprint import HTML
HTML(string=html).write_pdf(os.path.join(HERE, 'VBE-Catalogue-2026-27-namuna.pdf'))
print('ok')

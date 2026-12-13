# VBE डिज़ाइन — v2 "महँगी कंपनी" रूप (13-12-2026)

विक्रम जी की दिशा: Apple / Taj / Tanishq / Raymond जैसा — **बड़ी साफ़ फोटो, कम लिखाई, खुली सफ़ेद/क्रीम जगह; नेवी गहरा, सोना सिर्फ़ बारीक लकीरों और छोटे निशानों में; अंग्रेज़ी serif, हिंदी साफ़ मोटा; गोल कोने, नरम छाया, खिसकाने पर हल्की animation।**
पुराना v1 (नेवी-सोना भारी रूप) `design/archive-v1/` में रखा है — अब इस्तेमाल न करें।

## संपर्क (पक्का)
हर पेज, PDF, वेबसाइट, कार्ड पर: **WhatsApp / कॉल 9509553600** · `https://wa.me/919509553600`

## लोगो
- **मुख्य: (क) झरोखा मोनोग्राम** — कटावदार राजस्थानी मेहराब में VBE। बड़ी जगह (कवर, वेबसाइट हीरो) पर बारीक रूप; छोटी जगह (कार्ड, टैब, WhatsApp, बिल, हेडर) पर **सादा मोटा रूप** `design/v2-naya-roop/logo/vbe-mark-simple-navy.svg` / `-cream.svg`।
- **मुहर: (ख) शाही मुहर** — लेटरहेड, कोटेशन, सर्टिफ़िकेट पर दस्तख़त के पास; हर फर्म की अपनी (नाम किनारे पर, बीच में फर्म के अक्षर, नीचे AUTHORISED SIGNATORY)। बनाने का कोड `design/v2-print/v2base.py` → `seal()`।
- वेबसाइट: `favicon-16.png`, `favicon-32.png` (टैब), `app-icon-180.png` (apple-touch-icon), `app-icon-512.png`; WhatsApp फोटो `whatsapp-dp-640.png` — सब `design/v2-naya-roop/logo/`।
- सेना का लोगो/चिह्न या "Army Approved" VBE के नाम पर कभी नहीं। AFI के दावे (ISO 9001-2015, Army Approved Company) सिर्फ़ AFI के नाम से, "AFI के कैटलॉग के अनुसार" लिखकर।

## रंग और अक्षर
`design/tokens.json` (v2)। नेवी #0B1A33 · क्रीम #F7F3EC · रेत #EDE6DA (फोटो की खाली जगह) · सफ़ेद · रेखा #E3DCCF · सोना #B8954A (सिर्फ़ लकीर) · gold-ink #8C6A2A (छोटी eyebrow पंक्ति)।
अक्षर: **Cormorant Garamond** (अंग्रेज़ी शीर्षक, बड़े अंक) + **Mukta 700/800** (हिंदी शीर्षक), Mukta 400 पाठ — Google Fonts।

## वेबसाइट में कैसे लगाएँ
1. `tokens.json` → CSS चर (`--navy`, `--cream`…, `--radius-lg`, `--shadow-soft`)।
2. नमूना स्क्रीनें (HTML): `design/v2-naya-roop/V2-Product.dc.html` (सामान-पेज: लकड़ी/फ़िनिश/सेट चुनना, कोटेशन बटन), `V2-Cover.dc.html`, `V2-Card.dc.html`, `V2-Logos.dc.html`, `V2-Small-Logos.dc.html`। `<x-dc>` के अंदर का HTML और `renderVals()` का तर्क React/सादे JS में उतारें।
3. Animation: `.rv{animation:rise .9s cubic-bezier(.2,.7,.2,1) both}` + `@supports (animation-timeline: view()){.rv{animation-timeline:view();animation-range:entry 0% entry 55%}}`; hover पर `translateY(-3px)`।
4. फोटो: अभी खाली (रेत रंग की गोल-कोने वाली जगह) — असली फोटो विक्रम जी देंगे; कोई stock/नकली फोटो नहीं। AFI के फोटो उनके अपने कैटलॉग से (उन पर AFI का वॉटरमार्क)।
5. कहीं भाव नहीं: बटन "कोटेशन माँगें" → wa.me/919509553600।

## छपाई की फ़ाइलें (v2)
`design/v2-print/`: `VBE-Catalogue-2026-27-v2.pdf` (7 पेज), `VBE-Visiting-Card-Vikram-v2.pdf` (3.5×2 इंच + 3 mm ब्लीड, आगा+पीछा), `Letterhead-5-Firms-v2.pdf`, `Quotation-5-Firms-v2.pdf` + हर फर्म की अलग फ़ाइल। स्क्रिप्ट `gen_v2_print.py` (फ़ॉन्ट TTF `/home/user/fonts/`, फोटो `/home/user/afi-crops/` — दूसरे खाते में रास्ते बदलें; फर्म-जानकारी `design/kadam-5-card-letterhead/gen5.py` की FIRMS सूची से)।

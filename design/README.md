# VBE डिज़ाइन — वेबसाइट और कैटलॉग के लिए (कदम 2, 13-12-2026)

**दिशा:** (क) शाही विरासत — नेवी + सोना, झरोखे वाला लोगो — पर पेज में (ग) जैसी **खुली सफ़ेद जगह और बड़े साफ़ फोटो**। विक्रम जी का चुनाव, 13-12-2026।

- पूरा डिज़ाइन-सिस्टम (claude.ai, निजी): https://claude.ai/artifact/FaRavFsdfhxMgxaLv4CV1w — नाम "VBE शाही"
- रंग/अक्षर/नाप की मशीन-पढ़ने लायक फ़ाइल: `design/tokens.json`
- ब्रांड-किताब (पूरे नियम): `design/kadam-2-design-system/README-brand-book.md`
- घटक (बटन, बिल्ले, कार्ड, तालिका, वॉटरमार्क, AFI पट्टी) की CSS: `design/kadam-2-design-system/components/bundle.css` (क्लास `vbe-…`) और हर घटक का `README.md` + `preview.html`
- लोगो: `design/kadam-2-design-system/assets/Logos/*.svg` (अक्षर पहले से path में बदले हैं, फ़ॉन्ट नहीं चाहिए)

## संपर्क (पक्का)

हर पेज, PDF, वेबसाइट और कार्ड पर एक ही नंबर: **WhatsApp / कॉल 9509553600** — लिंक `https://wa.me/919509553600` (विक्रम जी, 13-12-2026; `tokens.json` → `meta.contact` में भी)।

## वेबसाइट में कैसे लगाएँ (छोटा)

1. `tokens.json` से CSS चर बनाएँ: हर रंग `--<name>` (लाइट थीम `:root`, डार्क `[data-theme="dark"]`), `--space-*`, `--radius-*`, `--shadow-*`, फ़ॉन्ट `--font-display` / `--font-heading-hi` / `--font-sans`।
2. Google Fonts: `Cinzel:wght@500;700`, `Tiro Devanagari Hindi`, `Mukta:wght@400;600;800`।
3. `bundle.css` जैसी की तैसी लगाएँ; HTML के नमूने हर घटक के `preview.html` में।
4. पक्के नियम: कहीं भाव नहीं (बटन "कोटेशन में जोड़ें" / "कोटेशन माँगें"); यूनिट/खरीदार के नाम नहीं; सेना का लोगो या "Army Approved" VBE के नाम पर नहीं; `gold` सफ़ेद पर अक्षर के लिए नहीं (`gold-ink` लें); फोन पर पाठ ≥16px, छूने की जगह ≥44px।

## रंग (लाइट थीम)

नेवी `#0F1E3D` · सोना `#C9A24A` · सुनहरे अक्षर `#8A6A1F` · हाथीदाँत पट्टी `#F7F5F0` · पाठ `#141B2D` / `#4B5468` · रेखा `#E4E1D8` · अखरोटी `#5C2A1E` (सिर्फ़ फर्नीचर फ्रेम) · GeM हरा `#2E7D5B` · AFI नीला `#2456A6` (सिर्फ़ AFI पट्टी)

## AFI सहयोगी हिस्सा

`design/afi-sahyogi/` — Ambala Frost Industries (हमारी सहयोगी कंपनी) के लिए कैटलॉग-हिस्से के 2 नमूना पेज:
- `VBE-AFI-namuna-A4.pdf` — A4 के 2 पेज (Rice Cooking Machine + तालिका, छोटे औज़ारों का ग्रिड)
- `AFI-Mobile-*.dc.html`, `AFI-A4-*.dc.html` — Claude Design कैनवास के पेज (कैनवास: https://claude.ai/artifact/QJ2ETnoV7Z5YQs9J9kKLKw, पेज "AFI सहयोगी हिस्सा")
- `images/` — AFI 2026-27 कैटलॉग (पेज 1, 5, 7) से काटे फोटो; AFI का अपना वॉटरमार्क उन पर है, VBE का नहीं लगाना
- `gen.py` / `genm.py` — A4 PDF (WeasyPrint) और कैनवास पेज बनाने की स्क्रिप्ट (फ़ॉन्ट TTF `/home/user/fonts/` में चाहिए — Google Fonts से)
- AFI के दावे ("ISO 9001-2015", "Army Approved Company") सिर्फ़ AFI के नाम से, "AFI के कैटलॉग के अनुसार" लिखकर।

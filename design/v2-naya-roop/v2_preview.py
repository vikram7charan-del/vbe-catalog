#!/usr/bin/env python3
"""कैनवास की v2 स्क्रीनें → अपने-आप खुलने वाली HTML झलक (preview/)।"""
import os, re, shutil, sys, html
sys.path.insert(0, '/home/user/v2')
SRC = '/home/user/vbe-canvas/project'
OUT = sys.argv[1]
os.makedirs(os.path.join(OUT, 'img'), exist_ok=True)
BLOBS = {'a4bb790039b2b76dd616f39e1e2c372f': ('favicon-16.png', '/home/user/v2/small/favicon-16-16.png'),
         '1fdaabe757c80c53337ca102bde31e87': ('favicon-32.png', '/home/user/v2/small/favicon-32-32.png'),
         '6974e90da3c59b554fc5ed192a7aff6a': ('whatsapp-dp-640.png', '/home/user/v2/small/whatsapp-dp-640.png'),
         '5b3cf906246f85046517805e0fc98043': ('app-icon-512.png', '/home/user/v2/small/app-icon-512.png')}
for _, (n, p) in BLOBS.items():
    shutil.copy(p, os.path.join(OUT, 'img', n))
shutil.copy('/home/user/v2/small/favicon-32-32.png', os.path.join(OUT, 'img', 'favicon-32.png'))

HEAD = '<meta name="viewport" content="width=device-width, initial-scale=1"><link rel="icon" href="img/favicon-32.png" sizes="32x32"><link rel="icon" href="img/favicon-16.png" sizes="16x16">'
NOTE = '<div style="position:fixed;left:12px;bottom:12px;z-index:9;padding:6px 12px;border-radius:999px;background:rgba(11,26,51,.85);color:#F4EEE2;font:500 12px/1.4 Mukta,sans-serif">झलक — अभी सार्वजनिक नहीं · <a href="index.html" style="color:#E2C98F">सब पेज</a></div>'


def convert(fn, title, center=True):
    s = open(os.path.join(SRC, fn)).read()
    helmet = re.search(r'<helmet>(.*?)</helmet>', s, re.S).group(1)
    body = re.search(r'</helmet>(.*)</x-dc>', s, re.S).group(1)
    body = re.sub(r'/_blob/([0-9a-f]{32})', lambda m: 'img/' + BLOBS[m.group(1)][0], body)
    wrap = '<div style="display:flex;justify-content:center;padding:24px 0;background:#E9E4DA;min-height:100vh">' if center else '<div>'
    return f'<!doctype html><html lang="hi"><head><meta charset="utf-8"><title>{title}</title>{HEAD}{helmet}</head><body>{wrap}{body}</div>{NOTE}</body></html>'


def product():
    s = convert('V2-Product.dc.html', 'VBE — Heritage Sofa Set (झलक)')
    woods = [('सागवान (टीक)', '#A87B4A'), ('शीशम', '#6B3A22')]
    fins = [('प्राकृतिक', '#B98A55'), ('अखरोटी', '#5C2A1E'), ('गहरा', '#3A1A12'), ('हनी', '#C99B5B')]
    sets = ['3+1+1', '3+2', '3+1+1+1']
    W = ''.join(f'<button type="button" class="opt{" on" if i == 1 else ""}" data-g="wood" data-i="{i}"><span class="dot" style="background:{c}"></span>{t}</button>' for i, (t, c) in enumerate(woods))
    Fh = ''.join(f'<button type="button" class="sw" data-g="fin" data-i="{i}"><span class="ring" style="width:54px;height:54px;border-radius:27px;background:{c};transition:box-shadow .3s ease"></span>{t}</button>' for i, (t, c) in enumerate(fins))
    S = ''.join(f'<button type="button" class="chip{" on" if i == 0 else ""}" data-g="set" data-i="{i}">{t}</button>' for i, t in enumerate(sets))
    s = re.sub(r'<sc-for list="\{\{woods\}\}".*?</sc-for>', W, s, flags=re.S)
    s = re.sub(r'<sc-for list="\{\{fins\}\}".*?</sc-for>', Fh, s, flags=re.S)
    s = re.sub(r'<sc-for list="\{\{sets\}\}".*?</sc-for>', S, s, flags=re.S)
    s = s.replace('{{summary}}', '<span id="sum"></span>')
    js = f"""<script>
const W={[w[0] for w in woods]!r},F={[f[0] for f in fins]!r},S={sets!r};const st={{wood:1,fin:1,set:0}};
function draw(){{document.querySelectorAll('[data-g]').forEach(b=>{{const on=+b.dataset.i===st[b.dataset.g];
if(b.dataset.g==='fin'){{b.querySelector('.ring').style.boxShadow=on?'0 0 0 3px #FFFFFF, 0 0 0 4.5px #0B1A33':'0 0 0 1px #E3DCCF'}}else b.classList.toggle('on',on)}});
document.getElementById('sum').textContent='सोफ़ा सेट '+S[st.set]+' · '+W[st.wood]+' · '+F[st.fin]+' फ़िनिश'}}
document.addEventListener('click',e=>{{const b=e.target.closest('[data-g]');if(!b)return;st[b.dataset.g]=+b.dataset.i;draw()}});draw();
</script>"""
    return s.replace('</body>', js + '</body>')


pages = [('product.html', product(), 'सामान-पेज (मोबाइल) — Heritage Sofa Set'),
         ('cover.html', convert('V2-Cover.dc.html', 'VBE — कैटलॉग कवर (झलक)'), 'कैटलॉग कवर (A4)'),
         ('card.html', convert('V2-Card.dc.html', 'VBE — विज़िटिंग कार्ड (झलक)'), 'विज़िटिंग कार्ड — आगा'),
         ('logos.html', convert('V2-Logos.dc.html', 'VBE — 3 लोगो'), '3 लोगो (क, ख, ग)'),
         ('logo-small.html', convert('V2-Small-Logos.dc.html', 'VBE — लोगो छोटे रूप'), 'चुना लोगो — छोटे रूप')]
for fn, s, _ in pages:
    open(os.path.join(OUT, fn), 'w').write(s)
links = ''.join(f'<a href="{fn}" style="display:block;padding:18px 22px;border-radius:20px;background:#FFFFFF;box-shadow:0 14px 40px rgba(11,26,51,.08);text-decoration:none;color:#0B1A33;font:700 18px/1.3 Mukta,sans-serif">{t} ›</a>' for fn, _, t in pages)
idx = f"""<!doctype html><html lang="hi"><head><meta charset="utf-8"><title>VBE — नई वेबसाइट की झलक</title>{HEAD}
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;500&amp;family=Mukta:wght@400;700;800&amp;display=swap"></head>
<body style="margin:0;background:#F7F3EC;font-family:Mukta,sans-serif;color:#1A1F2B"><div style="max-width:720px;margin:0 auto;padding:56px 24px">
<img src="img/app-icon-512.png" alt="VBE" width="72" height="72" style="border-radius:18px">
<div style="margin-top:18px;font:600 12px/1 Mukta,sans-serif;letter-spacing:.22em;color:#8C6A2A">VANDE BHARAT ENTERPRISES · v2</div>
<h1 style="margin:10px 0 6px;font:400 46px/1.05 'Cormorant Garamond',serif;color:#0B1A33">नई वेबसाइट की झलक</h1>
<p style="margin:0 0 28px;font:400 17px/1.6 Mukta,sans-serif;color:#5E6370">यह सिर्फ़ झलक है — सार्वजनिक साइट (site/) विक्रम जी की हाँ के बाद ही बदलेगी। फोटो की जगहें खाली हैं; कहीं भाव नहीं।</p>
<div style="display:flex;flex-direction:column;gap:14px">{links}</div></div></body></html>"""
open(os.path.join(OUT, 'index.html'), 'w').write(idx)
open(os.path.join(OUT, 'README.md'), 'w').write("""# preview/ — नई वेबसाइट की झलक (v2, 13-12-2026)

डिज़ाइन-स्टूडियो का "महँगी कंपनी" वाला रूप, अपने-आप खुलने वाली HTML में। **यह सार्वजनिक नहीं** — GitHub Pages सिर्फ़ `site/` चढ़ाता है।
- `index.html` — सब पेजों की सूची
- `product.html` — सामान-पेज (मोबाइल): लकड़ी / फ़िनिश / सेट चुनना, "कोटेशन माँगें" → WhatsApp 9509553600
- `cover.html`, `card.html`, `logos.html`, `logo-small.html`
- `img/` — favicon 16/32, WhatsApp फोटो, ऐप आइकन

स्रोत: `design/v2-naya-roop/*.dc.html` (Claude Design कैनवास) → `design/v2-naya-roop/v2_preview.py` से बना।
""")
print('ok')

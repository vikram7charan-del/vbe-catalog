#!/usr/bin/env python3
"""HD फोटो → वेबसाइट का छोटा रूप (WebP)।

चलाओ:  python3 v3/photos.py <मॉडल> <HD-फोटो-1> [HD-फोटो-2 …]      (क्रम = स्लाइडर का क्रम, अधिकतम 4)
बनता है: v3/photos/<मॉडल>/<n>-1200.webp (लंबी तरफ़ 1200px, ≤80 KB) + <n>-400.webp (झलक)
और v3/data/catalog.json में उस मॉडल की photos सूची।
⛔ HD फोटो सिर्फ़ Drive (VBE-Photo-Library) में — यहाँ कभी नहीं रखी/commit की जातीं; Drive की फोटो कभी नहीं बदलतीं।
"""
import io, json, os, re, sys
from PIL import Image, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
LIMIT = 80 * 1024


def save(img, path, side, limit):
    im = img.copy()
    im.thumbnail((side, side), Image.LANCZOS)
    for q in range(86, 34, -4):
        b = io.BytesIO()
        im.save(b, "WEBP", quality=q, method=6)
        if b.tell() <= limit:
            open(path, "wb").write(b.getvalue())
            return im.size, b.tell(), q
    raise SystemExit(f"⛔ {path}: 80 KB में नहीं आई")


def main():
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    model, srcs = sys.argv[1], sys.argv[2:]
    assert re.match(r"^\d{2}-\d{2}-\d{2}$", model), "मॉडल नंबर CC-SS-NN"
    assert len(srcs) <= 4, "हर सामान पर अधिकतम 4 फोटो"
    cat_p = os.path.join(HERE, "data", "catalog.json")
    cat = json.load(open(cat_p, encoding="utf-8"))
    it = next((i for i in cat["items"] if i["model"] == model), None)
    assert it, f"{model} catalog.json में नहीं — पहले docs/model-numbers.md और catalog.json में दर्ज करो"
    out = os.path.join(HERE, "photos", model)
    os.makedirs(out, exist_ok=True)
    photos = []
    for n, src in enumerate(srcs, 1):
        img = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
        w, h = img.size
        assert w >= h, f"{src}: खड़ी फोटो — वेबसाइट पर सिर्फ़ आड़ी"
        big = save(img, os.path.join(out, f"{n}-1200.webp"), 1200, LIMIT)
        small = save(img, os.path.join(out, f"{n}-400.webp"), 400, 30 * 1024)
        photos.append({"n": n, "w": big[0][0], "h": big[0][1], "src": os.path.basename(src)})
        print(f"  {model}/{n}: 1200 → {big[0]} {big[1]//1024} KB (q{big[2]}) · 400 → {small[1]//1024} KB")
    it["photos"] = photos
    json.dump(cat, open(cat_p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"✅ {model}: {len(photos)} फोटो")


if __name__ == "__main__":
    main()

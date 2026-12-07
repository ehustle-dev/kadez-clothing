from PIL import Image, ImageOps, ImageEnhance, ImageDraw
from pathlib import Path
import json

src = Path(r"C:\Users\User\Downloads\freeweb-kadez-clothing-files")
root = Path(r"D:\Projects\kadez-clothing\public\images")


def load(p):
    im = ImageOps.exif_transpose(Image.open(p))
    return im.convert("RGB")


def save_jpg(im, path, size=None, quality=88):
    out = im.convert("RGB")
    if size:
        out = out.copy()
        out.thumbnail(size, Image.Resampling.LANCZOS)
    path.parent.mkdir(parents=True, exist_ok=True)
    out.save(path, "JPEG", quality=quality, optimize=True, progressive=True)
    out.save(path.with_suffix(".webp"), "WEBP", quality=82, method=6)
    return out.size


def content_bbox(im, thresh=35, step=2, pad=24):
    pixels = im.load()
    w, h = im.size
    minx, miny, maxx, maxy = w, h, 0, 0
    found = False
    for y in range(0, h, step):
        for x in range(0, w, step):
            r, g, b = pixels[x, y][:3]
            if r + g + b > thresh:
                found = True
                if x < minx:
                    minx = x
                if y < miny:
                    miny = y
                if x > maxx:
                    maxx = x
                if y > maxy:
                    maxy = y
    if not found:
        return (0, 0, w, h)
    return (
        max(0, minx - pad),
        max(0, miny - pad),
        min(w, maxx + pad + 1),
        min(h, maxy + pad + 1),
    )


def square_crop(im, box):
    crop = im.crop(box)
    if crop.size[0] == crop.size[1]:
        return crop
    s = max(crop.size)
    sq = Image.new("RGB", (s, s), (0, 0, 0))
    sq.paste(crop, ((s - crop.size[0]) // 2, (s - crop.size[1]) // 2))
    return sq


def dark_left_hero(tee, out_w=2400, out_h=1350, tee_max=1500, right_pad=80, dark_ratio=0.6):
    canvas = Image.new("RGB", (out_w, out_h), (7, 9, 12))
    t = tee.copy()
    t.thumbnail((tee_max, tee_max), Image.Resampling.LANCZOS)
    ox = out_w - t.size[0] - right_pad
    oy = (out_h - t.size[1]) // 2
    canvas.paste(t, (ox, oy))
    overlay = Image.new("RGBA", (out_w, out_h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    span = int(out_w * dark_ratio)
    for x in range(0, span):
        a = int(205 * (1 - x / span) ** 1.35)
        draw.line([(x, 0), (x, out_h)], fill=(7, 9, 12, a))
    return Image.alpha_composite(canvas.convert("RGBA"), overlay).convert("RGB")


infos = []

circ = load(src / "IMG_7728.jpeg")
crest = square_crop(circ, content_bbox(circ, pad=24))
for name, sz in [("crest-800", 800), ("crest-400", 400), ("crest-200", 200), ("crest-96", 96)]:
    im = crest.copy()
    im.thumbnail((sz, sz), Image.Resampling.LANCZOS)
    p = root / "logo" / f"{name}.png"
    p.parent.mkdir(parents=True, exist_ok=True)
    im.save(p, "PNG", optimize=True)
    im.save(p.with_suffix(".webp"), "WEBP", quality=90, method=6)
    infos.append(name)

ban = load(src / "IMG_7582.jpeg")
lock = ban.crop(content_bbox(ban, pad=20))
for name, width in [("lockup-720", 720), ("lockup-360", 360), ("lockup-180", 180)]:
    im = lock.copy()
    im.thumbnail((width, width * 2), Image.Resampling.LANCZOS)
    p = root / "logo" / f"{name}.png"
    im.save(p, "PNG", optimize=True)
    im.save(p.with_suffix(".webp"), "WEBP", quality=90, method=6)
    infos.append(name)

fav = crest.copy().resize((64, 64), Image.Resampling.LANCZOS)
fav.save(root / "logo" / "favicon-64.png")
fav.resize((32, 32), Image.Resampling.LANCZOS).save(root / "logo" / "favicon-32.png")

products = [
    ("A4A5DA1E-C02D-4757-805A-481A48EE9D4D.jpeg", "cook-islands", "Blue Cook Islands pride tee, back print with island couple, flag and outrigger canoe"),
    ("E8226293-94CA-41B0-B450-4ECB19256695.jpeg", "samoa-warriors", "Royal blue Samoa tee, back print with three tattooed warriors, flag and fale"),
    ("38C63448-525C-4E8C-9F50-C479A4809629.jpeg", "tonga", "Red Tonga chest-print tee with crown, shield and island map"),
    ("7897B674-6EE7-43EB-8518-973B88340108.jpeg", "maori", "White Maori chest-print tee with Tino Rangatiratanga flag and tiki"),
    ("69F1B60E-E2A2-41EC-B26E-88A5570D0117.jpeg", "niue", "Yellow Niue chest-print tee with flag, hibiscus and island coastline"),
    ("ACBF73BD-F053-442B-8A31-4B1E06F956F0.jpeg", "custom-name", "Black tee with custom name option and Pacific fale hem print"),
    ("6579B992-8F22-4493-B260-32733C66D528.jpeg", "samoa-women", "Black Samoa women's design layout with crest, 685 sleeve and fale print"),
]

hero = dark_left_hero(load(src / "E8226293-94CA-41B0-B450-4ECB19256695.jpeg"))
hero = ImageEnhance.Contrast(hero).enhance(1.05)
save_jpg(hero, root / "home" / "hero-samoa-2400.jpg")
save_jpg(hero, root / "home" / "hero-samoa-1200.jpg", (1200, 675))

look_hero = dark_left_hero(load(src / "A4A5DA1E-C02D-4757-805A-481A48EE9D4D.jpeg"), dark_ratio=0.58)
save_jpg(look_hero, root / "home" / "hero-lookbook-2400.jpg")
save_jpg(look_hero, root / "home" / "hero-lookbook-1200.jpg", (1200, 675))

custom_hero = dark_left_hero(load(src / "ACBF73BD-F053-442B-8A31-4B1E06F956F0.jpeg"), dark_ratio=0.58)
save_jpg(custom_hero, root / "custom" / "hero-custom-2400.jpg")
save_jpg(custom_hero, root / "custom" / "hero-custom-1200.jpg", (1200, 675))

story = Image.new("RGB", (2400, 1350), (7, 9, 12))
t4 = lock.copy()
t4.thumbnail((1600, 900), Image.Resampling.LANCZOS)
ox = (2400 - t4.size[0]) // 2 + 280
oy = (1350 - t4.size[1]) // 2
story.paste(t4, (ox, oy))
ov = Image.new("RGBA", (2400, 1350), (0, 0, 0, 0))
d = ImageDraw.Draw(ov)
span = int(2400 * 0.55)
for x in range(0, span):
    a = int(220 * (1 - x / span) ** 1.2)
    d.line([(x, 0), (x, 1350)], fill=(7, 9, 12, a))
story = Image.alpha_composite(story.convert("RGBA"), ov).convert("RGB")
save_jpg(story, root / "home" / "hero-story-2400.jpg")
save_jpg(story, root / "home" / "hero-story-1200.jpg", (1200, 675))

meta_products = []
for fname, slug, alt in products:
    im = load(src / fname)
    im = ImageEnhance.Contrast(im).enhance(1.04)
    im = ImageEnhance.Color(im).enhance(1.05)
    save_jpg(im, root / "lookbook" / f"{slug}-1600.jpg", (1600, 1600))
    save_jpg(im, root / "lookbook" / f"{slug}-800.jpg", (800, 800))
    meta_products.append({"slug": slug, "alt": alt})
    infos.append(slug)

(root / "_meta.json").write_text(
    json.dumps({"products": meta_products, "count": len(infos)}, indent=2),
    encoding="utf-8",
)
print("processed", len(infos))
for p in sorted(root.rglob("*")):
    if p.is_file() and p.suffix.lower() in {".jpg", ".jpeg", ".png", ".webp"}:
        print(f"{p.relative_to(root)} {p.stat().st_size}")

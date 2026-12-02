#!/usr/bin/env python3
"""用 public/icons/brand-icon-source.png 生成所有 App 图标（网页 + Android）。

用法（仓库根目录）：
    python3 -m pip install pillow
    python3 scripts/make-icons.py
"""
import os
from PIL import Image, ImageDraw

CREAM = (251, 239, 202)  # 统一底色（新图奶油色）
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "public/icons/brand-icon-source.png")
RES = os.path.join(ROOT, "android/app/src/main/res")


def load_art():
    im = Image.open(SRC).convert("RGB")
    w, h = im.size
    # 去掉四周纯白留白，取奶油色圆角方块
    px = im.load()
    left, top, right, bottom = w, h, 0, 0
    for y in range(h):
        for x in range(w):
            r, g, b = px[x, y]
            if abs(r - 255) + abs(g - 255) + abs(b - 255) > 12:
                left, top = min(left, x), min(top, y)
                right, bottom = max(right, x), max(bottom, y)
    inset = 13  # 去掉原图圆角外侧的白色抗锯齿边
    return im.crop(
        (
            max(0, left + inset),
            max(0, top + inset),
            min(w, right - inset),
            min(h, bottom - inset),
        )
    )


def fill(art, size, ratio=1.0):
    """奶油底 + 居中等比缩放的图画（ratio<1 时四周留出奶油边）"""
    canvas = Image.new("RGB", (size, size), CREAM)
    inner = int(size * ratio)
    img = art.resize((inner, inner), Image.LANCZOS)
    off = (size - inner) // 2
    canvas.paste(img, (off, off))
    return canvas


def rounded(img, ratio=0.225):
    size = img.width
    mask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(mask).rounded_rectangle(
        [0, 0, size - 1, size - 1], radius=int(size * ratio), fill=255
    )
    out = img.convert("RGBA")
    out.putalpha(mask)
    return out


def circle(img):
    size = img.width
    mask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(mask).ellipse([0, 0, size - 1, size - 1], fill=255)
    out = img.convert("RGBA")
    out.putalpha(mask)
    return out


def main():
    art = load_art()

    if os.path.isdir(RES):
        for d, s in {"mdpi": 48, "hdpi": 72, "xhdpi": 96, "xxhdpi": 144, "xxxhdpi": 192}.items():
            os.makedirs(f"{RES}/mipmap-{d}", exist_ok=True)
            base = fill(art, s, 0.90)
            rounded(base).save(f"{RES}/mipmap-{d}/ic_launcher.png")
            circle(base).save(f"{RES}/mipmap-{d}/ic_launcher_round.png")
        for d, s in {"mdpi": 108, "hdpi": 162, "xhdpi": 216, "xxhdpi": 324, "xxxhdpi": 432}.items():
            os.makedirs(f"{RES}/mipmap-{d}", exist_ok=True)
            fill(art, s, 0.60).convert("RGBA").save(
                f"{RES}/mipmap-{d}/ic_launcher_foreground.png"
            )
        os.makedirs(f"{RES}/values", exist_ok=True)
        with open(f"{RES}/values/ic_launcher_background.xml", "w", encoding="utf-8") as f:
            f.write(
                '<?xml version="1.0" encoding="utf-8"?>\n'
                "<resources>\n"
                '    <color name="ic_launcher_background">#FBEFCA</color>\n'
                "</resources>\n"
            )

    pub = os.path.join(ROOT, "public/icons")
    rounded(fill(art, 512, 0.90)).save(f"{pub}/app-icon-512.png")
    rounded(fill(art, 192, 0.90)).save(f"{pub}/app-icon-192.png")
    rounded(fill(art, 180, 0.90)).save(f"{pub}/app-icon-180.png")
    maskable = Image.new("RGBA", (512, 512), CREAM + (255,))
    inner = rounded(fill(art, 410, 0.90))
    maskable.paste(inner, (51, 51), inner)
    maskable.save(f"{pub}/app-icon-maskable-512.png")
    for s in (180, 192, 512):
        Image.open(f"{pub}/app-icon-{s}.png").convert("RGBA").save(
            f"{pub}/app-icon-{s}.webp", "WEBP", quality=92
        )
    Image.open(f"{pub}/app-icon-maskable-512.png").convert("RGBA").save(
        f"{pub}/app-icon-maskable-512.webp", "WEBP", quality=92
    )
    print("[icons] done")


if __name__ == "__main__":
    main()

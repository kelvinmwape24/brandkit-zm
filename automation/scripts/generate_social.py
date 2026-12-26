"""
BrandKit ZM — Bulk Social Media Post Generator
Generates 1080x1080 (square) and 1080x1920 (story) PNGs from products.csv.
Run from repo root: python automation/scripts/generate_social.py
"""
import os
import pandas as pd
from PIL import Image, ImageDraw, ImageFont

BASE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CSV_PATH = os.path.join(BASE, "automation", "data", "products.csv")
OUT_DIR = os.path.join(BASE, "exports", "social")
os.makedirs(OUT_DIR, exist_ok=True)

FONT_CANDIDATES = [
    r"C:\Windows\Fonts\segoeuib.ttf",
    r"C:\Windows\Fonts\arialbd.ttf",
    r"C:\Windows\Fonts\arial.ttf",
]

def load_font(size):
    for path in FONT_CANDIDATES:
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size)
            except Exception:
                pass
    return ImageFont.load_default()

def hex_to_rgb(hex_color):
    h = str(hex_color).strip().lstrip("#")
    if len(h) != 6:
        h = "1E3A8A"
    return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))

def text_center(draw, y, text, font, fill, width):
    bbox = draw.textbbox((0, 0), text, font=font)
    tw = bbox[2] - bbox[0]
    draw.text(((width - tw) / 2, y), text, font=font, fill=fill)
    return y + (bbox[3] - bbox[1]) + 24

def make_post(row, width, height):
    bg = hex_to_rgb(row.get("colour_hex", "#1E3A8A"))
    img = Image.new("RGB", (width, height), bg)
    draw = ImageDraw.Draw(img)

    accent = tuple(min(255, c + 35) for c in bg)
    for r in range(200, 900, 180):
        draw.ellipse([width - r, -r, width + r, r], outline=accent, width=3)

    band_h = int(height * 0.17)
    draw.rectangle([0, 0, width, band_h], fill=tuple(max(0, c - 25) for c in bg))

    s = width / 1080
    f_biz = load_font(int(58 * s))
    f_tag = load_font(int(30 * s))
    f_prod = load_font(int(80 * s))
    f_price = load_font(int(104 * s))
    f_small = load_font(int(32 * s))

    text_center(draw, int(24 * s), str(row["business_name"]), f_biz, (255, 255, 255), width)
    text_center(draw, int(92 * s), str(row.get("tagline", "")), f_tag, (220, 225, 235), width)

    y_prod = int(height * 0.30)
    draw.rectangle([int(width * 0.08), y_prod - 16 * s, int(width * 0.92), y_prod - 12 * s], fill=(255, 255, 255))
    text_center(draw, y_prod + 8 * s, str(row["product"]), f_prod, (255, 255, 255), width)

    price_text = str(row["price"])
    if not price_text.upper().startswith("K"):
        price_text = "K" + price_text
    pw = int(width * 0.56)
    ph = int(height * 0.145)
    px = (width - pw) // 2
    py = int(height * 0.50)
    draw.rounded_rectangle([px, py, px + pw, py + ph], radius=int(36 * s), fill=(255, 255, 255))
    bbox = draw.textbbox((0, 0), price_text, font=f_price)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    draw.text(((width - tw) / 2, py + (ph - th) / 2 - bbox[1]), price_text, font=f_price, fill=bg)

    cta = f"Call / WhatsApp: {row.get('phone', '')}"
    text_center(draw, int(height * 0.72), cta, f_small, (255, 255, 255), width)

    footer_h = int(68 * s)
    draw.rectangle([0, height - footer_h, width, height], fill=(18, 22, 30))
    text_center(draw, height - footer_h + int(18 * s), "BrandKit ZM • Proudly Zambian", load_font(int(26 * s)), (255, 255, 255), width)

    return img

def main():
    df = pd.read_csv(CSV_PATH)
    count = 0
    for idx, row in df.iterrows():
        safe_biz = str(row["business_name"]).replace(" ", "_")
        safe_prod = str(row["product"]).replace(" ", "_").replace("/", "-")
        for w, h, label in [(1080, 1080, "square"), (1080, 1920, "story")]:
            img = make_post(row, w, h)
            out = os.path.join(OUT_DIR, f"{idx+1:02d}_{safe_biz}_{safe_prod}_{label}.png")
            img.save(out, "PNG")
            count += 1
            print(f"Saved: {out}")
    print(f"\nDone. Generated {count} images in {OUT_DIR}")

if __name__ == "__main__":
    main()

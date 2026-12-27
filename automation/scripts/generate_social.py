"""
BrandKit ZM — Kelvin Mwape Portfolio Social Generator
Uses real photos from assets/photos/ and real contact details.
"""
import os
import pandas as pd
from PIL import Image, ImageDraw, ImageFont, ImageOps

BASE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CSV_PATH = os.path.join(BASE, "automation", "data", "products.csv")
OUT_DIR = os.path.join(BASE, "exports", "social")
LOGO_PATH = os.path.join(BASE, "assets", "logo", "abc-logo-white.png")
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
    return y + (bbox[3] - bbox[1]) + 20

def add_photo(img, photo_path, box, radius=40):
    if not photo_path or not os.path.exists(photo_path):
        return
    x1, y1, x2, y2 = box
    w, h = x2 - x1, y2 - y1
    try:
        photo = Image.open(photo_path).convert("RGB")
        photo = ImageOps.fit(photo, (w, h), method=Image.LANCZOS)
        mask = Image.new("L", (w, h), 0)
        ImageDraw.Draw(mask).rounded_rectangle([0, 0, w, h], radius=radius, fill=255)
        img.paste(photo, (x1, y1), mask)
    except Exception as e:
        print(f"Photo skip ({photo_path}): {e}")

def make_post(row, width, height, template_path=None):
    if template_path and os.path.exists(template_path):
        img = Image.open(template_path).convert("RGB")
        if img.size != (width, height):
            img = img.resize((width, height))
    else:
        bg = hex_to_rgb(row.get("colour_hex", "#1E3A8A"))
        img = Image.new("RGB", (width, height), bg)

    s = width / 1080

    # Photo frame (upper-center / right)
    photo_path = os.path.join(BASE, str(row.get("photo_path", ""))) if row.get("photo_path") else None
    if height > width:
        # Story: larger photo top
        box = (int(width * 0.12), int(height * 0.22), int(width * 0.88), int(height * 0.52))
    else:
        # Square: photo bottom-center
        box = (int(width * 0.20), int(height * 0.60), int(width * 0.80), int(height * 0.78))
    add_photo(img, photo_path, box, radius=int(36 * s))

    draw = ImageDraw.Draw(img)
    f_tag = load_font(int(26 * s))
    f_prod = load_font(int(72 * s))
    f_price = load_font(int(88 * s))
    f_small = load_font(int(28 * s))
    f_footer = load_font(int(24 * s))

    # Tagline under header
    text_center(draw, int(height * 0.185), str(row.get("brand_tagline", "")).upper(), f_tag, (245, 158, 11), width)

    # Product title
    text_center(draw, int(height * 0.27), str(row["product"]), f_prod, (255, 255, 255), width)

    # Price pill
    price_text = str(row["price"])
    if not price_text.upper().startswith("K"):
        price_text = "K" + price_text
    pw = int(width * 0.44)
    ph = int(height * 0.11)
    px = (width - pw) // 2
    py = int(height * 0.39)
    draw.rounded_rectangle([px, py, px + pw, py + ph], radius=int(28 * s), fill=(255, 255, 255))
    bbox = draw.textbbox((0, 0), price_text, font=f_price)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    draw.text(((width - tw) / 2, py + (ph - th) / 2 - bbox[1]), price_text, font=f_price, fill=hex_to_rgb(row.get("colour_hex", "#1E3A8A")))

    # Footer with real phone + email
    footer_y = height - int(140 * s)
    text_center(draw, footer_y, f"Tel / WhatsApp: {row.get('phone', '')}", f_small, (255, 255, 255), width)
    text_center(draw, footer_y + int(40 * s), f"Email: {row.get('email', '')}", f_footer, (220, 225, 235), width)
    text_center(draw, height - int(46 * s), "Kelvin Mwape • Kabwe, Zambia", f_footer, (245, 158, 11), width)

    return img

def main():
    df = pd.read_csv(CSV_PATH)
    templates = {
        "square": os.path.join(BASE, "assets", "social", "template_square.png"),
        "story": os.path.join(BASE, "assets", "social", "template_story.png"),
    }
    count = 0
    for idx, row in df.iterrows():
        safe_prod = str(row["product"]).replace(" ", "_").replace("/", "-").replace("•", "")
        for w, h, label in [(1080, 1080, "square"), (1080, 1920, "story")]:
            img = make_post(row, w, h, templates[label])
            out = os.path.join(OUT_DIR, f"{idx+1:02d}_KelvinMwape_{safe_prod}_{label}.png")
            img.save(out, "PNG")
            count += 1
            print(f"Saved: {out}")
    print(f"\nDone. Generated {count} images in {OUT_DIR}")

if __name__ == "__main__":
    main()

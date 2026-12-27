"""
BrandKit ZM — Bulk Social Media Post Generator (Logo + Template Aware)
"""
import os
import pandas as pd
from PIL import Image, ImageDraw, ImageFont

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
    return y + (bbox[3] - bbox[1]) + 24

def make_post(row, width, height, template_path=None):
    if template_path and os.path.exists(template_path):
        img = Image.open(template_path).convert("RGB")
        if img.size != (width, height):
            img = img.resize((width, height))
    else:
        bg = hex_to_rgb(row.get("colour_hex", "#1E3A8A"))
        img = Image.new("RGB", (width, height), bg)

    # Paste logo into header band
    if os.path.exists(LOGO_PATH):
        logo = Image.open(LOGO_PATH).convert("RGBA")
        lw = int(width * 0.42)
        lh = int(logo.height * (lw / logo.width))
        logo = logo.resize((lw, lh), Image.LANCZOS)
        # Make header band match logo background slightly or blend nicely
        img.paste(logo, (int(width * 0.29), int(height * 0.025)), logo)

    draw = ImageDraw.Draw(img)
    s = width / 1080

    f_tag = load_font(int(26 * s))
    f_prod = load_font(int(78 * s))
    f_price = load_font(int(104 * s))
    f_small = load_font(int(30 * s))

    # Tagline just under header
    text_center(draw, int(height * 0.185), str(row.get("tagline", "")).upper(), f_tag, (245, 158, 11), width)

    # Product
    text_center(draw, int(height * 0.30), str(row["product"]), f_prod, (255, 255, 255), width)

    # Price pill
    price_text = str(row["price"])
    if not price_text.upper().startswith("K"):
        price_text = "K" + price_text
    pw = int(width * 0.54)
    ph = int(height * 0.13)
    px = (width - pw) // 2
    py = int(height * 0.48)
    draw.rounded_rectangle([px, py, px + pw, py + ph], radius=int(34 * s), fill=(255, 255, 255))
    bbox = draw.textbbox((0, 0), price_text, font=f_price)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    draw.text(((width - tw) / 2, py + (ph - th) / 2 - bbox[1]), price_text, font=f_price, fill=hex_to_rgb(row.get("colour_hex", "#1E3A8A")))

    # CTA
    text_center(draw, int(height * 0.69), f"Call / WhatsApp: {row.get('phone', '')}", f_small, (255, 255, 255), width)
    text_center(draw, height - int(64 * s), "BrandKit ZM • Proudly Zambian", load_font(int(24 * s)), (220, 225, 235), width)

    return img

def main():
    df = pd.read_csv(CSV_PATH)
    templates = {
        "square": os.path.join(BASE, "assets", "social", "template_square.png"),
        "story": os.path.join(BASE, "assets", "social", "template_story.png"),
    }
    count = 0
    for idx, row in df.iterrows():
        safe_biz = str(row["business_name"]).replace(" ", "_")
        safe_prod = str(row["product"]).replace(" ", "_").replace("/", "-")
        for w, h, label in [(1080, 1080, "square"), (1080, 1920, "story")]:
            img = make_post(row, w, h, templates[label])
            out = os.path.join(OUT_DIR, f"{idx+1:02d}_{safe_biz}_{safe_prod}_{label}.png")
            img.save(out, "PNG")
            count += 1
            print(f"Saved: {out}")
    print(f"\nDone. Generated {count} images in {OUT_DIR}")

if __name__ == "__main__":
    main()

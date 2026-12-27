"""
BrandKit ZM — Master Template Generator
Creates 1080x1080 (square) and 1080x1920 (story) PNG background templates.
Run: python automation/scripts/make_templates.py
"""
import os
from PIL import Image, ImageDraw, ImageFilter

BASE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT_DIR = os.path.join(BASE, "assets", "social")
os.makedirs(OUT_DIR, exist_ok=True)

NAVY = (30, 58, 138)       # #1E3A8A
DEEP = (15, 23, 42)        # #0F172A
AMBER = (245, 158, 11)     # #F59E0B
WHITE = (255, 255, 255)

def vertical_gradient(width, height, top_color, bottom_color):
    base = Image.new("RGB", (width, height), top_color)
    draw = ImageDraw.Draw(base)
    for y in range(height):
        t = y / max(1, height - 1)
        r = int(top_color[0] * (1 - t) + bottom_color[0] * t)
        g = int(top_color[1] * (1 - t) + bottom_color[1] * t)
        b = int(top_color[2] * (1 - t) + bottom_color[2] * t)
        draw.line([(0, y), (width, y)], fill=(r, g, b))
    return base

def draw_glow(img, cx, cy, radius, color, alpha=45):
    overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    odraw = ImageDraw.Draw(overlay)
    odraw.ellipse([cx - radius, cy - radius, cx + radius, cy + radius], fill=color + (alpha,))
    overlay = overlay.filter(ImageFilter.GaussianBlur(radius // 2))
    img.paste(overlay, (0, 0), overlay)

def build_template(width, height, out_path):
    # 1. Navy -> Deep Slate gradient
    img = vertical_gradient(width, height, NAVY, DEEP).convert("RGBA")

    # 2. Soft amber glows top-right & bottom-left
    draw_glow(img, int(width * 0.88), int(height * 0.10), int(width * 0.45), AMBER, alpha=50)
    draw_glow(img, int(width * 0.10), int(height * 0.92), int(width * 0.40), (56, 189, 248), alpha=35)

    # 3. Geometric diagonal lines (subtle texture)
    tex = Image.new("RGBA", img.size, (0, 0, 0, 0))
    tdraw = ImageDraw.Draw(tex)
    step = 120
    for x in range(-height, width, step):
        tdraw.line([(x, 0), (x + height, height)], fill=(255, 255, 255, 14), width=3)
    img.paste(tex, (0, 0), tex)

    draw = ImageDraw.Draw(img)

    # 4. Top dark header band
    header_h = int(height * 0.165) if height == width else int(height * 0.12)
    band = Image.new("RGBA", (width, header_h), DEEP + (215,))
    img.paste(band, (0, 0), band)

    # 5. Amber accent strip below header
    accent_y = header_h
    accent_h = max(8, int(10 * (width / 1080)))
    draw.rectangle([0, accent_y, width, accent_y + accent_h], fill=AMBER + (255,))

    # 6. Corner brand frame lines
    margin = int(28 * (width / 1080))
    draw.rectangle([margin, accent_y + margin, width - margin, height - margin],
                   outline=(255, 255, 255, 28), width=2)

    # 7. Save
    img.convert("RGB").save(out_path, "PNG")
    print(f"Saved template: {out_path} ({width}x{height})")

def main():
    build_template(1080, 1080, os.path.join(OUT_DIR, "template_square.png"))
    build_template(1080, 1920, os.path.join(OUT_DIR, "template_story.png"))

if __name__ == "__main__":
    main()

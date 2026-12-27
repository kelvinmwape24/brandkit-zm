"""
BrandKit ZM — ABC Hardware Logo Suite Generator
Creates primary, white, and mark-only SVG logos + high-res PNGs.
"""
import os
from PIL import Image, ImageDraw, ImageFont

BASE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LOGO_DIR = os.path.join(BASE, "assets", "logo")
os.makedirs(LOGO_DIR, exist_ok=True)

NAVY = (30, 58, 138)
AMBER = (245, 158, 11)
WHITE = (255, 255, 255)

def make_logo_svg(color_wordmark="#FFFFFF", mark_fill="#F59E0B", bg_hex="#1E3A8A"):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 180" width="600" height="180">
  <rect width="600" height="180" fill="{bg_hex}"/>
  <!-- Geometric A / House Mark -->
  <polygon points="90,140 140,40 190,140" fill="{mark_fill}"/>
  <polygon points="115,140 140,88 165,140" fill="{bg_hex}"/>
  <rect x="132" y="112" width="16" height="28" fill="{mark_fill}"/>
  <!-- Wordmark -->
  <text x="215" y="95" font-family="Segoe UI, Arial, sans-serif" font-weight="800" font-size="52" fill="{color_wordmark}">ABC HARDWARE</text>
  <text x="217" y="128" font-family="Segoe UI, Arial, sans-serif" font-weight="400" font-size="22" fill="{mark_fill}" letter-spacing="2">BUILDING ZAMBIA TOGETHER</text>
</svg>'''

def make_mark_svg(mark_fill="#F59E0B", cut_hex="#1E3A8A"):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200" width="200" height="200">
  <polygon points="40,165 100,35 160,165" fill="{mark_fill}"/>
  <polygon points="70,165 100,98 130,165" fill="{cut_hex}"/>
  <rect x="90" y="128" width="20" height="37" fill="{mark_fill}"/>
</svg>'''

def main():
    svgs = {
        "abc-logo-primary.svg": make_logo_svg(WHITE, "#F59E0B", "#1E3A8A"),
        "abc-logo-white.svg": make_logo_svg("#1E3A8A", "#F59E0B", "#FFFFFF"),
        "abc-logo-dark.svg": make_logo_svg(WHITE, "#F59E0B", "#0F172A"),
        "abc-logo-mark.svg": make_mark_svg("#F59E0B", "#1E3A8A"),
    }
    for name, content in svgs.items():
        path = os.path.join(LOGO_DIR, name)
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"Saved SVG: {path}")

    # Convert to PNG using cairosvg if available
    try:
        import cairosvg
        for name in svgs:
            svg_path = os.path.join(LOGO_DIR, name)
            png_path = svg_path.replace(".svg", ".png")
            cairosvg.svg2png(url=svg_path, write_to=png_path, output_width=1200)
            print(f"Saved PNG: {png_path}")
    except Exception as e:
        print(f"CairoSVG fallback note: {e}")
        print("Use Inkscape to export PNGs if needed.")

if __name__ == "__main__":
    main()

"""
BrandKit ZM — Kelvin Mwape Print Collateral Generator
Creates print-ready PDFs (Business Cards 85x55mm + 3mm bleed, A5 Flyer 148x210mm + bleed).
Run: python automation/scripts/generate_cards.py
"""
import os
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor

BASE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT_DIR = os.path.join(BASE, "exports", "print")
os.makedirs(OUT_DIR, exist_ok=True)

NAVY = HexColor("#1E3A8A")
DEEP = HexColor("#0F172A")
AMBER = HexColor("#F59E0B")
WHITE = HexColor("#FFFFFF")
LIGHT = HexColor("#E2E8F0")

def draw_business_card(c, x, y):
    W, H = 85 * mm, 55 * mm
    BLEED = 3 * mm
    # Bleed background
    c.setFillColor(NAVY)
    c.rect(x - BLEED, y - BLEED, W + 2*BLEED, H + 2*BLEED, fill=1, stroke=0)

    # Dark top band
    c.setFillColor(DEEP)
    c.rect(x - BLEED, y + H - 16*mm, W + 2*BLEED, 16*mm + BLEED, fill=1, stroke=0)

    # Amber accent line
    c.setFillColor(AMBER)
    c.rect(x - BLEED, y + H - 17.5*mm, W + 2*BLEED, 1.5*mm, fill=1, stroke=0)

    # Name & Title
    c.setFillColor(WHITE)
    c.setFont("Helvetica-Bold", 13)
    c.drawString(x + 6*mm, y + H - 11*mm, "KELVIN MWAPE")
    c.setFont("Helvetica", 7.5)
    c.setFillColor(AMBER)
    c.drawString(x + 6*mm, y + H - 15.5*mm, "GRAPHIC DESIGNER | SOFTWARE & AUTOMATION")

    # Contact details
    c.setFillColor(WHITE)
    c.setFont("Helvetica-Bold", 8)
    c.drawString(x + 6*mm, y + 24*mm, "BrandKit ZM • CivicDesign ZM")
    c.setFont("Helvetica", 7.5)
    c.setFillColor(LIGHT)
    c.drawString(x + 6*mm, y + 18*mm, "Tel / WhatsApp: 0772 662 225")
    c.drawString(x + 6*mm, y + 13*mm, "Email: mwapekelvin18@gmail.com")
    c.drawString(x + 6*mm, y + 8*mm, "Kabwe, Central Province, Zambia")
    c.drawString(x + 6*mm, y + 3.5*mm, "kelvinmwape24.github.io")

    # Amber accent corner bar
    c.setFillColor(AMBER)
    c.rect(x + W - 5*mm, y - BLEED, 5*mm, H + 2*BLEED, fill=1, stroke=0)

def draw_a5_flyer(c):
    W, H = 210 * mm, 297 * mm  # A4 page holding A5 flyer centered (or scale)
    # Full A4 poster layout
    c.setFillColor(NAVY)
    c.rect(0, 0, W, H, fill=1, stroke=0)

    # Dark header
    c.setFillColor(DEEP)
    c.rect(0, H - 55*mm, W, 55*mm, fill=1, stroke=0)
    c.setFillColor(AMBER)
    c.rect(0, H - 58*mm, W, 3*mm, fill=1, stroke=0)

    c.setFillColor(WHITE)
    c.setFont("Helvetica-Bold", 24)
    c.drawCentredString(W/2, H - 28*mm, "BRANDKIT ZM")
    c.setFont("Helvetica", 11)
    c.setFillColor(AMBER)
    c.drawCentredString(W/2, H - 38*mm, "GRAPHIC DESIGN • BRAND SYSTEMS • AUTOMATION")

    c.setFillColor(WHITE)
    c.setFont("Helvetica-Bold", 18)
    c.drawCentredString(W/2, H - 78*mm, "Professional Brand Kits for Zambian SMEs")

    c.setFont("Helvetica", 12)
    c.setFillColor(LIGHT)
    lines = [
        "• Logo suite (SVG + PNG) & colour system",
        "• Social media templates (bulk generated via Python)",
        "• Print collateral: business cards, flyers, receipts, price lists",
        "• ID card bulk generator & institutional signage",
        "• Bundled with software (KMStock POS, Queue Systems)",
    ]
    yy = H - 98*mm
    for line in lines:
        c.drawString(25*mm, yy, line)
        yy -= 10*mm

    # Pricing tiers box
    c.setFillColor(DEEP)
    c.roundRect(20*mm, 95*mm, W - 40*mm, 60*mm, 6*mm, fill=1, stroke=0)
    c.setFillColor(AMBER)
    c.setFont("Helvetica-Bold", 13)
    c.drawCentredString(W/2, 145*mm, "PACKAGES")
    c.setFillColor(WHITE)
    c.setFont("Helvetica", 11)
    c.drawString(30*mm, 133*mm, "Starter Brand Kit: K2,500")
    c.drawString(30*mm, 123*mm, "Standard Brand Kit: K4,500")
    c.drawString(30*mm, 113*mm, "Automated BrandKit: K6,000")
    c.drawString(30*mm, 103*mm, "Institutional / CivicDesign: From K8,500")

    # Contact footer
    c.setFillColor(AMBER)
    c.rect(0, 0, W, 42*mm, fill=1, stroke=0)
    c.setFillColor(DEEP)
    c.setFont("Helvetica-Bold", 13)
    c.drawCentredString(W/2, 27*mm, "KELVIN MWAPE")
    c.setFont("Helvetica", 10)
    c.drawCentredString(W/2, 19*mm, "Tel / WhatsApp: 0772 662 225  |  mwapekelvin18@gmail.com")
    c.drawCentredString(W/2, 11*mm, "Kabwe, Zambia  |  kelvinmwape24.github.io")

def main():
    # Business cards PDF
    cards_pdf = os.path.join(OUT_DIR, "kelvin_mwape_business_cards.pdf")
    c = canvas.Canvas(cards_pdf, pagesize=(210*mm, 297*mm))
    # Place 6 business cards on one A4 sheet (2 cols x 3 rows)
    for i in range(6):
        col = i % 2
        row = i // 2
        x = 20*mm + col * (85*mm + 15*mm)
        y = 210*mm - row * (55*mm + 20*mm)
        draw_business_card(c, x, y)
    c.save()
    print(f"Saved: {cards_pdf}")

    # A4/A5 flyer PDF
    flyer_pdf = os.path.join(OUT_DIR, "brandkit_zm_flyer.pdf")
    c2 = canvas.Canvas(flyer_pdf, pagesize=(210*mm, 297*mm))
    draw_a5_flyer(c2)
    c2.save()
    print(f"Saved: {flyer_pdf}")

if __name__ == "__main__":
    main()

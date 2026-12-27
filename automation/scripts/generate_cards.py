"""
BrandKit ZM — Kelvin Mwape Print Collateral Generator
Creates print-ready PDFs: Business Cards (85x55mm + 3mm bleed) and BrandKit ZM Flyer (A4).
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
    c.drawString(x + 6*mm, y + H - 10.5*mm, "KELVIN MWAPE")
    c.setFont("Helvetica", 7.5)
    c.setFillColor(AMBER)
    c.drawString(x + 6*mm, y + H - 15*mm, "GRAPHIC DESIGNER | SOFTWARE & AUTOMATION")

    # Contact details
    c.setFillColor(WHITE)
    c.setFont("Helvetica-Bold", 8.5)
    c.drawString(x + 6*mm, y + 24*mm, "BrandKit ZM • CivicDesign ZM")
    c.setFont("Helvetica", 7.5)
    c.setFillColor(LIGHT)
    c.drawString(x + 6*mm, y + 18*mm, "Tel / WhatsApp: 0772 662 225")
    c.drawString(x + 6*mm, y + 13*mm, "Email: mwapekelvin18@gmail.com")
    c.drawString(x + 6*mm, y + 8*mm, "Kabwe, Central Province, Zambia")
    c.drawString(x + 6*mm, y + 3.5*mm, "kelvinmwape24.github.io")

    # Amber corner bar
    c.setFillColor(AMBER)
    c.rect(x + W - 5*mm, y - BLEED, 5*mm, H + 2*BLEED, fill=1, stroke=0)

def draw_flyer(c):
    W, H = 210 * mm, 297 * mm
    c.setFillColor(NAVY)
    c.rect(0, 0, W, H, fill=1, stroke=0)

    c.setFillColor(DEEP)
    c.rect(0, H - 58*mm, W, 58*mm, fill=1, stroke=0)
    c.setFillColor(AMBER)
    c.rect(0, H - 61*mm, W, 3*mm, fill=1, stroke=0)

    c.setFillColor(WHITE)
    c.setFont("Helvetica-Bold", 26)
    c.drawCentredString(W/2, H - 30*mm, "BRANDKIT ZM")
    c.setFont("Helvetica", 11)
    c.setFillColor(AMBER)
    c.drawCentredString(W/2, H - 40*mm, "GRAPHIC DESIGN • BRAND SYSTEMS • AUTOMATION")

    c.setFillColor(WHITE)
    c.setFont("Helvetica-Bold", 18)
    c.drawCentredString(W/2, H - 82*mm, "Professional Brand Kits for Zambian SMEs")

    c.setFont("Helvetica", 12)
    c.setFillColor(LIGHT)
    lines = [
        "• Logo suite (SVG + PNG) & colour system",
        "• Social media templates (bulk generated via Python)",
        "• Print collateral: business cards, flyers, receipts, price lists",
        "• ID card bulk generator & institutional signage",
        "• Bundled with software (KMStock POS, Queue Systems)",
    ]
    yy = H - 102*mm
    for line in lines:
        c.drawString(25*mm, yy, line)
        yy -= 10.5*mm

    # Pricing box
    c.setFillColor(DEEP)
    c.roundRect(20*mm, 92*mm, W - 40*mm, 66*mm, 6*mm, fill=1, stroke=0)
    c.setFillColor(AMBER)
    c.setFont("Helvetica-Bold", 14)
    c.drawCentredString(W/2, 146*mm, "PACKAGES")
    c.setFillColor(WHITE)
    c.setFont("Helvetica", 11.5)
    c.drawString(30*mm, 134*mm, "Starter Brand Kit: K2,500")
    c.drawString(30*mm, 123*mm, "Standard Brand Kit: K4,500")
    c.drawString(30*mm, 112*mm, "Automated BrandKit: K6,000")
    c.drawString(30*mm, 101*mm, "Institutional / CivicDesign: From K8,500")

    # Footer
    c.setFillColor(AMBER)
    c.rect(0, 0, W, 44*mm, fill=1, stroke=0)
    c.setFillColor(DEEP)
    c.setFont("Helvetica-Bold", 14)
    c.drawCentredString(W/2, 29*mm, "KELVIN MWAPE")
    c.setFont("Helvetica", 10.5)
    c.drawCentredString(W/2, 20*mm, "Tel / WhatsApp: 0772 662 225  |  mwapekelvin18@gmail.com")
    c.drawCentredString(W/2, 12*mm, "Kabwe, Zambia  |  kelvinmwape24.github.io")

def main():
    cards_pdf = os.path.join(OUT_DIR, "kelvin_mwape_business_cards.pdf")
    c = canvas.Canvas(cards_pdf, pagesize=(210*mm, 297*mm))
    for i in range(6):
        col = i % 2
        row = i // 2
        x = 20*mm + col * (85*mm + 15*mm)
        y = 215*mm - row * (55*mm + 20*mm)
        draw_business_card(c, x, y)
    c.save()
    print(f"Saved: {cards_pdf}")

    flyer_pdf = os.path.join(OUT_DIR, "brandkit_zm_flyer.pdf")
    c2 = canvas.Canvas(flyer_pdf, pagesize=(210*mm, 297*mm))
    draw_flyer(c2)
    c2.save()
    print(f"Saved: {flyer_pdf}")

if __name__ == "__main__":
    main()

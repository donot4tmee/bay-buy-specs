from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt


ROOT = Path(__file__).resolve().parent
OUT = ROOT / "Pitch Deck.pptx"

NAVY = RGBColor(11, 31, 51)
TEAL = RGBColor(25, 179, 155)
CORAL = RGBColor(255, 121, 89)
BLUE = RGBColor(77, 150, 255)
CREAM = RGBColor(247, 247, 242)
WHITE = RGBColor(255, 255, 255)
INK = RGBColor(31, 45, 61)
GRAY = RGBColor(110, 125, 139)
LIGHT = RGBColor(230, 236, 239)
AMBER = RGBColor(241, 177, 67)

PRIMARY = "Aptos"
SECONDARY = "Arial"


def set_slide_bg(slide, color):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_text(slide, text, x, y, w, h, size=20, color=INK, bold=False,
             font=PRIMARY, align=PP_ALIGN.LEFT):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.clear()
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.alignment = align
    r = p.runs[0]
    r.font.name = font
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.color.rgb = color
    return box


def add_title(slide, title, eyebrow=None):
    if eyebrow:
        add_text(slide, eyebrow.upper(), 0.65, 0.35, 12.0, 0.28, 11, TEAL, True)
    add_text(slide, title, 0.65, 0.68, 12.0, 0.65, 32, NAVY, True)
    line = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(0.65), Inches(1.38), Inches(1.1), Inches(0.06)
    )
    line.fill.solid()
    line.fill.fore_color.rgb = TEAL
    line.line.fill.background()


def add_footer(slide, text):
    add_text(slide, text, 0.65, 7.05, 12.0, 0.22, 9, GRAY, False, SECONDARY)


def add_card(slide, x, y, w, h, fill=WHITE, radius=True):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE,
        Inches(x), Inches(y), Inches(w), Inches(h)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill
    shape.line.fill.background()
    return shape


def add_pill(slide, text, x, y, w, fill=TEAL, color=WHITE):
    pill = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(0.38)
    )
    pill.fill.solid()
    pill.fill.fore_color.rgb = fill
    pill.line.fill.background()
    add_text(slide, text, x, y + 0.03, w, 0.28, 12, color, True, PRIMARY, PP_ALIGN.CENTER)


prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
blank = prs.slide_layouts[6]

# 1. Project name
slide = prs.slides.add_slide(blank)
set_slide_bg(slide, NAVY)
add_text(slide, "BAY-BUY", 0.75, 0.75, 7.4, 0.65, 40, WHITE, True)
add_text(slide, "Local groceries. One clear basket.", 0.75, 1.48, 7.7, 0.65, 24, TEAL, True)
add_text(slide, "Baybay residents and local businesses, connected through a practical grocery marketplace.",
         0.75, 2.25, 7.2, 1.05, 20, WHITE, False)
add_card(slide, 9.2, 0.8, 3.25, 4.9, RGBColor(18, 48, 73))
add_text(slide, "BB", 9.55, 1.25, 2.55, 1.45, 54, TEAL, True, PRIMARY, PP_ALIGN.CENTER)
add_text(slide, "WEB + ANDROID", 9.55, 3.05, 2.55, 0.45, 14, WHITE, True, PRIMARY, PP_ALIGN.CENTER)
add_text(slide, "React · Kotlin · Supabase", 9.55, 3.65, 2.55, 0.75, 16, LIGHT, False, SECONDARY, PP_ALIGN.CENTER)
add_card(slide, 0.75, 5.62, 7.4, 0.82, RGBColor(20, 49, 69))
add_text(slide, "TEAM CONTACT", 1.0, 5.82, 1.45, 0.24, 11, AMBER, True)
add_text(slide, "Baybay Local Commerce Team  |  Email: not documented",
         2.48, 5.78, 5.35, 0.32, 15, WHITE, False)
add_footer(slide, "Bay-Buy approved project identity; team contact gap documented.")

# 2. Problem
slide = prs.slides.add_slide(blank)
set_slide_bg(slide, CREAM)
add_title(slide, "Local buying is fragmented", "The problem")

add_card(slide, 0.65, 1.72, 3.5, 4.55, WHITE)
add_text(slide, "48.8%", 0.95, 2.05, 2.9, 0.72, 38, TEAL, True)
add_text(slide, "of Philippine households had internet access in 2024.",
         0.95, 2.82, 2.75, 0.72, 18, INK, True)
add_text(slide, "67.3%", 0.95, 3.85, 2.9, 0.72, 38, BLUE, True)
add_text(slide, "of people aged 10+ used internet at any location.",
         0.95, 4.62, 2.75, 0.72, 18, INK, True)
add_text(slide, "Access supports, but does not prove, Bay-Buy adoption.",
         0.95, 5.58, 2.75, 0.48, 12, GRAY, False)

add_card(slide, 4.45, 1.72, 3.75, 4.55, NAVY)
add_text(slide, "The practical gap", 4.82, 2.08, 3.0, 0.45, 22, WHITE, True)
add_text(slide, "• Disconnected store information\n• Uncertain product availability\n• Unclear order status\n• Exact addresses need privacy",
         4.82, 2.75, 3.0, 2.55, 18, WHITE, False)
add_pill(slide, "BAYBAY SERVICE AREA", 4.82, 5.48, 2.65, TEAL)

add_card(slide, 8.52, 1.72, 4.12, 4.55, WHITE)
add_text(slide, "Adoption signal", 8.88, 2.08, 3.35, 0.45, 22, NAVY, True)
add_text(slide, "57.4%", 8.88, 2.72, 3.2, 0.75, 38, CORAL, True)
add_text(slide, "of monthly retail payment volume was digital in 2024.",
         8.88, 3.50, 3.2, 0.8, 18, INK, True)
add_text(slide, "Yet readiness is incomplete; local demand still requires validation.",
         8.88, 4.78, 3.2, 0.82, 15, GRAY, False)
add_footer(slide, "Sources: Philippine Statistics Authority (2025); Bangko Sentral ng Pilipinas (2025).")

# 3. Solution
slide = prs.slides.add_slide(blank)
set_slide_bg(slide, CREAM)
add_title(slide, "One marketplace for discovery and fulfillment", "The solution")

add_card(slide, 0.65, 1.72, 4.02, 4.92, WHITE)
add_text(slide, "THE MVP", 0.95, 2.05, 1.5, 0.36, 12, TEAL, True)
add_text(slide, "Discover", 0.95, 2.55, 2.7, 0.38, 24, NAVY, True)
add_text(slide, "Stores · products · category · service area", 0.95, 2.98, 3.25, 0.62, 16, INK)
add_text(slide, "Order", 0.95, 3.72, 2.7, 0.38, 24, NAVY, True)
add_text(slide, "One-business basket · pickup or delivery area", 0.95, 4.15, 3.25, 0.62, 16, INK)
add_text(slide, "Coordinate", 0.95, 4.89, 2.7, 0.38, 24, NAVY, True)
add_text(slide, "Accept · reject · prepare · complete", 0.95, 5.32, 3.25, 0.62, 16, INK)
add_pill(slide, "198.4 SFP", 0.95, 6.05, 1.55, CORAL)

slide.shapes.add_picture(
    str(ROOT / "Bay-Buy-System-Architecture.png"),
    Inches(4.95), Inches(1.72), width=Inches(7.66), height=Inches(4.92)
)
add_footer(slide, "Supporting artifacts: Business Logic v1.1; Business Requirements; Use-Case Model; Project Estimation.")

# 4. Market opportunity
slide = prs.slides.add_slide(blank)
set_slide_bg(slide, NAVY)
add_text(slide, "MARKET OPPORTUNITY", 0.65, 0.35, 12.0, 0.28, 11, TEAL, True)
add_text(slide, "A credible opportunity; the market size is not yet measured", 0.65, 0.72, 12.0, 0.75, 30, WHITE, True)

add_card(slide, 0.65, 1.72, 3.75, 4.78, RGBColor(18, 48, 73))
add_text(slide, "APPROVED EVIDENCE", 0.98, 2.05, 3.05, 0.32, 12, TEAL, True)
add_text(slide, "48.8%", 0.98, 2.55, 2.75, 0.68, 36, WHITE, True)
add_text(slide, "household internet access", 0.98, 3.18, 2.75, 0.55, 16, LIGHT)
add_text(slide, "66.4%", 0.98, 4.06, 2.75, 0.68, 36, WHITE, True)
add_text(slide, "of monthly digital volume came from merchant payments", 0.98, 4.69, 2.75, 1.05, 16, LIGHT)

add_card(slide, 4.72, 1.72, 3.75, 4.78, WHITE)
add_text(slide, "WHAT THE DATA SUPPORTS", 5.05, 2.05, 3.05, 0.32, 12, TEAL, True)
add_text(slide, "✓ Digital commerce is relevant", 5.05, 2.72, 3.02, 0.55, 18, NAVY, True)
add_text(slide, "✓ Local MSME capability is uneven", 5.05, 3.48, 3.02, 0.55, 18, NAVY, True)
add_text(slide, "✓ Simple, secure workflows matter", 5.05, 4.24, 3.02, 0.55, 18, NAVY, True)
add_text(slide, "Validation comes before scale", 5.05, 5.42, 3.02, 0.45, 16, CORAL, True)

add_card(slide, 8.78, 1.72, 3.86, 4.78, RGBColor(18, 48, 73))
add_text(slide, "NOT YET APPROVED", 9.11, 2.05, 3.05, 0.32, 12, AMBER, True)
add_text(slide, "TAM  ·  SAM  ·  SOM", 9.11, 2.72, 3.05, 0.55, 24, WHITE, True)
add_text(slide, "Baybay users  •  store count\nMonthly transactions  •  service radius\nAdoption rate  •  repeat usage",
         9.11, 3.52, 3.05, 1.55, 17, LIGHT)
add_text(slide, "No statistics are inferred.", 9.11, 5.45, 3.05, 0.42, 15, AMBER, True)
add_footer(slide, "Evidence: Sense-Making Findings. SOM requires Baybay-level market measurement.")

# 5. Business model
slide = prs.slides.add_slide(blank)
set_slide_bg(slide, CREAM)
add_title(slide, "Build lean; validate value before monetizing", "Business model")

add_card(slide, 0.65, 1.72, 4.15, 4.92, WHITE)
add_text(slide, "CONSERVATIVE COST MODEL", 0.98, 2.05, 3.42, 0.32, 12, TEAL, True)
add_text(slide, "PHP 15,000", 0.98, 2.58, 3.25, 0.68, 34, NAVY, True)
add_text(slide, "Year 0 startup investment", 0.98, 3.22, 3.25, 0.45, 16, INK)
add_text(slide, "PHP 96,000 / year", 0.98, 4.05, 3.25, 0.55, 24, NAVY, True)
add_text(slide, "Honoraria in operating Years 1–3", 0.98, 4.55, 3.25, 0.45, 16, INK)
add_text(slide, "PHP 54,000 / month", 0.98, 5.28, 3.25, 0.55, 24, NAVY, True)
add_text(slide, "Technical Lead salary from Year 4", 0.98, 5.78, 3.25, 0.45, 16, INK)

add_card(slide, 5.12, 1.72, 3.32, 4.92, NAVY)
add_text(slide, "APPROVED BASELINE", 5.45, 2.05, 2.65, 0.32, 12, TEAL, True)
add_text(slide, "0", 5.45, 2.72, 2.65, 0.68, 38, WHITE, True)
add_text(slide, "approved revenue inflows", 5.45, 3.38, 2.65, 0.55, 16, LIGHT)
add_text(slide, "NO", 5.45, 4.35, 2.65, 0.68, 38, CORAL, True)
add_text(slide, "payback modeled", 5.45, 5.02, 2.65, 0.45, 16, LIGHT)
add_pill(slide, "MONETIZATION PENDING", 5.45, 5.72, 2.55, CORAL)

add_card(slide, 8.76, 1.72, 3.88, 4.92, WHITE)
add_text(slide, "10% NPV", 9.10, 2.05, 3.12, 0.32, 12, TEAL, True)
add_text(slide, "−PHP 2.856M", 9.10, 2.55, 3.12, 0.72, 30, CORAL, True)
add_text(slide, "Conservative + Default baseline", 9.10, 3.30, 3.12, 0.45, 16, INK)
add_text(slide, "Next decision", 9.10, 4.22, 3.12, 0.32, 12, AMBER, True)
add_text(slide, "Approve a monetization model only after users, prices, and adoption are evidenced.",
         9.10, 4.68, 3.12, 1.22, 17, NAVY, True)
add_footer(slide, "Supporting artifact: Feasibility Analysis. No subscription, commission, or ad price is invented.")

# 6. Team
slide = prs.slides.add_slide(blank)
set_slide_bg(slide, NAVY)
add_text(slide, "THE TEAM", 0.65, 0.35, 12.0, 0.28, 11, TEAL, True)
add_text(slide, "Lean delivery, with documented technical scope", 0.65, 0.72, 12.0, 0.75, 30, WHITE, True)

add_card(slide, 0.65, 1.72, 3.75, 4.92, RGBColor(18, 48, 73))
add_text(slide, "1", 1.05, 2.08, 1.1, 0.78, 48, TEAL, True)
add_text(slide, "proponent in the conservative model", 2.05, 2.18, 1.95, 0.85, 16, WHITE, True)
add_text(slide, "Technical Lead", 1.05, 3.45, 2.75, 0.45, 24, WHITE, True)
add_text(slide, "Owns technical execution in the feasibility model.",
         1.05, 4.02, 2.75, 0.72, 16, LIGHT)
add_pill(slide, "BAYBAY LOCAL COMMERCE TEAM", 1.05, 5.55, 2.75, TEAL)

add_card(slide, 4.72, 1.72, 3.75, 4.92, WHITE)
add_text(slide, "EXECUTION EVIDENCE", 5.05, 2.05, 3.05, 0.32, 12, TEAL, True)
add_text(slide, "React 19.1.1", 5.05, 2.72, 3.05, 0.42, 19, NAVY, True)
add_text(slide, "Web client", 5.05, 3.16, 3.05, 0.35, 16, GRAY)
add_text(slide, "Kotlin / Android 35", 5.05, 3.82, 3.05, 0.42, 19, NAVY, True)
add_text(slide, "Android client", 5.05, 4.26, 3.05, 0.35, 16, GRAY)
add_text(slide, "Supabase / PostgreSQL", 5.05, 4.92, 3.05, 0.42, 19, NAVY, True)
add_text(slide, "Server and data foundation", 5.05, 5.36, 3.05, 0.35, 16, GRAY)

add_card(slide, 8.79, 1.72, 3.85, 4.92, RGBColor(18, 48, 73))
add_text(slide, "DOCUMENTATION GAPS", 9.12, 2.05, 3.05, 0.32, 12, AMBER, True)
add_text(slide, "• Member names\n• Individual qualifications\n• Full role roster\n• Team experience",
         9.12, 2.72, 3.05, 1.55, 18, WHITE)
add_text(slide, "These are not inferred.", 9.12, 5.30, 3.05, 0.42, 16, AMBER, True)
add_pill(slide, "198.4 SFP ESTIMATE", 9.12, 5.76, 2.70, TEAL)
add_footer(slide, "Supporting artifacts: Business Logic v1.1; Feasibility Analysis; Validation and Version Inventory.")

# 7. Call to action
slide = prs.slides.add_slide(blank)
set_slide_bg(slide, CREAM)
add_title(slide, "Move from approved proposal to validated marketplace", "Call to action")

add_card(slide, 0.65, 1.72, 7.72, 4.92, NAVY)
add_text(slide, "WHAT COMES NEXT", 1.05, 2.10, 3.0, 0.32, 12, TEAL, True)
add_text(slide, "1", 1.05, 2.72, 0.55, 0.55, 28, TEAL, True)
add_text(slide, "Verify the MVP", 1.75, 2.72, 5.7, 0.55, 24, WHITE, True)
add_text(slide, "Confirm web, Android, API, and privacy behavior.", 1.75, 3.26, 5.7, 0.48, 16, LIGHT)

add_text(slide, "2", 1.05, 4.08, 0.55, 0.55, 28, CORAL, True)
add_text(slide, "Measure local demand", 1.75, 4.08, 5.7, 0.55, 24, WHITE, True)
add_text(slide, "Document Baybay adoption, users, stores, and transactions.", 1.75, 4.62, 5.7, 0.48, 16, LIGHT)

add_text(slide, "3", 1.05, 5.44, 0.55, 0.55, 28, BLUE, True)
add_text(slide, "Approve a revenue model", 1.75, 5.44, 5.7, 0.55, 24, WHITE, True)
add_text(slide, "Set prices and evidence after local validation.", 1.75, 5.98, 5.7, 0.48, 16, LIGHT)

add_card(slide, 8.70, 1.72, 3.94, 4.92, WHITE)
add_text(slide, "REVIEW THE ARTIFACTS", 9.03, 2.10, 3.25, 0.32, 12, TEAL, True)
add_text(slide, "Business Logic v1.1\nBusiness Requirements\nFeasibility Analysis\nSense-Making Findings\nProject Estimation",
         9.03, 2.72, 3.05, 2.12, 17, NAVY, True)
add_text(slide, "Repository", 9.03, 5.15, 1.12, 0.32, 12, AMBER, True)
add_text(slide, "bay-buy-specs", 9.03, 5.55, 2.92, 0.42, 18, NAVY, True)
add_pill(slide, "START WITH VALIDATION", 9.03, 6.12, 2.85, TEAL)
add_footer(slide, "Source mapping is provided in pitch-deck-content.md.")

prs.save(OUT)
print(OUT)

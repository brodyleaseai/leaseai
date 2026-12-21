#!/usr/bin/env python3
"""Generate fictional Veriterm sample PDFs for the marketing website."""
from __future__ import annotations

import os
from datetime import datetime
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    PageBreak,
    KeepTogether,
    HRFlowable,
)

NAVY = colors.HexColor("#0B1F3A")
NAVY_MID = colors.HexColor("#1B3A5C")
STEEL = colors.HexColor("#8A9AAB")
RULE = colors.HexColor("#D5DCE3")
SUCCESS = colors.HexColor("#1B5E20")
SUCCESS_BG = colors.HexColor("#E8F5E9")
WHITE = colors.white
ROW = colors.HexColor("#F6F8FA")
DISCLAIMER = (
    "Illustrative example for demonstration purposes only. "
    "Not based on an actual client file."
)
FOOTER = "Veriterm Contract Intelligence Inc. · Vancouver, BC"
OUT = os.path.dirname(os.path.abspath(__file__))
SAMPLES = os.environ.get("VERITERM_SAMPLE_OUT", OUT)


def _register_fonts():
    candidates = [
        ("/usr/share/fonts/truetype/macos/Inter-Regular.ttf",
         "/usr/share/fonts/truetype/macos/Inter-SemiBold.ttf"),
        ("/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
         "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"),
    ]
    for regular, bold in candidates:
        if os.path.exists(regular) and os.path.exists(bold):
            pdfmetrics.registerFont(TTFont("Body", regular))
            pdfmetrics.registerFont(TTFont("Body-Bold", bold))
            return "Body", "Body-Bold"
    return "Helvetica", "Helvetica-Bold"


BODY, BOLD = _register_fonts()


def _styles():
    ss = getSampleStyleSheet()
    styles = {
        "eyebrow": ParagraphStyle(
            "eyebrow", fontName=BOLD, fontSize=9, textColor=STEEL,
            spaceAfter=4, alignment=TA_LEFT,
        ),
        "h1": ParagraphStyle(
            "h1", fontName=BOLD, fontSize=20, textColor=NAVY,
            leading=26, spaceAfter=8,
        ),
        "h2": ParagraphStyle(
            "h2", fontName=BOLD, fontSize=13, textColor=NAVY,
            spaceBefore=14, spaceAfter=8,
        ),
        "body": ParagraphStyle(
            "body", fontName=BODY, fontSize=10, textColor=NAVY,
            leading=14, spaceAfter=8,
        ),
        "muted": ParagraphStyle(
            "muted", fontName=BODY, fontSize=9, textColor=STEEL,
            leading=12, spaceAfter=6,
        ),
        "disclaimer": ParagraphStyle(
            "disclaimer", fontName=BODY, fontSize=8, textColor=STEEL,
            leading=11, alignment=TA_CENTER,
        ),
        "th": ParagraphStyle(
            "th", fontName=BOLD, fontSize=8, textColor=WHITE, leading=11,
        ),
        "td": ParagraphStyle(
            "td", fontName=BODY, fontSize=9, textColor=NAVY, leading=12,
        ),
        "tdBold": ParagraphStyle(
            "tdBold", fontName=BOLD, fontSize=9, textColor=NAVY, leading=12,
        ),
        "green": ParagraphStyle(
            "green", fontName=BOLD, fontSize=9, textColor=SUCCESS, leading=12,
        ),
        "cellR": ParagraphStyle(
            "cellR", fontName=BODY, fontSize=9, textColor=NAVY,
            leading=12, alignment=TA_RIGHT,
        ),
        "cellRB": ParagraphStyle(
            "cellRB", fontName=BOLD, fontSize=9, textColor=NAVY,
            leading=12, alignment=TA_RIGHT,
        ),
    }
    return styles


def _header_footer(canvas, doc):
    canvas.saveState()
    w, h = letter
    canvas.setFillColor(NAVY)
    canvas.rect(0, h - 36, w, 36, fill=1, stroke=0)
    canvas.setFillColor(WHITE)
    canvas.setFont(BOLD, 10)
    canvas.drawString(0.7 * inch, h - 23, "VERITERM")
    canvas.setFont(BODY, 8)
    canvas.drawRightString(w - 0.7 * inch, h - 23, doc.title)
    canvas.setFillColor(STEEL)
    canvas.setFont(BODY, 7.5)
    canvas.drawString(0.7 * inch, 0.42 * inch, DISCLAIMER)
    canvas.drawRightString(w - 0.7 * inch, 0.42 * inch, f"{FOOTER}  ·  {doc.page}")
    canvas.setStrokeColor(RULE)
    canvas.setLineWidth(0.5)
    canvas.line(0.7 * inch, 0.58 * inch, w - 0.7 * inch, 0.58 * inch)
    canvas.restoreState()


def _kv_table(rows, styles, col1=1.7 * inch, col2=5.1 * inch):
    data = []
    for label, value in rows:
        data.append([
            Paragraph(label, styles["tdBold"]),
            Paragraph(str(value), styles["td"]),
        ])
    t = Table(data, colWidths=[col1, col2])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (0, -1), ROW),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ("LINEBELOW", (0, 0), (-1, -1), 0.4, RULE),
        ("BOX", (0, 0), (-1, -1), 0.6, RULE),
    ]))
    return t


def _grid(header, body_rows, styles, widths):
    data = [[Paragraph(h, styles["th"]) for h in header]]
    for row in body_rows:
        cells = []
        for i, cell in enumerate(row):
            if isinstance(cell, tuple):
                text, kind = cell
                cells.append(Paragraph(text, styles[kind]))
            else:
                cells.append(Paragraph(str(cell), styles["td"]))
        data.append(cells)
    t = Table(data, colWidths=widths, repeatRows=1)
    cmds = [
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("TEXTCOLOR", (0, 0), (-1, 0), WHITE),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 7),
        ("RIGHTPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
        ("LINEBELOW", (0, 1), (-1, -1), 0.4, RULE),
        ("BOX", (0, 0), (-1, -1), 0.6, RULE),
        ("ALIGN", (1, 1), (-1, -1), "LEFT"),
    ]
    for i in range(1, len(data)):
        if i % 2 == 0:
            cmds.append(("BACKGROUND", (0, i), (-1, i), ROW))
    t.setStyle(TableStyle(cmds))
    return t


def _banner(text, styles, fill=SUCCESS_BG, fg=SUCCESS):
    inner = ParagraphStyle("banner", parent=styles["tdBold"], textColor=fg, alignment=TA_CENTER)
    t = Table([[Paragraph(text, inner)]], colWidths=[6.8 * inch])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), fill),
        ("BOX", (0, 0), (-1, -1), 0.6, fg),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
    ]))
    return t


def _doc(path, title):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    doc = SimpleDocTemplate(
        path,
        pagesize=letter,
        leftMargin=0.7 * inch,
        rightMargin=0.7 * inch,
        topMargin=0.7 * inch,
        bottomMargin=0.75 * inch,
        title=title,
        author="Veriterm Contract Intelligence Inc.",
    )
    return doc


def build_abstract(styles):
    story = []
    story.append(Paragraph("SAMPLE DELIVERABLE", styles["eyebrow"]))
    story.append(Paragraph("Lease Abstract Report", styles["h1"]))
    story.append(Paragraph(DISCLAIMER, styles["muted"]))
    story.append(Spacer(1, 6))
    story.append(_kv_table([
        ("Property", "123 Main Street, Suite 400 — Vancouver, BC"),
        ("Tenant", "Northshore Office Ltd."),
        ("Landlord", "Pacific Ridge Holdings Ltd."),
        ("File", "Original lease dated 1 January 2025, plus two amendments"),
        ("Prepared", datetime.now().strftime("%d %B %Y")),
    ], styles))
    story.append(Paragraph("Current contractual position", styles["h2"]))
    story.append(Paragraph(
        "Terms below reflect the current position after Amendment 1 (area) and "
        "Amendment 2 (base rent). Source references point to the governing document.",
        styles["body"],
    ))
    story.append(_grid(
        ["Term", "Current value", "Source"],
        [
            ["Parties", "Pacific Ridge Holdings Ltd. (Landlord) / Northshore Office Ltd. (Tenant)", "Original Lease, p. 1"],
            ["Premises", "Suite 400, 123 Main Street, Vancouver, BC", "Original Lease, §1.1"],
            ["Rentable area", "30,000 SF", "Amendment 1, §2"],
            ["Commencement", "1 January 2025", "Original Lease, §2.1"],
            ["Expiry", "31 December 2030", "Original Lease, §2.2"],
            ["Base rent", "$45.00 PSF / year", "Amendment 2, §1"],
            ["Annual base rent", "$1,350,000", "Calculated from current PSF × area"],
            ["Monthly base rent", "$112,500", "Calculated"],
            ["Permitted use", "General office use", "Original Lease, §4"],
            ["Renewal option", "One 5-year option remaining; 12 months' written notice", "Original Lease, §18"],
            ["Operating costs", "Proportionate share of Controllable OpEx; capital excluded", "Original Lease, §7"],
            ["Status", ("Resolved — current position established", "green"), "Amendment graph"],
        ],
        styles,
        [1.6 * inch, 3.3 * inch, 1.9 * inch],
    ))
    story.append(Paragraph("Items flagged for human review", styles["h2"]))
    story.append(_grid(
        ["Item", "Why it is flagged"],
        [
            ["Renewal notice window", "Notice must be given 12 months before expiry. Calendar reminder recommended."],
            ["Operating-cost cap", "Cap language is limited to 'controllable expenses.' Uncontrollable items are not defined with a list."],
        ],
        styles,
        [2.2 * inch, 4.6 * inch],
    ))
    story.append(Spacer(1, 10))
    story.append(Paragraph(
        "This sample shows the format of a Veriterm lease abstract: current terms, "
        "source references, calculated figures labelled as calculated, and items "
        "left for human review. It is not a legal opinion.",
        styles["muted"],
    ))
    return story


def build_amendment(styles):
    story = []
    story.append(Paragraph("SAMPLE DELIVERABLE", styles["eyebrow"]))
    story.append(Paragraph("Amendment Resolution Report", styles["h1"]))
    story.append(Paragraph(DISCLAIMER, styles["muted"]))
    story.append(Paragraph(
        "Veriterm connects the original agreement and later amendments, identifies "
        "which terms changed, and states the current contractual position. Unclear "
        "or conflicting language is flagged for review.",
        styles["body"],
    ))
    story.append(_kv_table([
        ("Property", "123 Main Street, Suite 400 — Vancouver, BC"),
        ("Tenant", "Northshore Office Ltd."),
        ("Documents in chain", "Original Lease (1 Jan 2025) · Amendment 1 (1 Mar 2026) · Amendment 2 (1 Jan 2028)"),
        ("Resolution status", "Resolved"),
    ], styles))
    story.append(Paragraph("Document chain", styles["h2"]))
    story.append(_grid(
        ["Document", "Effective", "What changed"],
        [
            ["Original Lease", "1 Jan 2025", "Base rent $40.00 PSF · Area 25,000 SF · Expiry 31 Dec 2030"],
            ["Amendment 1", "1 Mar 2026", "Area increased to 30,000 SF (+5,000 SF)"],
            ["Amendment 2", "1 Jan 2028", "Base rent changed to $45.00 PSF (+$5.00 PSF)"],
            ["Current position", "—", "Base rent $45.00 PSF · Area 30,000 SF · Expiry 31 Dec 2030"],
        ],
        styles,
        [1.7 * inch, 1.3 * inch, 3.8 * inch],
    ))
    story.append(Paragraph("Term-by-term resolution", styles["h2"]))
    story.append(_grid(
        ["Term", "Original", "After Am. 1", "After Am. 2", "Current"],
        [
            ["Base rent (PSF)", "$40.00", "$40.00", "$45.00", ("$45.00", "tdBold")],
            ["Rentable area", "25,000 SF", "30,000 SF", "30,000 SF", ("30,000 SF", "tdBold")],
            ["Expiry", "31 Dec 2030", "31 Dec 2030", "31 Dec 2030", ("31 Dec 2030", "tdBold")],
            ["Renewal option", "One × 5 years", "Unchanged", "Unchanged", ("One × 5 years remaining", "tdBold")],
        ],
        styles,
        [1.4 * inch, 1.35 * inch, 1.35 * inch, 1.35 * inch, 1.35 * inch],
    ))
    story.append(Spacer(1, 10))
    story.append(_banner("Status: Resolved — current contractual position established", styles))
    story.append(Paragraph("Provisions that did not change", styles["h2"]))
    story.append(Paragraph(
        "Expiry, permitted use, and the remaining five-year renewal option were not "
        "modified by either amendment and remain as in the original lease.",
        styles["body"],
    ))
    story.append(Paragraph("Flagged for review", styles["h2"]))
    story.append(Paragraph(
        "Amendment 1 expands the premises but does not restate the proportionate-share "
        "formula. Share should be recomputed against building rentable area before the "
        "next operating-cost year. Flagged for human confirmation.",
        styles["body"],
    ))
    return story


def build_cam(styles):
    story = []
    story.append(Paragraph("SAMPLE DELIVERABLE", styles["eyebrow"]))
    story.append(Paragraph("Financial &amp; CAM Workpaper", styles["h1"]))
    story.append(Paragraph(DISCLAIMER, styles["muted"]))
    story.append(Paragraph(
        "Tenant-side comparison of the landlord's 2028 operating-cost statement "
        "against the lease: exclusions, proportionate share, and amount remaining due.",
        styles["body"],
    ))
    story.append(_kv_table([
        ("Property", "123 Main Street, Suite 400 — Vancouver, BC"),
        ("Tenant", "Northshore Office Ltd."),
        ("Period", "Calendar year 2028"),
        ("Current area / share", "30,000 SF · 12.0% of 250,000 SF building"),
        ("Base rent (current)", "$45.00 PSF · $1,350,000 per year · $112,500 per month"),
    ], styles))
    story.append(Paragraph("Operating-cost reconciliation", styles["h2"]))
    story.append(_grid(
        ["", "Landlord statement", "Per lease"],
        [
            ["Gross operating costs", "$2,150,000", "$2,150,000"],
            ["Less: excluded capital (roof replacement)", "—", "($180,000)"],
            ["Less: excluded marketing levy", "—", "($25,000)"],
            [("Includable pool", "tdBold"), "$2,150,000", ("$1,945,000", "tdBold")],
            [("Tenant share (12.0%)", "tdBold"), "$258,000", ("$233,400", "tdBold")],
        ],
        styles,
        [2.8 * inch, 2.0 * inch, 2.0 * inch],
    ))
    story.append(Spacer(1, 10))
    story.append(_banner(
        "Variance: $24,600 (10.5%)  ·  Status: Review recommended  ·  "
        "Two excluded items billed in the landlord pool",
        styles,
        fill=colors.HexColor("#FFF8E1"),
        fg=colors.HexColor("#F57F17"),
    ))
    story.append(Paragraph("Line items requiring review", styles["h2"]))
    story.append(_grid(
        ["Item", "Billed", "Lease treatment", "Variance"],
        [
            ["Roof replacement (capital)", "$180,000", "Excluded — capital improvement, §7.3", "$21,600 tenant share"],
            ["Building marketing levy", "$25,000", "Excluded — not Controllable OpEx, §7.2", "$3,000 tenant share"],
        ],
        styles,
        [2.0 * inch, 1.3 * inch, 2.2 * inch, 1.3 * inch],
    ))
    story.append(Paragraph("Rent position (illustrative)", styles["h2"]))
    story.append(_grid(
        ["Component", "Monthly", "Annual"],
        [
            ["Base rent at $45.00 PSF on 30,000 SF", "$112,500", "$1,350,000"],
            ["Estimated tenant OpEx (per lease)", "$19,450", "$233,400"],
            [("Estimated occupancy cost", "tdBold"), ("$131,950", "tdBold"), ("$1,583,400", "tdBold")],
        ],
        styles,
        [3.4 * inch, 1.7 * inch, 1.7 * inch],
    ))
    story.append(Paragraph(
        "This workpaper is prepared for the tenant's file, accountant, or a dispute "
        "letter. It is not a legal opinion or an audit.",
        styles["muted"],
    ))
    return story


def main():
    styles = _styles()
    os.makedirs(SAMPLES, exist_ok=True)
    specs = [
        ("veriterm-sample-lease-abstract.pdf", "Lease Abstract Report", build_abstract),
        ("veriterm-sample-amendment-resolution.pdf", "Amendment Resolution Report", build_amendment),
        ("veriterm-sample-cam-workpaper.pdf", "Financial & CAM Workpaper", build_cam),
    ]
    paths = []
    for name, title, builder in specs:
        path = os.path.join(SAMPLES, name)
        doc = _doc(path, title)
        doc.build(builder(styles), onFirstPage=_header_footer, onLaterPages=_header_footer)
        paths.append(path)
        print("wrote", path, os.path.getsize(path))
    return paths


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Fictional Veriterm sample PDFs for the marketing website."""
from __future__ import annotations

import os
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    Image,
    KeepTogether,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

NAVY = colors.HexColor("#0B1F3A")
NAVY_MID = colors.HexColor("#1B3A5C")
STEEL = colors.HexColor("#8A9AAB")
RULE = colors.HexColor("#D5DCE3")
NAVY_LIGHT = colors.HexColor("#E8EEF4")
SUCCESS = colors.HexColor("#1B5E20")
SUCCESS_BG = colors.HexColor("#E8F5E9")
AMBER = colors.HexColor("#F57F17")
AMBER_BG = colors.HexColor("#FFF8E1")
WHITE = colors.white
ROW = colors.HexColor("#F6F8FA")
DISCLAIMER = (
    "Illustrative example of intended reporting format. "
    "Fictional file. Not a live export from the application. Not a legal opinion."
)
COMPANY = "Veriterm Contract Intelligence Inc."
LOCATION = "Vancouver, BC"
TAGLINE = "Clearer terms. Brighter outcomes."
HERE = Path(__file__).resolve().parent
BRAND = HERE / "brand"
LOGO = BRAND / "veriterm-logo.png"
MARK = BRAND / "veriterm-mark.png"
SAMPLES = Path(os.environ.get("VERITERM_SAMPLE_OUT", str(HERE)))


def _register_fonts():
    regular = Path("/usr/share/fonts/truetype/macos/Inter-Regular.ttf")
    semibold = Path("/usr/share/fonts/truetype/macos/Inter-SemiBold.ttf")
    if regular.exists() and semibold.exists():
        pdfmetrics.registerFont(TTFont("Body", str(regular)))
        pdfmetrics.registerFont(TTFont("Body-Bold", str(semibold)))
        return "Body", "Body-Bold"
    return "Helvetica", "Helvetica-Bold"


BODY, BOLD = _register_fonts()


def styles():
    return {
        "centerMuted": ParagraphStyle(
            "centerMuted", fontName=BODY, fontSize=8, textColor=STEEL,
            alignment=TA_CENTER, leading=11, spaceAfter=4,
        ),
        "h1": ParagraphStyle(
            "h1", fontName=BOLD, fontSize=22, textColor=NAVY,
            alignment=TA_CENTER, leading=26, spaceAfter=4, spaceBefore=4,
        ),
        "tag": ParagraphStyle(
            "tag", fontName=BODY, fontSize=10, textColor=STEEL,
            alignment=TA_CENTER, spaceAfter=10,
        ),
        "h2": ParagraphStyle(
            "h2", fontName=BOLD, fontSize=13, textColor=NAVY,
            spaceBefore=12, spaceAfter=8,
        ),
        "body": ParagraphStyle(
            "body", fontName=BODY, fontSize=10, textColor=NAVY,
            leading=14, spaceAfter=8,
        ),
        "muted": ParagraphStyle(
            "muted", fontName=BODY, fontSize=9, textColor=STEEL, leading=12,
        ),
        "small": ParagraphStyle(
            "small", fontName=BODY, fontSize=8, textColor=STEEL,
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
        "tdC": ParagraphStyle(
            "tdC", fontName=BODY, fontSize=9, textColor=NAVY,
            leading=12, alignment=TA_CENTER,
        ),
        "green": ParagraphStyle(
            "green", fontName=BOLD, fontSize=9, textColor=SUCCESS, leading=12,
        ),
        "chip": ParagraphStyle(
            "chip", fontName=BOLD, fontSize=8, textColor=AMBER,
            alignment=TA_CENTER, leading=11,
        ),
        "whiteC": ParagraphStyle(
            "whiteC", fontName=BOLD, fontSize=9, textColor=WHITE,
            alignment=TA_CENTER, leading=12,
        ),
        "chainSub": ParagraphStyle(
            "chainSub", fontName=BODY, fontSize=7.5,
            textColor=colors.HexColor("#C5D0DB"),
            alignment=TA_CENTER, leading=9,
        ),
        "arrow": ParagraphStyle(
            "arrow", fontName=BOLD, fontSize=14, textColor=NAVY,
            alignment=TA_CENTER, leading=16,
        ),
        "bannerT": ParagraphStyle(
            "bannerT", fontName=BOLD, fontSize=8, textColor=WHITE,
            alignment=TA_CENTER, leading=10, spaceAfter=2,
        ),
        "bannerB": ParagraphStyle(
            "bannerB", fontName=BOLD, fontSize=12, textColor=WHITE,
            alignment=TA_CENTER, leading=15,
        ),
    }


S = styles()


def _header_footer(canvas, doc):
    canvas.saveState()
    w, h = letter
    is_cover = getattr(doc, "_is_cover", False) and doc.page == 1

    if not is_cover:
        if MARK.exists():
            canvas.drawImage(
                str(MARK), 0.7 * inch, h - 0.58 * inch,
                width=0.36 * inch, height=0.36 * inch,
                mask="auto", preserveAspectRatio=True, anchor="c",
            )
        canvas.setFillColor(NAVY)
        canvas.setFont(BOLD, 11)
        canvas.drawString(1.14 * inch, h - 0.48 * inch, "VERITERM")
        canvas.setFillColor(STEEL)
        canvas.setFont(BODY, 8)
        canvas.drawRightString(w - 0.7 * inch, h - 0.40 * inch, doc.title)
        canvas.setFont(BODY, 7)
        canvas.drawRightString(w - 0.7 * inch, h - 0.54 * inch, f"{COMPANY}")
        canvas.setStrokeColor(NAVY)
        canvas.setLineWidth(1.25)
        canvas.line(0.7 * inch, h - 0.68 * inch, w - 0.7 * inch, h - 0.68 * inch)
    else:
        canvas.setFillColor(NAVY)
        canvas.rect(0, h - 10, w, 10, fill=1, stroke=0)

    canvas.setFillColor(NAVY)
    canvas.rect(0, 0, w, 28, fill=1, stroke=0)
    canvas.setFillColor(WHITE)
    canvas.setFont(BODY, 7)
    canvas.drawString(0.7 * inch, 12, "Illustrative format. Fictional file. Not a live export. Not a legal opinion.")
    canvas.drawRightString(w - 0.7 * inch, 12, f"Page {doc.page}")
    canvas.restoreState()


def _cover_header_footer(canvas, doc):
    doc._is_cover = True
    _header_footer(canvas, doc)


def _inner_header_footer(canvas, doc):
    doc._is_cover = False
    _header_footer(canvas, doc)


def _kv(rows, col1=1.65 * inch, col2=5.15 * inch):
    data = [
        [Paragraph(k, S["tdBold"]), Paragraph(str(v), S["td"])]
        for k, v in rows
    ]
    t = Table(data, colWidths=[col1, col2])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (0, -1), NAVY_LIGHT),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
        ("LINEBELOW", (0, 0), (-1, -1), 0.4, RULE),
        ("BOX", (0, 0), (-1, -1), 0.7, RULE),
    ]))
    return t


def _grid(header, rows, widths):
    data = [[Paragraph(h, S["th"]) for h in header]]
    for row in rows:
        cells = []
        for cell in row:
            if isinstance(cell, tuple):
                cells.append(Paragraph(cell[0], S[cell[1]]))
            else:
                cells.append(Paragraph(str(cell), S["td"]))
        data.append(cells)
    t = Table(data, colWidths=widths, repeatRows=1)
    cmds = [
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 7),
        ("RIGHTPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
        ("LINEBELOW", (0, 1), (-1, -1), 0.4, RULE),
        ("BOX", (0, 0), (-1, -1), 0.7, RULE),
    ]
    for i in range(1, len(data)):
        if i % 2 == 0:
            cmds.append(("BACKGROUND", (0, i), (-1, i), ROW))
    t.setStyle(TableStyle(cmds))
    return t


def _banner(title, body):
    t = Table(
        [[Paragraph(title, S["bannerT"])], [Paragraph(body, S["bannerB"])]],
        colWidths=[6.8 * inch],
    )
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), NAVY),
        ("TOPPADDING", (0, 0), (0, 0), 8),
        ("BOTTOMPADDING", (0, 0), (0, 0), 0),
        ("TOPPADDING", (0, 1), (0, 1), 0),
        ("BOTTOMPADDING", (0, 1), (0, 1), 10),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
    ]))
    return t


def _chain(steps):
    boxes = []
    for title, date in steps:
        inner = Table(
            [[Paragraph(title, S["whiteC"])], [Paragraph(date, S["chainSub"])]],
            colWidths=[1.48 * inch],
        )
        inner.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), NAVY),
            ("ALIGN", (0, 0), (-1, -1), "CENTER"),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("TOPPADDING", (0, 0), (0, 0), 8),
            ("BOTTOMPADDING", (0, 0), (0, 0), 1),
            ("TOPPADDING", (0, 1), (0, 1), 1),
            ("BOTTOMPADDING", (0, 1), (0, 1), 8),
        ]))
        boxes.append(inner)
    row, widths = [], []
    for i, box in enumerate(boxes):
        row.append(box)
        widths.append(1.48 * inch)
        if i < len(boxes) - 1:
            row.append(Paragraph("→", S["arrow"]))
            widths.append(0.29 * inch)
    t = Table([row], colWidths=widths)
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
    ]))
    return t


def _chip(text, bg=AMBER_BG, fg=AMBER):
    inner = ParagraphStyle("chip2", parent=S["chip"], textColor=fg)
    t = Table([[Paragraph(text, inner)]], colWidths=[6.8 * inch])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), bg),
        ("BOX", (0, 0), (-1, -1), 0.8, fg),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
    ]))
    return t


def _kpis(items):
    """Single-line string cells so every value shares one baseline.

    Paragraphs wrap on spaces (e.g. '$45.00 PSF'), which makes that cell
    taller and shifts siblings when VALIGN is MIDDLE.
    """
    n = len(items)
    col = 6.8 * inch / n
    values = [v for v, _ in items]
    labels = [l for _, l in items]
    t = Table(
        [values, labels],
        colWidths=[col] * n,
        rowHeights=[22, 16],
    )
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), NAVY),
        ("TEXTCOLOR", (0, 0), (-1, 0), WHITE),
        ("TEXTCOLOR", (0, 1), (-1, 1), colors.HexColor("#C5D0DB")),
        ("FONTNAME", (0, 0), (-1, 0), BOLD),
        ("FONTNAME", (0, 1), (-1, 1), BODY),
        ("FONTSIZE", (0, 0), (-1, 0), 11),
        ("FONTSIZE", (0, 1), (-1, 1), 7.5),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, 0), "BOTTOM"),
        ("VALIGN", (0, 1), (-1, 1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, 0), 10),
        ("BOTTOMPADDING", (0, 0), (-1, 0), 3),
        ("TOPPADDING", (0, 1), (-1, 1), 2),
        ("BOTTOMPADDING", (0, 1), (-1, 1), 10),
        ("LEFTPADDING", (0, 0), (-1, -1), 2),
        ("RIGHTPADDING", (0, 0), (-1, -1), 2),
        ("LINEAFTER", (0, 0), (-2, -1), 0.4, NAVY_MID),
        ("BOX", (0, 0), (-1, -1), 0, NAVY),
    ]))
    return t


def _logo():
    img = Image(str(LOGO), width=2.45 * inch, height=1.51 * inch)
    img.hAlign = "CENTER"
    return img


def cover(title, kpis, facts):
    story = []
    story.append(Spacer(1, 0.15 * inch))
    story.append(_logo())
    story.append(Paragraph(title, S["h1"]))
    story.append(Spacer(1, 4))
    story.append(_chip("SAMPLE DELIVERABLE  ·  FICTIONAL FILE  ·  123 MAIN STREET"))
    story.append(Spacer(1, 12))
    story.append(_kpis(kpis))
    story.append(Spacer(1, 14))
    story.append(_kv(facts))
    story.append(Spacer(1, 12))
    story.append(Paragraph(
        f"Prepared by <b>{COMPANY}</b> · {LOCATION}. "
        "Illustrative example of intended reporting format and analytical capabilities. "
        "Fictional file — not a live export from the application. Not a legal opinion.",
        S["muted"],
    ))
    story.append(PageBreak())
    return story


FILE_FACTS = [
    ("Property", "123 Main Street, Suite 400 — Vancouver, BC"),
    ("Tenant", "Northshore Office Ltd."),
    ("Landlord", "Pacific Ridge Holdings Ltd."),
    ("Documents",
     "Original Lease (1 Jan 2025)<br/>"
     "Amendment 1 (1 Mar 2026)<br/>"
     "Amendment 2 (1 Jan 2028)"),
    ("Sample ID", "VT-SAMPLE-123MAIN"),
    ("Prepared", "21 December 2026"),
]


def build_abstract():
    story = cover(
        "Lease Abstract Report",
        [
            ("$45.00 PSF", "Current base rent"),
            ("30,000 SF", "Rentable area"),
            ("31 Dec 2030", "Expiry"),
            ("Resolved", "Contractual status"),
        ],
        FILE_FACTS,
    )
    story.append(Paragraph("Current contractual position", S["h2"]))
    story.append(Paragraph(
        "Current position for the illustrative lease at 123 Main Street after the original "
        "agreement and two amendments. Each extracted term names the source document and "
        "provision. Calculated figures are derived from extracted PSF and area.",
        S["body"],
    ))
    story.append(_grid(
        ["Term", "Current value", "Kind", "Source"],
        [
            ["Parties", "Pacific Ridge Holdings Ltd. / Northshore Office Ltd.", "Extracted", "Original Lease, p. 1"],
            ["Premises", "Suite 400, 123 Main Street, Vancouver, BC", "Extracted", "Original Lease, §1.1"],
            ["Rentable area", "30,000 SF", "Extracted", "Amendment 1, §2"],
            ["Commencement", "1 January 2025", "Extracted", "Original Lease, §2.1"],
            ["Expiry", "31 December 2030", "Extracted", "Original Lease, §2.2"],
            ["Base rent", "$45.00 PSF / year", "Extracted", "Amendment 2, §1"],
            ["Annual base rent", "$1,350,000", "Calculated", "PSF × area"],
            ["Monthly base rent", "$112,500", "Calculated", "Annual ÷ 12"],
            ["Permitted use", "General office use", "Extracted", "Original Lease, §4"],
            ["Renewal option", "One 5-year option (12-mo notice)", "Extracted", "Original Lease, §18"],
            ["Operating costs", "Proportionate share of Controllable OpEx; capital excluded", "Extracted", "Original Lease, §7"],
            ["Status", ("Resolved", "green"), "Resolved", "Amendment graph"],
        ],
        [1.45 * inch, 2.35 * inch, 0.95 * inch, 2.05 * inch],
    ))
    story.append(KeepTogether([
        Paragraph("Critical dates", S["h2"]),
        _banner(
            "CRITICAL DATE",
            "Renewal notice deadline  ·  31 December 2029  ·  12 months before expiry",
        ),
        Spacer(1, 10),
        _grid(
            ["Date", "Event", "Action"],
            [
                ["1 Jan 2025", "Commencement", "—"],
                ["1 Mar 2026", "Amendment 1 effective (area +5,000 SF)", "Recompute OpEx share"],
                ["1 Jan 2028", "Amendment 2 effective (rent $45.00 PSF)", "Rent schedule updated"],
                ["31 Dec 2029", "Renewal notice deadline (12 months before expiry)", "Flagged — diary this date"],
                ["31 Dec 2030", "Expiry", "Unless option exercised"],
            ],
            [1.4 * inch, 3.3 * inch, 2.1 * inch],
        ),
    ]))
    story.append(KeepTogether([
        Paragraph("Items flagged for human review", S["h2"]),
        _grid(
            ["Item", "Why it is flagged"],
            [
                ["Renewal notice window", "Notice is due 12 months before expiry (31 Dec 2029). Calendar reminder recommended."],
                ["Operating-cost cap", "'Controllable expenses' is not defined with an exclusion list. Confirm treatment of utilities and insurance."],
                ["Proportionate share after expansion", "Amendment 1 increases area but does not restate the share formula. Confirm against building RSF."],
            ],
            [2.1 * inch, 4.7 * inch],
        ),
        Paragraph("How to read this report", S["h2"]),
        Paragraph(
            "<b>Extracted</b> values are taken from a named clause. "
            "<b>Calculated</b> values (annual and monthly rent) are derived from extracted PSF and area. "
            "<b>Flagged</b> items need a person to confirm before they are used in a notice, payment, or filing. "
            "This is not a legal opinion.",
            S["body"],
        ),
    ]))
    return story


def build_amendment():
    story = cover(
        "Amendment Resolution Report",
        [
            ("3", "Documents in chain"),
            ("+5,000 SF", "Area change"),
            ("+$5.00 PSF", "Rent change"),
            ("Resolved", "Current position"),
        ],
        FILE_FACTS,
    )
    story.append(Paragraph("What this report shows", S["h2"]))
    story.append(Paragraph(
        "Veriterm connects the original agreement and later amendments, identifies "
        "which terms changed, and states the current contractual position. "
        "Each column is the position after that instrument. The Current column governs "
        "unless a later instrument is added. Unclear language is flagged for review.",
        S["body"],
    ))
    story.append(Paragraph("Document chain", S["h2"]))
    story.append(_chain([
        ("Original Lease", "1 Jan 2025"),
        ("Amendment 1", "1 Mar 2026"),
        ("Amendment 2", "1 Jan 2028"),
        ("Current position", "Governs today"),
    ]))
    story.append(Spacer(1, 10))
    story.append(_grid(
        ["Document", "Effective", "What changed"],
        [
            ["Original Lease", "1 Jan 2025", "Base rent $40.00 PSF · Area 25,000 SF · Expiry 31 Dec 2030"],
            ["Amendment 1", "1 Mar 2026", "Area increased to 30,000 SF (+5,000 SF)"],
            ["Amendment 2", "1 Jan 2028", "Base rent changed to $45.00 PSF (+$5.00 PSF)"],
            ["Current position", "—", "Base rent $45.00 PSF · Area 30,000 SF · Expiry 31 Dec 2030"],
        ],
        [1.7 * inch, 1.25 * inch, 3.85 * inch],
    ))
    story.append(Paragraph("Term-by-term resolution", S["h2"]))
    story.append(_grid(
        ["Term", "Original", "After Am. 1", "After Am. 2", "Current"],
        [
            ["Base rent (PSF)", "$40.00", "$40.00", "$45.00", ("$45.00", "tdBold")],
            ["Rentable area", "25,000 SF", "30,000 SF", "30,000 SF", ("30,000 SF", "tdBold")],
            ["Annual base rent", "$1,000,000", "$1,200,000", "$1,350,000", ("$1,350,000", "tdBold")],
            ["Expiry", "31 Dec 2030", "Unchanged", "Unchanged", ("31 Dec 2030", "tdBold")],
            ["Renewal option", "One 5-year option", "Unchanged", "Unchanged", ("One 5-year option", "tdBold")],
        ],
        [1.35 * inch, 1.35 * inch, 1.35 * inch, 1.35 * inch, 1.4 * inch],
    ))
    story.append(Spacer(1, 10))
    story.append(_chip(
        "Change in annual base rent: +$350,000  ·  Combined effect of area and rate, not rate alone",
        NAVY_LIGHT, NAVY,
    ))
    story.append(Spacer(1, 8))
    story.append(_chip(
        "Status: Resolved — current contractual position established",
        SUCCESS_BG, SUCCESS,
    ))
    story.append(Paragraph("Provisions that did not change", S["h2"]))
    story.append(Paragraph(
        "Expiry, permitted use, and the remaining five-year renewal option were not "
        "modified by either amendment and remain as in the original lease.",
        S["body"],
    ))
    story.append(Paragraph("Flagged for review", S["h2"]))
    story.append(Paragraph(
        "Amendment 1 expands the premises but does not restate the proportionate-share "
        "formula. Share should be recomputed against building rentable area before the "
        "next operating-cost year. Flagged for human confirmation.",
        S["body"],
    ))
    return story


def build_cam():
    story = cover(
        "Financial &amp; CAM Workpaper",
        [
            ("$258,000", "Landlord billed"),
            ("$233,400", "Per lease"),
            ("$24,600", "Potential variance"),
            ("Review", "Recommendation"),
        ],
        FILE_FACTS + [
            ("Period", "Calendar year 2028"),
            ("Share used", "30,000 SF / 250,000 SF building = 12.0%"),
        ],
    )
    story.append(Paragraph("Operating-cost reconciliation", S["h2"]))
    story.append(Paragraph(
        "Tenant-side comparison of the landlord's 2028 statement against the lease: "
        "exclusions, proportionate share, and amount remaining due.",
        S["body"],
    ))
    story.append(_grid(
        ["", "Landlord statement", "Per lease"],
        [
            ["Gross operating costs", "$2,150,000", "$2,150,000"],
            ["Less: excluded capital (roof replacement)", "—", "($180,000)"],
            ["Less: excluded marketing levy", "—", "($25,000)"],
            [("Includable pool", "tdBold"), "$2,150,000", ("$1,945,000", "tdBold")],
            [("Tenant share (12.0%)", "tdBold"), "$258,000", ("$233,400", "tdBold")],
        ],
        [2.8 * inch, 2.0 * inch, 2.0 * inch],
    ))
    story.append(Spacer(1, 10))
    story.append(_chip(
        "Potential operating-cost variance identified: $24,600  ·  Not a confirmed overcharge  ·  Review recommended",
        AMBER_BG, AMBER,
    ))
    story.append(Paragraph("Line items requiring review", S["h2"]))
    story.append(_grid(
        ["Item", "Billed", "Lease treatment", "Tenant-share variance"],
        [
            ["Roof replacement (capital)", "$180,000", "Excluded — capital (§7.3)", "$21,600"],
            ["Building marketing levy", "$25,000", "Excluded — not OpEx (§7.2)", "$3,000"],
        ],
        [2.05 * inch, 1.15 * inch, 2.35 * inch, 1.25 * inch],
    ))
    story.append(Paragraph("Rent position (illustrative)", S["h2"]))
    story.append(_grid(
        ["Component", "Monthly", "Annual"],
        [
            ["Base rent at $45.00 PSF on 30,000 SF", "$112,500", "$1,350,000"],
            ["Estimated tenant OpEx (per lease)", "$19,450", "$233,400"],
            [("Estimated occupancy cost", "tdBold"), ("$131,950", "tdBold"), ("$1,583,400", "tdBold")],
        ],
        [3.4 * inch, 1.7 * inch, 1.7 * inch],
    ))
    story.append(KeepTogether([
        Paragraph("Assumptions used in this workpaper", S["h2"]),
        _grid(
            ["Assumption", "Value"],
            [
                ["Expense period", "Calendar year 2028"],
                ["Share", "30,000 SF / 250,000 SF building = 12.0%"],
                ["Documents reviewed", "Original Lease §7 · Amendment 1 · Landlord 2028 statement"],
                ["Excluded-cost treatment", "Roof replacement §7.3 · Marketing levy §7.2"],
            ],
            [2.4 * inch, 4.4 * inch],
        ),
        Paragraph("Recommendation", S["h2"]),
        Paragraph(
            "Review the contractual treatment of the roof replacement and marketing levy. "
            "Subject to confirmation of the applicable lease provisions and supporting expense "
            "records, consider requesting an adjustment to the 2028 operating-cost reconciliation. "
            "Prepared for the tenant's file, accountant, or a dispute letter. "
            "Not an audit and not a legal opinion.",
            S["body"],
        ),
    ]))
    return story


def _build(path, title, builder):
    SAMPLES.mkdir(parents=True, exist_ok=True)
    doc = SimpleDocTemplate(
        str(path),
        pagesize=letter,
        leftMargin=0.7 * inch,
        rightMargin=0.7 * inch,
        topMargin=0.85 * inch,
        bottomMargin=0.55 * inch,
        title=title,
        author=COMPANY,
    )

    def first(c, d):
        d._is_cover = True
        _header_footer(c, d)

    def later(c, d):
        d._is_cover = False
        _header_footer(c, d)

    doc.build(builder(), onFirstPage=first, onLaterPages=later)


def main():
    if not LOGO.exists() or not MARK.exists():
        raise SystemExit(f"Brand files missing in {BRAND}")
    specs = [
        ("veriterm-sample-lease-abstract.pdf", "Lease Abstract Report", build_abstract),
        ("veriterm-sample-amendment-resolution.pdf", "Amendment Resolution Report", build_amendment),
        ("veriterm-sample-cam-workpaper.pdf", "Financial & CAM Workpaper", build_cam),
    ]
    for name, title, builder in specs:
        path = SAMPLES / name
        _build(path, title, builder)
        print("wrote", path, path.stat().st_size)


if __name__ == "__main__":
    main()

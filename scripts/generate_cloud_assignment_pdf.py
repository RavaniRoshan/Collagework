from pathlib import Path

import fitz
from reportlab.graphics.shapes import Circle, Drawing, Line, Polygon, Rect, String
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import (
    HRFlowable,
    KeepTogether,
    ListFlowable,
    ListItem,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)


ROOT = Path(__file__).resolve().parents[1]
OUTPUT_DIR = ROOT / "output" / "pdf"
PREVIEW_DIR = ROOT / "tmp" / "pdfs" / "cloud_assignment_3_preview"
OUTPUT_PDF = OUTPUT_DIR / "architecture_of_cloud_assignment_3.pdf"


PALETTE = {
    "navy": colors.HexColor("#0B1F3A"),
    "blue": colors.HexColor("#1E5AA8"),
    "sky": colors.HexColor("#DCEAFE"),
    "teal": colors.HexColor("#0F766E"),
    "mint": colors.HexColor("#DDF4F0"),
    "amber": colors.HexColor("#9A6700"),
    "sand": colors.HexColor("#FFF3D6"),
    "red": colors.HexColor("#9B1C1C"),
    "rose": colors.HexColor("#FDE8E8"),
    "slate": colors.HexColor("#334155"),
    "muted": colors.HexColor("#64748B"),
    "line": colors.HexColor("#CBD5E1"),
    "panel": colors.HexColor("#F8FAFC"),
}


def ensure_dirs() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    PREVIEW_DIR.mkdir(parents=True, exist_ok=True)


def build_styles():
    styles = getSampleStyleSheet()
    styles.add(
        ParagraphStyle(
            name="TitleLarge",
            parent=styles["Title"],
            fontName="Helvetica-Bold",
            fontSize=24,
            leading=28,
            alignment=TA_CENTER,
            textColor=PALETTE["navy"],
            spaceAfter=10,
        )
    )
    styles.add(
        ParagraphStyle(
            name="Subtitle",
            parent=styles["Normal"],
            fontName="Helvetica",
            fontSize=11,
            leading=15,
            alignment=TA_CENTER,
            textColor=PALETTE["muted"],
            spaceAfter=18,
        )
    )
    styles.add(
        ParagraphStyle(
            name="Section",
            parent=styles["Heading1"],
            fontName="Helvetica-Bold",
            fontSize=16,
            leading=20,
            textColor=PALETTE["navy"],
            spaceBefore=8,
            spaceAfter=8,
        )
    )
    styles.add(
        ParagraphStyle(
            name="SubSection",
            parent=styles["Heading2"],
            fontName="Helvetica-Bold",
            fontSize=12,
            leading=16,
            textColor=PALETTE["blue"],
            spaceBefore=8,
            spaceAfter=5,
        )
    )
    styles.add(
        ParagraphStyle(
            name="Body",
            parent=styles["BodyText"],
            fontName="Helvetica",
            fontSize=10,
            leading=14,
            alignment=TA_JUSTIFY,
            textColor=colors.black,
            spaceAfter=7,
        )
    )
    styles.add(
        ParagraphStyle(
            name="BodySmall",
            parent=styles["BodyText"],
            fontName="Helvetica",
            fontSize=9,
            leading=12,
            alignment=TA_JUSTIFY,
            textColor=colors.black,
            spaceAfter=5,
        )
    )
    styles.add(
        ParagraphStyle(
            name="CalloutTitle",
            parent=styles["Heading3"],
            fontName="Helvetica-Bold",
            fontSize=11,
            leading=13,
            textColor=PALETTE["navy"],
            spaceAfter=4,
        )
    )
    styles.add(
        ParagraphStyle(
            name="Meta",
            parent=styles["Normal"],
            fontName="Helvetica",
            fontSize=10,
            leading=14,
            alignment=TA_LEFT,
            textColor=colors.black,
        )
    )
    styles.add(
        ParagraphStyle(
            name="Caption",
            parent=styles["Normal"],
            fontName="Helvetica-Oblique",
            fontSize=8.5,
            leading=11,
            alignment=TA_CENTER,
            textColor=PALETTE["muted"],
            spaceAfter=8,
        )
    )
    styles.add(
        ParagraphStyle(
            name="Ref",
            parent=styles["Normal"],
            fontName="Helvetica",
            fontSize=8.5,
            leading=11,
            alignment=TA_LEFT,
            textColor=colors.black,
            leftIndent=10,
            firstLineIndent=-10,
            spaceAfter=4,
        )
    )
    return styles


def p(text, style, **kwargs):
    return Paragraph(text, style, **kwargs)


def bullet_list(items, style, bullet_color=PALETTE["navy"], left=15):
    return ListFlowable(
        [
            ListItem(
                p(item, style),
                leftIndent=0,
                value="-",
                bulletColor=bullet_color,
            )
            for item in items
        ],
        bulletType="bullet",
        leftIndent=left,
        bulletFontName="Helvetica-Bold",
        bulletFontSize=9,
        bulletColor=bullet_color,
    )


def info_box(title, body, styles, bg=PALETTE["panel"], border=PALETTE["line"]):
    body_flowable = [
        p(f"<b>{title}</b>", styles["CalloutTitle"]),
        p(body, styles["BodySmall"]),
    ]
    box = Table([[body_flowable]], colWidths=[16.6 * cm])
    box.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), bg),
                ("BOX", (0, 0), (-1, -1), 0.7, border),
                ("LEFTPADDING", (0, 0), (-1, -1), 10),
                ("RIGHTPADDING", (0, 0), (-1, -1), 10),
                ("TOPPADDING", (0, 0), (-1, -1), 8),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
            ]
        )
    )
    return box


def simple_table(rows, widths, header_bg, header_fg=colors.white, body_bg=None, top_align=True):
    table = Table(rows, colWidths=widths, repeatRows=1)
    commands = [
        ("BACKGROUND", (0, 0), (-1, 0), header_bg),
        ("TEXTCOLOR", (0, 0), (-1, 0), header_fg),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 8.5),
        ("LEADING", (0, 0), (-1, -1), 11),
        ("GRID", (0, 0), (-1, -1), 0.4, PALETTE["line"]),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]
    if body_bg:
        for idx, color in body_bg:
            commands.append(("BACKGROUND", (0, idx), (-1, idx), color))
    if top_align:
        commands.append(("VALIGN", (0, 0), (-1, -1), "TOP"))
    table.setStyle(TableStyle(commands))
    return table


def arrow(draw, x1, y1, x2, y2, color, width=1.5):
    draw.add(Line(x1, y1, x2, y2, strokeColor=color, strokeWidth=width))
    dx = x2 - x1
    dy = y2 - y1
    if dx == 0 and dy == 0:
        return
    length = (dx**2 + dy**2) ** 0.5
    ux = dx / length
    uy = dy / length
    size = 5
    left_x = x2 - ux * size - uy * size / 2
    left_y = y2 - uy * size + ux * size / 2
    right_x = x2 - ux * size + uy * size / 2
    right_y = y2 - uy * size - ux * size / 2
    draw.add(
        Polygon(
            points=[x2, y2, left_x, left_y, right_x, right_y],
            fillColor=color,
            strokeColor=color,
        )
    )


def node(draw, x, y, w, h, title, subtitle="", fill=colors.white, stroke=PALETTE["line"]):
    draw.add(Rect(x, y, w, h, rx=8, ry=8, fillColor=fill, strokeColor=stroke, strokeWidth=1))
    draw.add(String(x + w / 2, y + h - 16, title, textAnchor="middle", fontName="Helvetica-Bold", fontSize=10, fillColor=PALETTE["navy"]))
    if subtitle:
        draw.add(String(x + w / 2, y + h - 31, subtitle, textAnchor="middle", fontName="Helvetica", fontSize=7.5, fillColor=PALETTE["slate"]))


def architecture_diagram():
    draw = Drawing(520, 300)
    draw.add(String(260, 286, "Target Cloud Security Architecture", textAnchor="middle", fontName="Helvetica-Bold", fontSize=12, fillColor=PALETTE["navy"]))

    node(draw, 20, 210, 90, 46, "Users", "Web and mobile", fill=PALETTE["panel"])
    node(draw, 140, 210, 110, 46, "CDN + WAF", "Rate limiting, bot filter", fill=PALETTE["sand"], stroke=PALETTE["amber"])
    node(draw, 285, 210, 105, 46, "API Gateway", "AuthN/AuthZ, TLS", fill=PALETTE["sky"], stroke=PALETTE["blue"])
    node(draw, 415, 210, 85, 46, "SOC / SIEM", "24x7 monitoring", fill=PALETTE["mint"], stroke=PALETTE["teal"])

    node(draw, 140, 132, 110, 52, "App Tier", "Private subnets, EDR", fill=PALETTE["sky"], stroke=PALETTE["blue"])
    node(draw, 285, 132, 105, 52, "Tokenization", "No raw PAN in app logs", fill=PALETTE["mint"], stroke=PALETTE["teal"])
    node(draw, 415, 132, 85, 52, "IDS / IPS", "Anomaly and signature", fill=PALETTE["rose"], stroke=PALETTE["red"])

    node(draw, 70, 48, 115, 54, "KMS / HSM", "Key vault, rotation, split duty", fill=PALETTE["panel"], stroke=PALETTE["slate"])
    node(draw, 215, 48, 125, 54, "Payment Vault DB", "Encrypted PAN, masked views", fill=PALETTE["sky"], stroke=PALETTE["blue"])
    node(draw, 370, 48, 130, 54, "Backup Vault", "Immutable snapshots", fill=PALETTE["panel"], stroke=PALETTE["slate"])

    arrow(draw, 110, 233, 140, 233, PALETTE["navy"])
    arrow(draw, 250, 233, 285, 233, PALETTE["navy"])
    arrow(draw, 337, 210, 337, 184, PALETTE["navy"])
    arrow(draw, 195, 210, 195, 184, PALETTE["navy"])
    arrow(draw, 250, 158, 285, 158, PALETTE["navy"])
    arrow(draw, 337, 132, 337, 102, PALETTE["navy"])
    arrow(draw, 127, 75, 215, 75, PALETTE["navy"])
    arrow(draw, 340, 75, 370, 75, PALETTE["navy"])
    arrow(draw, 415, 233, 458, 233, PALETTE["teal"])
    arrow(draw, 458, 210, 458, 184, PALETTE["teal"])
    arrow(draw, 458, 132, 458, 102, PALETTE["teal"])

    draw.add(String(42, 194, "Public edge", fontName="Helvetica-Bold", fontSize=8, fillColor=PALETTE["amber"]))
    draw.add(String(168, 116, "Private application zone", fontName="Helvetica-Bold", fontSize=8, fillColor=PALETTE["blue"]))
    draw.add(String(87, 34, "Protected data zone", fontName="Helvetica-Bold", fontSize=8, fillColor=PALETTE["slate"]))

    draw.add(Line(20, 200, 500, 200, strokeColor=PALETTE["line"], strokeWidth=0.8))
    draw.add(Line(20, 122, 500, 122, strokeColor=PALETTE["line"], strokeWidth=0.8))

    return draw


def timeline_diagram():
    draw = Drawing(520, 148)
    draw.add(String(260, 135, "First 24 Hours Incident Response Timeline", textAnchor="middle", fontName="Helvetica-Bold", fontSize=12, fillColor=PALETTE["navy"]))

    blocks = [
        (20, 65, 90, 36, PALETTE["rose"], "0 - 1 hr", "Declare incident, isolate"),
        (115, 65, 95, 36, PALETTE["sand"], "1 - 4 hr", "Preserve evidence, rotate creds"),
        (215, 65, 95, 36, PALETTE["sky"], "4 - 8 hr", "Scope impact, legal notification"),
        (315, 65, 90, 36, PALETTE["mint"], "8 - 12 hr", "Customer comms, block exfil"),
        (410, 65, 90, 36, PALETTE["panel"], "12 - 24 hr", "Recovery plan, board update"),
    ]

    for x, y, w, h, fill, title, subtitle in blocks:
        draw.add(Rect(x, y, w, h, rx=7, ry=7, fillColor=fill, strokeColor=PALETTE["line"]))
        draw.add(String(x + w / 2, y + 22, title, textAnchor="middle", fontName="Helvetica-Bold", fontSize=9, fillColor=PALETTE["navy"]))
        draw.add(String(x + w / 2, y + 10, subtitle, textAnchor="middle", fontName="Helvetica", fontSize=6.8, fillColor=PALETTE["slate"]))

    for x in [110, 210, 310, 405]:
        arrow(draw, x, 83, x + 5, 83, PALETTE["navy"])

    draw.add(Line(20, 48, 500, 48, strokeColor=PALETTE["line"], strokeWidth=1))
    for xpos, label in [(20, "Detection"), (120, "Containment"), (220, "Analysis"), (320, "Notification"), (420, "Recovery prep")]:
        draw.add(Circle(xpos, 48, 3.2, fillColor=PALETTE["blue"], strokeColor=PALETTE["blue"]))
        draw.add(String(xpos + 8, 43, label, fontName="Helvetica", fontSize=7, fillColor=PALETTE["muted"]))

    return draw


def service_model_diagram():
    draw = Drawing(520, 200)
    draw.add(String(260, 185, "Cloud Service Model Control Spectrum", textAnchor="middle", fontName="Helvetica-Bold", fontSize=12, fillColor=PALETTE["navy"]))

    columns = [
        ("SaaS", 20, PALETTE["mint"], "Least ops effort", ["Data config", "Users", "Policies"]),
        ("PaaS", 145, PALETTE["sky"], "Balance of speed and control", ["Code", "Data", "Runtime settings"]),
        ("Serverless", 270, PALETTE["sand"], "Event driven billing", ["Functions", "Data", "Triggers"]),
        ("IaaS", 395, PALETTE["rose"], "Maximum control", ["VMs", "OS", "Network", "Apps", "Data"]),
    ]

    for title, x, fill, subtitle, bullets in columns:
        draw.add(Rect(x, 25, 105, 132, rx=8, ry=8, fillColor=fill, strokeColor=PALETTE["line"]))
        draw.add(String(x + 52.5, 143, title, textAnchor="middle", fontName="Helvetica-Bold", fontSize=11, fillColor=PALETTE["navy"]))
        draw.add(String(x + 52.5, 129, subtitle, textAnchor="middle", fontName="Helvetica", fontSize=6.8, fillColor=PALETTE["slate"]))
        ypos = 108
        for item in bullets:
            draw.add(Rect(x + 13, ypos - 8, 80, 12, rx=3, ry=3, fillColor=colors.white, strokeColor=PALETTE["line"]))
            draw.add(String(x + 53, ypos - 4, item, textAnchor="middle", fontName="Helvetica", fontSize=7.2, fillColor=PALETTE["slate"]))
            ypos -= 20

    draw.add(String(20, 10, "Left to right: provider responsibility decreases and customer control increases.", fontName="Helvetica-Oblique", fontSize=7.5, fillColor=PALETTE["muted"]))
    return draw


def on_first_page(canvas, doc):
    canvas.saveState()
    width, height = A4
    canvas.setFillColor(PALETTE["navy"])
    canvas.rect(0, height - 5.1 * cm, width, 5.1 * cm, stroke=0, fill=1)
    canvas.setFillColor(PALETTE["sky"])
    canvas.rect(0, height - 5.55 * cm, width, 0.45 * cm, stroke=0, fill=1)
    canvas.setStrokeColor(PALETTE["line"])
    canvas.setLineWidth(0.8)
    canvas.line(2 * cm, 2.2 * cm, width - 2 * cm, 2.2 * cm)
    canvas.setFont("Helvetica", 9)
    canvas.setFillColor(PALETTE["muted"])
    canvas.drawCentredString(width / 2, 1.6 * cm, "Prepared for academic submission - Architecture of Cloud - Assignment 3")
    canvas.restoreState()


def on_later_pages(canvas, doc):
    canvas.saveState()
    width, height = A4
    canvas.setStrokeColor(PALETTE["line"])
    canvas.line(1.7 * cm, height - 1.35 * cm, width - 1.7 * cm, height - 1.35 * cm)
    canvas.setFont("Helvetica", 8.5)
    canvas.setFillColor(PALETTE["muted"])
    canvas.drawString(1.8 * cm, height - 1.05 * cm, "Architecture of Cloud - Assignment 3")
    canvas.drawRightString(width - 1.8 * cm, height - 1.05 * cm, f"Page {doc.page}")
    canvas.line(1.7 * cm, 1.2 * cm, width - 1.7 * cm, 1.2 * cm)
    canvas.drawString(1.8 * cm, 0.85 * cm, "School of Technology, Design & Computer Application")
    canvas.restoreState()


def build_story(styles):
    story = []
    story.append(Spacer(1, 4.2 * cm))
    story.append(p("Security Breach Investigation, Cloud Service Models and Response Planning", styles["TitleLarge"]))
    story.append(
        p(
            "Complete assignment report for B.Tech. Computer Science & Engineering, Semester 6",
            styles["Subtitle"],
        )
    )

    meta_rows = [
        [p("<b>Institution</b>", styles["Meta"]), p("School of Technology, Design & Computer Application, College of Technology", styles["Meta"])],
        [p("<b>Programme</b>", styles["Meta"]), p("Bachelor of Technology (Computer Science & Engineering)", styles["Meta"])],
        [p("<b>Course</b>", styles["Meta"]), p("Architecture of Cloud (Course Code: 1010043352)", styles["Meta"])],
        [p("<b>Academic Year</b>", styles["Meta"]), p("2025-26", styles["Meta"])],
        [p("<b>Assignment</b>", styles["Meta"]), p("Assignment No. 3", styles["Meta"])],
        [p("<b>Prepared On</b>", styles["Meta"]), p("15 March 2026", styles["Meta"])],
        [p("<b>Student Details</b>", styles["Meta"]), p("Name: ____________________   Roll No.: ____________________", styles["Meta"])],
    ]
    meta_table = Table(meta_rows, colWidths=[4.3 * cm, 12.3 * cm])
    meta_table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), colors.white),
                ("BOX", (0, 0), (-1, -1), 0.8, PALETTE["line"]),
                ("INNERGRID", (0, 0), (-1, -1), 0.5, PALETTE["line"]),
                ("LEFTPADDING", (0, 0), (-1, -1), 8),
                ("RIGHTPADDING", (0, 0), (-1, -1), 8),
                ("TOPPADDING", (0, 0), (-1, -1), 7),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ]
        )
    )
    story.append(meta_table)
    story.append(Spacer(1, 0.7 * cm))
    story.append(
        info_box(
            "Report scope",
            "This report answers all parts of the assignment in a structured format with diagrams, comparison tables, a real-world breach case, compliance analysis, and a first-24-hours incident response plan.",
            styles,
            bg=PALETTE["panel"],
        )
    )
    story.append(Spacer(1, 0.4 * cm))
    story.append(
        p(
            "Method note: The analysis combines cloud security design principles, incident-response guidance, and official references from NIST, PCI SSC, ISO, EUR-Lex, AWS, Google Cloud, Microsoft, DOJ, OCC, FTC, and HHS [R1-R18].",
            styles["Body"],
        )
    )
    story.append(PageBreak())

    story.append(p("1. Security Breach Investigation & Response Plan", styles["Section"]))
    story.append(
        p(
            "Scenario: A large e-commerce company stored approximately 2 million customer credit card records in the cloud. An attacker bypassed the firewall, decrypted stored data, and leaked it publicly. This indicates that the breach was not caused by a single failure; it was a chain failure involving perimeter control, data protection, identity management, and monitoring.",
            styles["Body"],
        )
    )

    story.append(
        info_box(
            "Real-world reference: Capital One breach",
            "The 2019 Capital One incident is a highly relevant parallel. According to the U.S. Department of Justice, the intrusion occurred through a misconfigured web application firewall, and the attacker used that exposure to access cloud-stored data. The OCC later assessed an $80 million civil money penalty tied to deficient cloud risk management. This case demonstrates how a firewall gap, over-privileged cloud access, and weak governance can combine into a large-scale breach [R7][R8].",
            styles,
            bg=PALETTE["sky"],
            border=PALETTE["blue"],
        )
    )
    story.append(Spacer(1, 0.25 * cm))

    story.append(p("a) Three security weaknesses that could have enabled the breach", styles["SubSection"]))
    weakness_rows = [
        [
            p("<b>Weakness</b>", styles["BodySmall"]),
            p("<b>Why it likely existed</b>", styles["BodySmall"]),
            p("<b>Why it is dangerous</b>", styles["BodySmall"]),
        ],
        [
            p("<b>1. Misconfigured perimeter controls</b><br/>Examples: weak WAF rules, open security groups, SSRF exposure, excessive inbound or outbound access.", styles["BodySmall"]),
            p("If the firewall could be bypassed, the rule set was probably too permissive or failed to inspect application-layer abuse. In cloud environments, a WAF alone is not sufficient if metadata endpoints, APIs, or internal services remain reachable from compromised workloads.", styles["BodySmall"]),
            p("This gives the attacker an entry path without using stolen credentials. Once inside, the attacker can pivot from a web request into the cloud control plane, move laterally, and begin large-scale exfiltration.", styles["BodySmall"]),
        ],
        [
            p("<b>2. Weak encryption architecture and poor key management</b><br/>Examples: keys stored near the data, broad KMS access, no tokenization, no separation of duties.", styles["BodySmall"]),
            p("The scenario states the attacker decrypted stored data. That usually means the encryption keys were reachable from the same compromised environment, or the application itself could request decryption without strong policy checks.", styles["BodySmall"]),
            p("Encryption at rest loses value if the attacker can access both ciphertext and the decryption path. This converts a potential confidentiality incident into a full data disclosure event involving real card numbers.", styles["BodySmall"]),
        ],
        [
            p("<b>3. Excessive IAM privilege and insufficient detection</b><br/>Examples: broad instance roles, shared administrator credentials, lack of anomaly alerts, weak log review.", styles["BodySmall"]),
            p("Large cloud breaches often escalate because compute instances or service accounts can list buckets, read secrets, or request decryption beyond their true business need. If monitoring is weak, bulk access looks invisible until the leak becomes public.", styles["BodySmall"]),
            p("Least-privilege failure turns a small foothold into full compromise. Poor detection increases dwell time, allowing the attacker to gather, decrypt, compress, and leak data before defenders react.", styles["BodySmall"]),
        ],
    ]
    story.append(
        simple_table(
            weakness_rows,
            [4.7 * cm, 5.9 * cm, 6.0 * cm],
            PALETTE["navy"],
            body_bg=[(1, colors.white), (2, PALETTE["panel"]), (3, colors.white)],
        )
    )
    story.append(Spacer(1, 0.2 * cm))
    story.append(
        p(
            "Conclusion for part (a): the breach most likely resulted from a layered failure, not a single defective firewall. The dangerous combination is: exposed attack surface + reachable decryption capability + over-privileged cloud identity + delayed detection.",
            styles["Body"],
        )
    )

    story.append(p("b) Complete cloud security architecture to prevent a repeat attack", styles["SubSection"]))
    story.append(architecture_diagram())
    story.append(p("Figure 1. Recommended multi-layer cloud security architecture for a card-data environment.", styles["Caption"]))
    story.append(
        p(
            "A secure architecture for this company should follow defense in depth and zero-trust principles. The design must reduce the amount of raw card data stored, isolate the cardholder data environment, separate encryption keys from application workloads, and continuously inspect both control-plane and data-plane activity.",
            styles["Body"],
        )
    )

    controls_rows = [
        [p("<b>Layer</b>", styles["BodySmall"]), p("<b>Recommended controls</b>", styles["BodySmall"])],
        [p("<b>Data minimization</b>", styles["BodySmall"]), p("Store tokens instead of full PAN wherever possible. Keep raw card data only in a dedicated payment vault. Remove CVV after authorization. Mask PAN in dashboards and logs.", styles["BodySmall"])],
        [p("<b>Encryption</b>", styles["BodySmall"]), p("Use TLS 1.3 for all traffic in transit and strong encryption at rest. Apply envelope encryption with HSM-backed keys, automatic rotation, separate key administrators, and granular KMS policies. Use application-level field encryption for PAN before database write.", styles["BodySmall"])],
        [p("<b>Network segmentation</b>", styles["BodySmall"]), p("Place CDN/WAF and load balancers in the public zone, application services in private subnets, and the payment vault database in an isolated subnet with no direct internet route. Enforce deny-by-default security groups and network ACLs.", styles["BodySmall"])],
        [p("<b>Firewall rules</b>", styles["BodySmall"]), p("Block all inbound traffic except HTTPS via approved entry points. Restrict egress to approved APIs, payment gateways, SIEM, and update repositories. Add IP reputation blocking, bot mitigation, geo filters where justified, and SSRF protection to metadata endpoints.", styles["BodySmall"])],
        [p("<b>Identity and access</b>", styles["BodySmall"]), p("Implement least privilege IAM, MFA for administrators, just-in-time privileged access, separate duties for operations and key management, secrets vaulting, and short-lived credentials. Never let a web server role decrypt card data freely.", styles["BodySmall"])],
        [p("<b>Intrusion detection</b>", styles["BodySmall"]), p("Deploy network IDS/IPS, host EDR, file integrity monitoring, cloud threat-detection services, and UEBA in the SIEM. Alert on impossible travel, abnormal API calls, mass database reads, unusual decrypt requests, and large outbound transfers.", styles["BodySmall"])],
        [p("<b>Logging and resilience</b>", styles["BodySmall"]), p("Centralize immutable logs, enable database activity monitoring, retain audit trails, and back up critical systems to immutable storage. Test restoration and incident playbooks regularly.", styles["BodySmall"])],
    ]
    story.append(simple_table(controls_rows, [4.1 * cm, 12.5 * cm], PALETTE["blue"], body_bg=[(1, colors.white), (2, PALETTE["panel"]), (3, colors.white), (4, PALETTE["panel"]), (5, colors.white), (6, PALETTE["panel"]), (7, colors.white)]))
    story.append(Spacer(1, 0.15 * cm))
    story.append(
        KeepTogether(
            [
                p("How this architecture directly addresses the breach", styles["CalloutTitle"]),
                bullet_list(
                    [
                        "Even if an attacker reaches the application tier, microsegmentation and deny-by-default egress reduce lateral movement.",
                        "Even if a database snapshot is stolen, PAN remains encrypted or tokenized, and decryption requires separate key authorization.",
                        "Even if credentials are abused, SIEM and IDS rules detect abnormal decrypt activity, mass reads, and bulk exfiltration quickly.",
                        "Even if a component fails, immutable logs and backups preserve evidence and enable faster recovery.",
                    ],
                    styles["BodySmall"],
                ),
            ]
        )
    )
    story.append(Spacer(1, 0.1 * cm))

    story.append(p("c) Compliance standards likely violated and possible penalties", styles["SubSection"]))
    story.append(
        p(
            "Because the company stored and lost credit card records in the cloud, multiple compliance obligations were likely breached. Some consequences are statutory, while others are contractual or certification-related. The most important distinction is that PCI DSS and ISO 27001 are not fines-based laws in the same way GDPR is, but violating them can still create severe financial and operational consequences.",
            styles["Body"],
        )
    )

    compliance_rows = [
        [p("<b>Standard / rule</b>", styles["BodySmall"]), p("<b>Likely failure</b>", styles["BodySmall"]), p("<b>Possible penalties and business impact</b>", styles["BodySmall"])],
        [p("<b>PCI DSS</b>", styles["BodySmall"]), p("Failure to protect stored account data, weak access control, weak monitoring, and poor network segmentation. PCI SSC guidance requires PAN to be rendered unreadable when stored and protected within the cardholder data environment [R3][R4].", styles["BodySmall"]), p("Contractual fines from payment brands or acquiring banks, mandatory forensic investigations, increased transaction fees, compulsory remediation programs, card reissuance costs, and possible suspension of payment processing privileges.", styles["BodySmall"])],
        [p("<b>GDPR</b>", styles["BodySmall"]), p("If EU residents' personal data were involved, the company likely failed the integrity/confidentiality principle and security-of-processing obligations. Article 33 also requires breach notification to the supervisory authority within 72 hours where feasible [R2][R9].", styles["BodySmall"]), p("Administrative fines up to EUR 20 million or 4% of worldwide annual turnover, whichever is higher, plus compensation claims from affected data subjects and regulatory orders to improve controls.", styles["BodySmall"])],
        [p("<b>ISO/IEC 27001</b>", styles["BodySmall"]), p("The incident suggests failures in risk treatment, access control, incident management, and continuous improvement within the ISMS. ISO 27001 defines the requirements for an effective information security management system [R5].", styles["BodySmall"]), p("No direct statutory fine from ISO itself, but the company could lose certification, fail customer/vendor audits, breach contractual commitments, and face stronger evidence of negligence in litigation or regulator reviews.", styles["BodySmall"])],
        [p("<b>Consumer protection and sector regulators</b>", styles["BodySmall"]), p("If the firm serves U.S. customers or operates in regulated markets, regulators may view weak cloud controls as unfair or unsafe practices. The Uber settlement and Capital One OCC action show that cloud security failures can trigger enforcement [R8][R10].", styles["BodySmall"]), p("Civil penalties, consent orders, mandated audits, and reputational damage. In the Capital One case, the OCC assessed an $80 million penalty tied to cloud migration and risk-management deficiencies [R8].", styles["BodySmall"])],
    ]
    story.append(
        simple_table(
            compliance_rows,
            [3.3 * cm, 6.6 * cm, 6.7 * cm],
            PALETTE["navy"],
            body_bg=[(1, colors.white), (2, PALETTE["panel"]), (3, colors.white), (4, PALETTE["panel"])],
        )
    )

    story.append(p("d) Step-by-step incident response plan for the first 24 hours", styles["SubSection"]))
    story.append(
        p(
            "The company should treat this as a Severity 1 crisis. The goal in the first 24 hours is not full recovery; it is to stop ongoing damage, preserve evidence, understand scope, satisfy urgent notification duties, and prepare trustworthy communication. The timeline below follows modern incident response practice and is aligned with NIST incident-response guidance [R11][R12].",
            styles["Body"],
        )
    )
    story.append(timeline_diagram())
    story.append(p("Figure 2. Operational priorities for the first 24 hours after breach detection.", styles["Caption"]))

    ir_rows = [
        [p("<b>Time window</b>", styles["BodySmall"]), p("<b>Action</b>", styles["BodySmall"]), p("<b>Reason</b>", styles["BodySmall"])],
        [p("<b>0 - 1 hour</b>", styles["BodySmall"]), p("Declare a Severity 1 incident, activate the incident commander, involve security, cloud operations, legal, compliance, PR, and executive leadership. Freeze non-essential changes.", styles["BodySmall"]), p("A single command chain prevents confusion and preserves evidence integrity.", styles["BodySmall"])],
        [p("<b>0 - 2 hours</b>", styles["BodySmall"]), p("Contain suspected assets: quarantine compromised workloads, disable exposed endpoints, block suspicious IPs, shut down egress routes used for exfiltration, and revoke temporary sessions.", styles["BodySmall"]), p("Stops continuing theft while keeping enough systems alive for forensics.", styles["BodySmall"])],
        [p("<b>1 - 4 hours</b>", styles["BodySmall"]), p("Rotate secrets and credentials: IAM keys, API tokens, service-account credentials, database passwords, and KMS grants. Force MFA revalidation for privileged users.", styles["BodySmall"]), p("Prevents reuse of stolen privileges and limits re-entry.", styles["BodySmall"])],
        [p("<b>1 - 4 hours</b>", styles["BodySmall"]), p("Preserve evidence: snapshot instances, export cloud audit logs, database logs, WAF logs, EDR telemetry, and network flow data to an immutable forensic workspace.", styles["BodySmall"]), p("Evidence is needed for scope analysis, legal review, and later prosecution.", styles["BodySmall"])],
        [p("<b>4 - 8 hours</b>", styles["BodySmall"]), p("Determine scope: what data was accessed, whether PAN was decrypted, which systems were touched, how long the attacker stayed, and whether the breach is still active.", styles["BodySmall"]), p("Decision quality depends on reliable impact assessment.", styles["BodySmall"])],
        [p("<b>4 - 8 hours</b>", styles["BodySmall"]), p("Start mandatory notification preparation: inform acquiring bank/payment partners, cyber insurer, external forensic team, and privacy counsel. Prepare regulator notices where laws apply.", styles["BodySmall"]), p("Some obligations have strict deadlines, including GDPR's 72-hour rule when applicable.", styles["BodySmall"])],
        [p("<b>8 - 12 hours</b>", styles["BodySmall"]), p("Draft customer communication with confirmed facts only: what happened, what data is affected, what actions customers should take, and what support the company will provide.", styles["BodySmall"]), p("Transparent communication reduces panic, rumors, and secondary harm.", styles["BodySmall"])],
        [p("<b>8 - 16 hours</b>", styles["BodySmall"]), p("Deploy emergency controls: stricter WAF rules, deny-all egress by default, increased SIEM alert sensitivity, database activity monitoring, and temporary blocks on high-risk administrative actions.", styles["BodySmall"]), p("Hardens the environment while root cause analysis continues.", styles["BodySmall"])],
        [p("<b>12 - 24 hours</b>", styles["BodySmall"]), p("Brief the board and senior management with scope, legal exposure, affected records, containment status, customer support plan, and next 72-hour milestones.", styles["BodySmall"]), p("Leadership must approve major communications, spending, and external reporting.", styles["BodySmall"])],
        [p("<b>By 24 hours</b>", styles["BodySmall"]), p("Publish a documented action log and recovery roadmap covering containment status, forensic ownership, notification schedule, and service-restoration conditions.", styles["BodySmall"]), p("Creates accountability and a stable handoff into recovery and lessons learned.", styles["BodySmall"])],
    ]
    story.append(simple_table(ir_rows, [2.6 * cm, 8.0 * cm, 6.0 * cm], PALETTE["blue"], body_bg=[(1, colors.white), (2, PALETTE["panel"]), (3, colors.white), (4, PALETTE["panel"]), (5, colors.white), (6, PALETTE["panel"]), (7, colors.white), (8, PALETTE["panel"]), (9, colors.white)]))

    story.append(Spacer(1, 0.18 * cm))
    story.append(
        info_box(
            "Short conclusion for Question 1",
            "The breach was most likely caused by a breakdown across cloud configuration, key management, identity control, and detection. The prevention strategy is therefore multi-layered: tokenize or minimize card data, isolate the cardholder data environment, separate keys from workloads, and detect abnormal behavior early. The response strategy must prioritize containment, forensic preservation, and timely legal/regulatory action.",
            styles,
            bg=PALETTE["mint"],
            border=PALETTE["teal"],
        )
    )

    story.append(p("2. IaaS vs PaaS vs SaaS vs Serverless - Real-World Mapping", styles["Section"]))
    story.append(
        p(
            "NIST defines the three classic cloud service models as IaaS, PaaS, and SaaS [R1]. Serverless is typically treated as a highly managed cloud execution model built on top of the provider platform. In practice, the best model depends on the organization's need for speed, customization, operational effort, compliance control, and workload pattern.",
            styles["Body"],
        )
    )

    story.append(p("a) Matching each company to the best service model", styles["SubSection"]))
    mapping_rows = [
        [p("<b>Company</b>", styles["BodySmall"]), p("<b>Best model</b>", styles["BodySmall"]), p("<b>Two reasons</b>", styles["BodySmall"]), p("<b>Product example</b>", styles["BodySmall"])],
        [p("<b>Company A</b><br/>Startup building a mobile app quickly", styles["BodySmall"]), p("<b>PaaS</b>", styles["BodySmall"]), p("1. Developers can deploy code without managing servers or operating systems. 2. Built-in scaling, managed runtime, and faster CI/CD make time-to-market much shorter than IaaS.", styles["BodySmall"]), p("Google App Engine is a fully managed platform that emphasizes zero server management and quick deployment [R13].", styles["BodySmall"])],
        [p("<b>Company B</b><br/>Large bank needing full control", styles["BodySmall"]), p("<b>IaaS</b>", styles["BodySmall"]), p("1. The bank needs control over servers, operating systems, network segmentation, and hardening policies. 2. It can enforce custom compliance tooling, legacy controls, and deep forensic visibility.", styles["BodySmall"]), p("Amazon EC2 provides virtual servers where customers retain full control over the instance and OS [R14].", styles["BodySmall"])],
        [p("<b>Company C</b><br/>School needing email, documents, and video meetings immediately", styles["BodySmall"]), p("<b>SaaS</b>", styles["BodySmall"]), p("1. The school needs ready-to-use applications, not a development platform. 2. SaaS minimizes setup, support overhead, and training time while delivering collaboration tools immediately.", styles["BodySmall"]), p("Microsoft 365 provides email, Word, Excel, PowerPoint, cloud storage, and Teams-style collaboration as ready-to-use services [R15].", styles["BodySmall"])],
        [p("<b>Company D</b><br/>Online store wanting to run code only when an order is placed", styles["BodySmall"]), p("<b>Serverless</b>", styles["BodySmall"]), p("1. Execution is event-driven, so the function runs only when an order event occurs. 2. Billing is based on execution usage, which avoids paying for idle servers.", styles["BodySmall"]), p("AWS Lambda automatically scales and can scale down to zero during idle periods [R16].", styles["BodySmall"])],
    ]
    story.append(simple_table(mapping_rows, [3.0 * cm, 2.5 * cm, 7.0 * cm, 4.1 * cm], PALETTE["navy"], body_bg=[(1, colors.white), (2, PALETTE["panel"]), (3, colors.white), (4, PALETTE["panel"])]))
    story.append(Spacer(1, 0.22 * cm))
    story.append(service_model_diagram())
    story.append(p("Figure 3. The service models differ mainly in operational burden and degree of control.", styles["Caption"]))

    story.append(p("b) Comparison table across the four models", styles["SubSection"]))
    comparison_rows = [
        [p("<b>Model</b>", styles["BodySmall"]), p("<b>Cost pattern</b>", styles["BodySmall"]), p("<b>Level of control</b>", styles["BodySmall"]), p("<b>Scalability</b>", styles["BodySmall"]), p("<b>Best use case</b>", styles["BodySmall"])],
        [p("<b>SaaS</b>", styles["BodySmall"]), p("Predictable subscription per user or tenant.", styles["BodySmall"]), p("Lowest control. The provider manages the full application stack.", styles["BodySmall"]), p("Very high from the user side; scaling is mostly invisible.", styles["BodySmall"]), p("Standard business services such as email, collaboration, CRM, ERP, or LMS.", styles["BodySmall"])],
        [p("<b>PaaS</b>", styles["BodySmall"]), p("Moderate; pay for platform resources and application usage.", styles["BodySmall"]), p("Medium control. Users control code and data, while the provider manages runtime and much of the infrastructure.", styles["BodySmall"]), p("High and usually automatic.", styles["BodySmall"]), p("Rapid application development when teams want speed without server administration.", styles["BodySmall"])],
        [p("<b>Serverless</b>", styles["BodySmall"]), p("Pay per invocation, duration, memory, or event volume.", styles["BodySmall"]), p("Low to medium control. Fine control over code logic, limited control over underlying runtime behavior.", styles["BodySmall"]), p("Excellent for bursty event-driven workloads; scales rapidly and can scale to zero.", styles["BodySmall"]), p("Functions, APIs, queues, event handlers, image processing, notifications, and order triggers.", styles["BodySmall"])],
        [p("<b>IaaS</b>", styles["BodySmall"]), p("Variable; pay for compute, storage, bandwidth, and management overhead.", styles["BodySmall"]), p("Highest control. Users manage VMs, OS, middleware, patching, and much of network design.", styles["BodySmall"]), p("High, but scaling often requires additional architecture and automation.", styles["BodySmall"]), p("Regulated workloads, legacy systems, custom network topologies, and maximum configuration flexibility.", styles["BodySmall"])],
    ]
    story.append(simple_table(comparison_rows, [2.3 * cm, 3.0 * cm, 4.2 * cm, 3.2 * cm, 4.3 * cm], PALETTE["blue"], body_bg=[(1, colors.white), (2, PALETTE["panel"]), (3, colors.white), (4, PALETTE["panel"])]))

    story.append(p("c) Migration challenges when moving from SaaS to PaaS", styles["SubSection"]))
    story.append(
        p(
            "Moving from SaaS to PaaS is not a simple upgrade. It shifts the company from consuming a finished application to building and operating its own application logic on a managed platform. That increases flexibility, but it also increases responsibility.",
            styles["Body"],
        )
    )
    story.append(
        bullet_list(
            [
                "<b>Data extraction and portability:</b> SaaS products often store data in provider-specific schemas. Exporting clean historical data, attachments, permissions, and audit records can be difficult and time-consuming.",
                "<b>Feature replacement:</b> Built-in SaaS capabilities such as reporting, workflows, notifications, SSO integration, and role management may need to be redesigned or rebuilt on the PaaS platform.",
                "<b>Security ownership increases:</b> Under PaaS, the company must design authorization logic, application security testing, backup strategy, API protection, and part of incident response itself.",
                "<b>Integration rework:</b> Existing SaaS integrations may break because the enterprise now exposes custom APIs and event flows instead of consuming a standard vendor interface.",
                "<b>Skill and team gap:</b> The organization needs developers, DevSecOps practices, release management, and observability skills that were not necessary when using SaaS only.",
                "<b>Downtime and change management risk:</b> User retraining, data migration windows, cutover rollback plans, and parallel-run validation are needed to avoid business disruption.",
            ],
            styles["BodySmall"],
        )
    )
    story.append(
        p(
            "Therefore, the main trade-off is clear: SaaS offers convenience and lower operational burden, while PaaS offers customization at the cost of more engineering work and more direct security responsibility.",
            styles["Body"],
        )
    )

    story.append(p("d) Recommended model for a government hospital storing patient records", styles["SubSection"]))
    story.append(
        p(
            "I would recommend <b>PaaS</b> hosted on a government-approved or healthcare-compliant cloud, combined with managed databases and strict identity controls. My reason is that a government hospital usually needs both strong compliance and strong customization. It must integrate with laboratory systems, radiology, appointment systems, citizen identity systems, and public reporting requirements. SaaS can be secure, but it may restrict workflow customization or data-location control. IaaS offers maximum control, but it pushes patching, database hardening, backup engineering, and much of the operational risk back onto the hospital's IT team.",
            styles["Body"],
        )
    )
    story.append(
        bullet_list(
            [
                "PaaS gives a balanced security model: the provider manages much of the infrastructure hardening, while the hospital still controls the application, data model, identity policy, and audit logic.",
                "Healthcare workloads benefit from managed encryption, database backups, audit trails, role-based access control, and standardized APIs such as FHIR. HHS cloud guidance also makes clear that cloud services can be used for protected health information if the organization satisfies its privacy and security obligations [R17].",
                "A healthcare-focused platform example is Azure Health Data Services, which is designed for protected health information and highlights compliance-oriented controls such as role-based access and audit boundaries [R18].",
            ],
            styles["BodySmall"],
            bullet_color=PALETTE["teal"],
        )
    )
    story.append(
        info_box(
            "Practical recommendation",
            "For a hospital, the safest strategy is usually not the model with the most control, but the model that keeps security controls strong while reducing local operational burden. That is why PaaS is a strong recommendation for secure patient-record systems: it offers more flexibility than SaaS and less operational risk than pure IaaS.",
            styles,
            bg=PALETTE["mint"],
            border=PALETTE["teal"],
        )
    )

    story.append(Spacer(1, 0.2 * cm))
    story.append(HRFlowable(width="100%", thickness=0.8, color=PALETTE["line"]))
    story.append(Spacer(1, 0.2 * cm))
    story.append(p("Overall Conclusion", styles["Section"]))
    story.append(
        p(
            "This assignment shows that cloud architecture is not only about choosing a provider; it is about choosing the right control model, protecting sensitive data with layered security, and responding rapidly when controls fail. In the breach scenario, the correct answer is a defense-in-depth architecture with tokenization, encryption, least privilege, network segmentation, and continuous detection. In the service-model scenario, the correct answer is not one universal model, but selecting the model that best fits business speed, compliance, and customization requirements.",
            styles["Body"],
        )
    )

    story.append(p("References", styles["Section"]))
    references = [
        "[R1] NIST SP 800-145, The NIST Definition of Cloud Computing. CSRC, https://csrc.nist.gov/pubs/sp/800/145/final (accessed 15 March 2026).",
        "[R2] EUR-Lex, GDPR Article 83 - administrative fines, https://eur-lex.europa.eu/eli/reg/2016/679/art_83/oj/eng (accessed 15 March 2026).",
        "[R3] PCI Security Standards Council FAQ 1222 - stored PAN must be rendered unreadable, https://www.pcisecuritystandards.org/faq/articles/Frequently_Asked_Question/does-cardholder-name-expiration-date-etc-need-to-be-rendered-unreadable-if-stored-in-conjunction-with-the-pan-primary-account-number/ (accessed 15 March 2026).",
        "[R4] PCI Security Standards Council FAQ 1089 - hashing PAN and PCI DSS scope, https://www.pcisecuritystandards.org/faq/articles/Frequently_Asked_Question/how-can-hashing-be-used-to-protect-primary-account-numbers-pan-and-in-what-circumstances-can-hashed-pans-be-considered-out-of-scope-for-pci-dss/ (accessed 15 March 2026).",
        "[R5] ISO/IEC 27001:2022 overview, ISO, https://www.iso.org/standard/27001 (accessed 15 March 2026).",
        "[R6] DOJ case summary, United States v. Paige Thompson, https://www.justice.gov/usao-wdwa/united-states-v-paige-thompson (accessed 15 March 2026).",
        "[R7] DOJ press release on Capital One-related conviction, https://www.justice.gov/usao-wdwa/pr/former-seattle-tech-worker-convicted-wire-fraud-and-computer-intrusions (accessed 15 March 2026).",
        "[R8] OCC news release on Capital One penalty, https://www.occ.treas.gov/news-issuances/news-releases/2020/nr-occ-2020-101.html (accessed 15 March 2026).",
        "[R9] EUR-Lex, GDPR Article 33 - 72 hour breach notification, https://eur-lex.europa.eu/legal-content/ES/ALL/?uri=uriserv:OJ.L_.2016.119.01.0001.01.ENG (accessed 15 March 2026).",
        "[R10] FTC final approval of Uber settlement, https://www.ftc.gov/news-events/news/press-releases/2018/10/federal-trade-commission-gives-final-approval-settlement-uber (accessed 15 March 2026).",
        "[R11] NIST Incident Response project page, https://csrc.nist.gov/projects/incident-response (accessed 15 March 2026).",
        "[R12] NIST SP 800-61 Rev. 2 publication page, https://csrc.nist.gov/pubs/sp/800/61/r2/final (accessed 15 March 2026).",
        "[R13] Google App Engine product page, https://cloud.google.com/appengine (accessed 15 March 2026).",
        "[R14] Amazon EC2 instances user guide, https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Instances.html (accessed 15 March 2026).",
        "[R15] Microsoft 365 Business Basic product page, https://www.microsoft.com/en-us/microsoft-365/business/microsoft-365-business-basic (accessed 15 March 2026).",
        "[R16] AWS Lambda features, https://aws.amazon.com/lambda/features/ (accessed 15 March 2026).",
        "[R17] HHS guidance on HIPAA and cloud computing, https://www.hhs.gov/hipaa/for-professionals/special-topics/health-information-technology/cloud-computing/index.html (accessed 15 March 2026).",
        "[R18] Azure Health Data Services overview, https://azure.microsoft.com/en-us/products/health-data-services/ (accessed 15 March 2026).",
    ]
    for ref in references:
        story.append(p(ref, styles["Ref"]))
    return story


def render_preview(pdf_path: Path):
    for png_path in PREVIEW_DIR.glob("*.png"):
        png_path.unlink()
    doc = fitz.open(pdf_path)
    for page_index in range(len(doc)):
        page = doc.load_page(page_index)
        pix = page.get_pixmap(matrix=fitz.Matrix(1.7, 1.7), alpha=False)
        pix.save(PREVIEW_DIR / f"page_{page_index + 1}.png")
    doc.close()


def build_pdf():
    ensure_dirs()
    styles = build_styles()
    doc = SimpleDocTemplate(
        str(OUTPUT_PDF),
        pagesize=A4,
        topMargin=2.0 * cm,
        bottomMargin=1.7 * cm,
        leftMargin=1.7 * cm,
        rightMargin=1.7 * cm,
        title="Architecture of Cloud - Assignment 3",
        author="OpenAI Codex",
        subject="Cloud security and cloud service model assignment",
    )
    story = build_story(styles)
    doc.build(story, onFirstPage=on_first_page, onLaterPages=on_later_pages)
    render_preview(OUTPUT_PDF)


if __name__ == "__main__":
    build_pdf()

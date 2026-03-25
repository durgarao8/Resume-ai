"""
PDF Resume Generator using ReportLab
"""
import io
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, HRFlowable, ListFlowable, ListItem
)
from reportlab.lib.enums import TA_LEFT, TA_CENTER


# ── Color palette ────────────────────────────────────────────────────────────
PRIMARY   = colors.HexColor("#6366f1")   # indigo
DARK      = colors.HexColor("#1f2937")   # near-black
GRAY      = colors.HexColor("#6b7280")
LIGHT_BG  = colors.HexColor("#f3f4f6")


def _styles():
    base = getSampleStyleSheet()

    name_style = ParagraphStyle("Name", parent=base["Title"],
                                fontSize=22, textColor=PRIMARY,
                                spaceAfter=2, alignment=TA_CENTER, fontName="Helvetica-Bold")

    contact_style = ParagraphStyle("Contact", parent=base["Normal"],
                                   fontSize=9, textColor=GRAY,
                                   alignment=TA_CENTER, spaceAfter=4)

    section_style = ParagraphStyle("Section", parent=base["Normal"],
                                   fontSize=12, textColor=PRIMARY,
                                   fontName="Helvetica-Bold",
                                   spaceBefore=10, spaceAfter=3)

    job_title_style = ParagraphStyle("JobTitle", parent=base["Normal"],
                                     fontSize=11, textColor=DARK,
                                     fontName="Helvetica-Bold", spaceAfter=1)

    subtitle_style = ParagraphStyle("Subtitle", parent=base["Normal"],
                                    fontSize=9, textColor=GRAY,
                                    spaceAfter=3, fontName="Helvetica-Oblique")

    body_style = ParagraphStyle("Body", parent=base["Normal"],
                                fontSize=9, textColor=DARK,
                                spaceAfter=3, leading=13)

    bullet_style = ParagraphStyle("Bullet", parent=base["Normal"],
                                  fontSize=9, textColor=DARK,
                                  leftIndent=12, spaceAfter=2, leading=13)

    return {
        "name": name_style, "contact": contact_style,
        "section": section_style, "job_title": job_title_style,
        "subtitle": subtitle_style, "body": body_style,
        "bullet": bullet_style,
    }


def _divider():
    return HRFlowable(width="100%", thickness=1, color=PRIMARY, spaceAfter=4, spaceBefore=2)


def generate_pdf(resume: dict) -> bytes:
    """Generate a PDF resume and return bytes."""
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(
        buffer, pagesize=letter,
        leftMargin=0.65*inch, rightMargin=0.65*inch,
        topMargin=0.6*inch, bottomMargin=0.6*inch
    )
    S = _styles()
    story = []

    # ── Header ────────────────────────────────────────────────────────────
    story.append(Paragraph(resume.get("name", ""), S["name"]))

    contact_parts = [
        resume.get("email", ""),
        resume.get("phone", ""),
        resume.get("location", ""),
    ]
    contact_line = "  •  ".join(p for p in contact_parts if p)
    story.append(Paragraph(contact_line, S["contact"]))

    links = []
    if resume.get("linkedin"): links.append(resume["linkedin"])
    if resume.get("github"):   links.append(resume["github"])
    if links:
        story.append(Paragraph("  •  ".join(links), S["contact"]))

    story.append(Spacer(1, 4))

    # ── Job Title ─────────────────────────────────────────────────────────
    if resume.get("job_title"):
        story.append(Paragraph(resume["job_title"], S["job_title"]))

    # ── Summary ───────────────────────────────────────────────────────────
    if resume.get("summary"):
        story.append(Paragraph("PROFESSIONAL SUMMARY", S["section"]))
        story.append(_divider())
        story.append(Paragraph(resume["summary"], S["body"]))

    # ── Skills ────────────────────────────────────────────────────────────
    skills = resume.get("skills", [])
    if skills:
        story.append(Paragraph("SKILLS", S["section"]))
        story.append(_divider())
        story.append(Paragraph(" • ".join(skills), S["body"]))

    # ── Experience ────────────────────────────────────────────────────────
    experience = resume.get("experience", [])
    if experience:
        story.append(Paragraph("WORK EXPERIENCE", S["section"]))
        story.append(_divider())
        for exp in experience:
            story.append(Paragraph(
                f"<b>{exp.get('role', '')}</b> — {exp.get('company', '')}",
                S["job_title"]
            ))
            story.append(Paragraph(exp.get("duration", ""), S["subtitle"]))
            for bullet in exp.get("bullets", []):
                story.append(Paragraph(f"• {bullet}", S["bullet"]))
            story.append(Spacer(1, 4))

    # ── Education ─────────────────────────────────────────────────────────
    edu = resume.get("education", {})
    if edu.get("degree"):
        story.append(Paragraph("EDUCATION", S["section"]))
        story.append(_divider())
        story.append(Paragraph(
            f"<b>{edu['degree']}</b> — {edu.get('school', '')}",
            S["job_title"]
        ))
        details = edu.get("year", "")
        if edu.get("gpa"):
            details += f"  |  GPA: {edu['gpa']}"
        if details:
            story.append(Paragraph(details, S["subtitle"]))

    # ── Projects ──────────────────────────────────────────────────────────
    projects = resume.get("projects", [])
    if projects and any(p.get("name") for p in projects):
        story.append(Paragraph("PROJECTS", S["section"]))
        story.append(_divider())
        for proj in projects:
            if proj.get("name"):
                story.append(Paragraph(
                    f"<b>{proj['name']}</b>: {proj.get('description', '')}",
                    S["body"]
                ))

    # ── Certifications ────────────────────────────────────────────────────
    certs = resume.get("certifications", [])
    if certs:
        story.append(Paragraph("CERTIFICATIONS", S["section"]))
        story.append(_divider())
        story.append(Paragraph(" • ".join(certs), S["body"]))

    doc.build(story)
    buffer.seek(0)
    return buffer.read()

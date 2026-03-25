"""
HTML Resume Generator - produces a beautiful, print-ready HTML resume
"""


def generate_html(resume: dict) -> str:
    """Generate a styled HTML resume string."""

    name     = resume.get("name", "")
    email    = resume.get("email", "")
    phone    = resume.get("phone", "")
    location = resume.get("location", "")
    linkedin = resume.get("linkedin", "")
    github   = resume.get("github", "")
    title    = resume.get("job_title", "")
    summary  = resume.get("summary", "")
    skills   = resume.get("skills", [])
    edu      = resume.get("education", {})
    certs    = resume.get("certifications", [])

    # Contact bar
    contact_items = []
    if email:    contact_items.append(f'<a href="mailto:{email}">{email}</a>')
    if phone:    contact_items.append(phone)
    if location: contact_items.append(location)
    if linkedin: contact_items.append(f'<a href="https://{linkedin}" target="_blank">{linkedin}</a>')
    if github:   contact_items.append(f'<a href="https://{github}" target="_blank">{github}</a>')
    contact_html = " &nbsp;|&nbsp; ".join(contact_items)

    # Skills
    skills_html = "".join(f'<span class="skill-tag">{s}</span>' for s in skills)

    # Experience
    exp_html = ""
    for exp in resume.get("experience", []):
        bullets = "".join(f"<li>{b}</li>" for b in exp.get("bullets", []))
        exp_html += f"""
        <div class="exp-block">
            <div class="exp-header">
                <div>
                    <span class="exp-role">{exp.get('role','')}</span>
                    <span class="exp-company"> — {exp.get('company','')}</span>
                </div>
                <span class="exp-duration">{exp.get('duration','')}</span>
            </div>
            <ul class="bullets">{bullets}</ul>
        </div>"""

    # Education
    edu_html = ""
    if edu.get("degree"):
        gpa_str = f" &nbsp;|&nbsp; GPA: {edu['gpa']}" if edu.get("gpa") else ""
        edu_html = f"""
        <div class="edu-block">
            <span class="exp-role">{edu['degree']}</span>
            <span class="exp-company"> — {edu.get('school','')}</span>
            <div class="exp-duration">{edu.get('year','')}{gpa_str}</div>
        </div>"""

    # Projects
    proj_html = ""
    for p in resume.get("projects", []):
        if p.get("name"):
            proj_html += f'<div class="proj-item"><b>{p["name"]}</b>: {p.get("description","")}</div>'

    # Certifications
    cert_html = ", ".join(certs) if certs else ""

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1.0"/>
<title>{name} — Resume</title>
<style>
  *, *::before, *::after {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    font-family: 'Segoe UI', Arial, sans-serif;
    background: #f3f4f6;
    color: #1f2937;
    padding: 2rem;
  }}
  .page {{
    max-width: 860px;
    margin: 0 auto;
    background: #fff;
    border-radius: 12px;
    box-shadow: 0 4px 24px rgba(99,102,241,.12);
    overflow: hidden;
  }}
  /* Header */
  .header {{
    background: linear-gradient(135deg, #6366f1, #8b5cf6);
    color: #fff;
    padding: 2rem 2.5rem 1.5rem;
  }}
  .header h1 {{ font-size: 2rem; letter-spacing: .5px; }}
  .header .job-title {{ font-size: 1.05rem; opacity: .85; margin-top: .3rem; }}
  .contact-bar {{ margin-top: .8rem; font-size: .85rem; opacity: .9; }}
  .contact-bar a {{ color: #c7d2fe; text-decoration: none; }}
  .contact-bar a:hover {{ text-decoration: underline; }}

  /* Body */
  .body {{ padding: 1.8rem 2.5rem; }}

  /* Section */
  .section {{ margin-bottom: 1.4rem; }}
  .section-title {{
    font-size: .72rem;
    font-weight: 700;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    color: #6366f1;
    border-bottom: 2px solid #e0e7ff;
    padding-bottom: .3rem;
    margin-bottom: .8rem;
  }}

  /* Summary */
  .summary {{ font-size: .93rem; line-height: 1.6; color: #374151; }}

  /* Skills */
  .skills-wrap {{ display: flex; flex-wrap: wrap; gap: .4rem; }}
  .skill-tag {{
    background: #e0e7ff;
    color: #4338ca;
    border-radius: 20px;
    padding: .25rem .75rem;
    font-size: .8rem;
    font-weight: 600;
  }}

  /* Experience */
  .exp-block {{ margin-bottom: 1rem; }}
  .exp-header {{ display: flex; justify-content: space-between; align-items: baseline; flex-wrap: wrap; }}
  .exp-role {{ font-weight: 700; font-size: .97rem; }}
  .exp-company {{ font-size: .95rem; color: #4b5563; }}
  .exp-duration {{ font-size: .82rem; color: #6b7280; font-style: italic; }}
  .bullets {{ padding-left: 1.2rem; margin-top: .4rem; }}
  .bullets li {{ font-size: .88rem; line-height: 1.55; color: #374151; margin-bottom: .2rem; }}

  /* Education */
  .edu-block {{ margin-bottom: .5rem; }}

  /* Projects */
  .proj-item {{ font-size: .88rem; margin-bottom: .5rem; line-height: 1.5; }}

  /* Certs */
  .cert-text {{ font-size: .88rem; color: #374151; }}

  /* Print */
  @media print {{
    body {{ background: #fff; padding: 0; }}
    .page {{ box-shadow: none; border-radius: 0; }}
  }}
</style>
</head>
<body>
<div class="page">

  <!-- HEADER -->
  <div class="header">
    <h1>{name}</h1>
    <div class="job-title">{title}</div>
    <div class="contact-bar">{contact_html}</div>
  </div>

  <!-- BODY -->
  <div class="body">

    {"<div class='section'><div class='section-title'>Professional Summary</div><p class='summary'>" + summary + "</p></div>" if summary else ""}

    {"<div class='section'><div class='section-title'>Skills</div><div class='skills-wrap'>" + skills_html + "</div></div>" if skills else ""}

    {"<div class='section'><div class='section-title'>Work Experience</div>" + exp_html + "</div>" if exp_html else ""}

    {"<div class='section'><div class='section-title'>Education</div>" + edu_html + "</div>" if edu_html else ""}

    {"<div class='section'><div class='section-title'>Projects</div>" + proj_html + "</div>" if proj_html else ""}

    {"<div class='section'><div class='section-title'>Certifications</div><div class='cert-text'>" + cert_html + "</div></div>" if cert_html else ""}

  </div>
</div>
</body>
</html>"""

    return html

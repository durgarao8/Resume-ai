import streamlit as st
import anthropic
import json
from pdf_generator import generate_pdf
from html_generator import generate_html

# Page config
st.set_page_config(page_title="Resume.AI", page_icon="📄", layout="wide")

# Custom CSS
st.markdown("""
<style>
    .main-title {
        font-size: 2.5rem;
        font-weight: 800;
        background: linear-gradient(90deg, #6366f1, #8b5cf6);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 0.2rem;
    }
    .subtitle {
        text-align: center;
        color: #6b7280;
        margin-bottom: 2rem;
    }
    .section-header {
        color: #6366f1;
        font-weight: 700;
        border-bottom: 2px solid #e5e7eb;
        padding-bottom: 0.3rem;
        margin-top: 1.5rem;
    }
    .stButton>button {
        background: linear-gradient(90deg, #6366f1, #8b5cf6);
        color: white;
        border: none;
        padding: 0.6rem 2rem;
        border-radius: 8px;
        font-weight: 600;
        width: 100%;
    }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-title">📄 Resume.AI</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Fill in your details and let AI craft your perfect resume</div>', unsafe_allow_html=True)

# ── INPUT FORM ──────────────────────────────────────────────────────────────
with st.form("resume_form"):

    # Personal Info
    st.markdown('<div class="section-header">👤 Personal Information</div>', unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    with col1:
        full_name   = st.text_input("Full Name *", placeholder="John Doe")
        email       = st.text_input("Email *", placeholder="john@example.com")
        phone       = st.text_input("Phone", placeholder="+1 234 567 8900")
    with col2:
        location    = st.text_input("Location", placeholder="New York, USA")
        linkedin    = st.text_input("LinkedIn URL", placeholder="linkedin.com/in/johndoe")
        github      = st.text_input("GitHub / Portfolio", placeholder="github.com/johndoe")

    # Professional Summary
    st.markdown('<div class="section-header">💼 Professional Summary</div>', unsafe_allow_html=True)
    job_title   = st.text_input("Desired Job Title *", placeholder="Senior Software Engineer")
    years_exp   = st.slider("Years of Experience", 0, 30, 2)
    summary_hints = st.text_area("Key highlights (optional – AI will enhance these)",
                                  placeholder="e.g. Full-stack developer passionate about scalable systems...",
                                  height=80)

    # Skills
    st.markdown('<div class="section-header">🛠️ Skills</div>', unsafe_allow_html=True)
    skills = st.text_area("Skills (comma-separated) *",
                           placeholder="Python, Machine Learning, React, AWS, SQL, Docker",
                           height=80)

    # Work Experience
    st.markdown('<div class="section-header">🏢 Work Experience</div>', unsafe_allow_html=True)
    st.caption("Add up to 3 positions")
    experiences = []
    for i in range(1, 4):
        with st.expander(f"Position {i}" + (" (required)" if i == 1 else " (optional)")):
            c1, c2 = st.columns(2)
            with c1:
                comp  = st.text_input("Company",   key=f"comp{i}",  placeholder="Google")
                role  = st.text_input("Job Title",  key=f"role{i}",  placeholder="Software Engineer")
            with c2:
                start = st.text_input("Start Date", key=f"start{i}", placeholder="Jan 2022")
                end   = st.text_input("End Date",   key=f"end{i}",   placeholder="Present")
            desc  = st.text_area("Responsibilities / Achievements", key=f"desc{i}",
                                  placeholder="Led development of...", height=80)
            if comp and role:
                experiences.append({"company": comp, "role": role,
                                    "start": start, "end": end, "description": desc})

    # Education
    st.markdown('<div class="section-header">🎓 Education</div>', unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    with col1:
        degree  = st.text_input("Degree *", placeholder="B.Tech Computer Science")
        school  = st.text_input("Institution *", placeholder="MIT")
    with col2:
        grad_yr = st.text_input("Graduation Year", placeholder="2022")
        gpa     = st.text_input("GPA / Percentage (optional)", placeholder="3.8/4.0")

    # Projects
    st.markdown('<div class="section-header">🚀 Projects (optional)</div>', unsafe_allow_html=True)
    projects = st.text_area("Describe your notable projects",
                             placeholder="Project Name – Built a real-time chat app using WebSockets and React...",
                             height=100)

    # Certifications
    st.markdown('<div class="section-header">📜 Certifications (optional)</div>', unsafe_allow_html=True)
    certs = st.text_area("Certifications", placeholder="AWS Certified Developer, Google Cloud Professional",
                          height=60)

    # Resume style
    st.markdown('<div class="section-header">🎨 Resume Style</div>', unsafe_allow_html=True)
    style = st.selectbox("Choose a resume tone", ["Professional", "Creative", "Minimalist", "ATS-Optimized"])

    submitted = st.form_submit_button("✨ Generate My Resume")


# ── GENERATION ───────────────────────────────────────────────────────────────
if submitted:
    if not full_name or not email or not job_title or not skills or not degree or not school:
        st.error("Please fill in all required (*) fields.")
    else:
        user_data = {
            "full_name": full_name, "email": email, "phone": phone,
            "location": location, "linkedin": linkedin, "github": github,
            "job_title": job_title, "years_experience": years_exp,
            "summary_hints": summary_hints, "skills": skills,
            "experiences": experiences, "degree": degree, "school": school,
            "graduation_year": grad_yr, "gpa": gpa,
            "projects": projects, "certifications": certs, "style": style,
        }

        with st.spinner("🤖 AI is crafting your resume..."):
            try:
                resume_json = generate_resume_with_ai(user_data)
                if resume_json:
                    st.success("✅ Resume generated successfully!")

                    # Preview
                    st.markdown("---")
                    st.subheader("📋 Resume Preview")
                    display_resume_preview(resume_json)

                    # Downloads
                    st.markdown("---")
                    st.subheader("⬇️ Download Your Resume")
                    col1, col2 = st.columns(2)

                    with col1:
                        pdf_bytes = generate_pdf(resume_json)
                        st.download_button("📥 Download PDF", data=pdf_bytes,
                                           file_name=f"{full_name.replace(' ','_')}_Resume.pdf",
                                           mime="application/pdf")
                    with col2:
                        html_content = generate_html(resume_json)
                        st.download_button("🌐 Download HTML", data=html_content,
                                           file_name=f"{full_name.replace(' ','_')}_Resume.html",
                                           mime="text/html")

            except Exception as e:
                st.error(f"Error: {e}")


def generate_resume_with_ai(data: dict) -> dict:
    """Call Claude API to generate structured resume content."""
    client = anthropic.Anthropic()

    prompt = f"""
You are a professional resume writer. Based on the user data below, generate a polished, {data['style']} resume.

Return ONLY a valid JSON object (no markdown, no extra text) with this exact structure:
{{
  "name": "",
  "email": "",
  "phone": "",
  "location": "",
  "linkedin": "",
  "github": "",
  "job_title": "",
  "summary": "2-3 sentence professional summary",
  "skills": ["skill1", "skill2", ...],
  "experience": [
    {{
      "company": "",
      "role": "",
      "duration": "Jan 2022 – Present",
      "bullets": ["achievement 1", "achievement 2", "achievement 3"]
    }}
  ],
  "education": {{
    "degree": "",
    "school": "",
    "year": "",
    "gpa": ""
  }},
  "projects": [
    {{"name": "", "description": ""}}
  ],
  "certifications": ["cert1", "cert2"]
}}

USER DATA:
{json.dumps(data, indent=2)}

Rules:
- Enhance bullet points to be action-oriented with metrics where possible
- Write a compelling summary based on the hints and experience
- Keep it concise and impactful
- Skills should be a clean list
- Return ONLY the JSON, nothing else
"""

    message = client.messages.create(
        model="claude-opus-4-5",
        max_tokens=2000,
        messages=[{"role": "user", "content": prompt}]
    )

    raw = message.content[0].text.strip()
    # Strip markdown fences if present
    if raw.startswith("```"):
        raw = raw.split("```")[1]
        if raw.startswith("json"):
            raw = raw[4:]
    return json.loads(raw.strip())


def display_resume_preview(r: dict):
    """Show a nice in-app preview."""
    st.markdown(f"## {r.get('name','')}")
    contact_parts = [r.get('email',''), r.get('phone',''), r.get('location','')]
    st.markdown(" | ".join(p for p in contact_parts if p))
    if r.get('linkedin'): st.markdown(f"[LinkedIn]({r['linkedin']})", unsafe_allow_html=True)

    st.markdown(f"**🎯 {r.get('job_title','')}**")
    st.markdown(r.get('summary',''))

    if r.get('skills'):
        st.markdown("**🛠️ Skills**")
        st.markdown(", ".join(r['skills']))

    if r.get('experience'):
        st.markdown("**🏢 Experience**")
        for exp in r['experience']:
            st.markdown(f"**{exp['role']}** @ {exp['company']} — _{exp['duration']}_")
            for b in exp.get('bullets', []):
                st.markdown(f"- {b}")

    edu = r.get('education', {})
    if edu.get('degree'):
        st.markdown("**🎓 Education**")
        gpa_str = f" | GPA: {edu['gpa']}" if edu.get('gpa') else ""
        st.markdown(f"**{edu['degree']}** — {edu['school']} ({edu['year']}){gpa_str}")

    if r.get('projects'):
        st.markdown("**🚀 Projects**")
        for p in r['projects']:
            st.markdown(f"**{p['name']}**: {p['description']}")

    if r.get('certifications'):
        st.markdown("**📜 Certifications**")
        st.markdown(", ".join(r['certifications']))

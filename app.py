import os
import json
import time
from html import escape

import streamlit as st
from pypdf import PdfReader
import docx
from groq import Groq


# ==========================================
# PAGE CONFIGURATION
# ==========================================
st.set_page_config(
    page_title="TalentLens | AI CV Analyzer",
    page_icon="✦",
    layout="wide",
)


# ==========================================
# TALENTLENS - 5 SECOND WELCOME SCREEN
# ==========================================
# Shows once when a new Streamlit browser session starts.
if "talentlens_welcome_shown" not in st.session_state:
    splash_html = """
    <style>
        .tl-splash {
            box-sizing: border-box;
            min-height: 84vh;
            padding: 34px;
            border: 1px solid rgba(139, 130, 255, .35);
            border-radius: 24px;
            color: #ffffff;
            background:
                radial-gradient(circle at 82% 18%, rgba(55, 48, 163, .55), transparent 34%),
                radial-gradient(circle at 12% 88%, rgba(95, 35, 160, .38), transparent 34%),
                linear-gradient(135deg, #030817 0%, #071b45 55%, #100b36 100%);
            display: flex;
            flex-direction: column;
            justify-content: space-between;
            overflow: hidden;
            font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
            animation: tl-appear .7s ease both;
        }

        @keyframes tl-appear {
            from { opacity: 0; transform: translateY(8px) scale(.985); }
            to { opacity: 1; transform: translateY(0) scale(1); }
        }

        .tl-brand {
            font-size: 25px;
            font-weight: 850;
            letter-spacing: -.7px;
        }

        .tl-brand span {
            color: #9b91ff;
        }

        .tl-brand small {
            display: block;
            margin-top: 3px;
            color: #aebcff;
            font-size: 12px;
            font-weight: 450;
            letter-spacing: .4px;
        }

        .tl-center {
            padding: 28px 8px;
            text-align: center;
        }

        .tl-pill {
            display: inline-block;
            padding: 10px 21px;
            border: 1px solid rgba(150, 145, 255, .42);
            border-radius: 999px;
            background: rgba(46, 48, 104, .58);
            color: #d8d7ff;
            font-size: 14px;
            animation: tl-float 2.2s ease-in-out infinite;
        }

        @keyframes tl-float {
            0%, 100% { transform: translateY(0); }
            50% { transform: translateY(-6px); }
        }

        .tl-title {
            margin: 18px 0 5px;
            font-size: clamp(46px, 7vw, 82px);
            line-height: 1.05;
            font-weight: 900;
            letter-spacing: -3px;
            background: linear-gradient(95deg, #ffffff 12%, #a69aff 55%, #24c8ff 100%);
            -webkit-background-clip: text;
            background-clip: text;
            color: transparent;
        }

        .tl-subtitle {
            color: #e0e7ff;
            font-size: clamp(17px, 2.4vw, 25px);
        }

        .tl-tagline {
            margin-top: 16px;
            color: #a9a2ff;
            font-size: 14px;
            font-weight: 700;
            letter-spacing: 3px;
        }

        .tl-loading {
            max-width: 550px;
            margin: 32px auto 0;
            padding: 21px 24px;
            border: 1px solid rgba(145, 145, 255, .25);
            border-radius: 19px;
            background: rgba(255, 255, 255, .065);
            box-shadow: 0 16px 50px rgba(0, 0, 0, .16);
        }

        .tl-loading-text {
            color: #ffffff;
            font-size: 17px;
            font-weight: 650;
        }

        .tl-track {
            height: 8px;
            margin-top: 17px;
            overflow: hidden;
            border-radius: 99px;
            background: rgba(132, 139, 220, .24);
        }

        .tl-progress {
            width: 0%;
            height: 100%;
            border-radius: inherit;
            background: linear-gradient(90deg, #20caff, #8b5cf6, #bd70ff);
            animation: tl-load 5s linear forwards;
        }

        @keyframes tl-load {
            from { width: 0%; }
            to { width: 100%; }
        }

        .tl-features {
            display: grid;
            grid-template-columns: repeat(4, minmax(0, 1fr));
            gap: 12px;
            color: #e0e2ff;
            text-align: center;
            font-size: 13px;
        }

        .tl-feature-icon {
            margin-bottom: 8px;
            font-size: 29px;
        }

        .tl-feature {
            padding: 12px 6px;
            border-right: 1px solid rgba(160, 160, 255, .12);
        }

        .tl-feature:last-child {
            border-right: 0;
        }

        @media (max-width: 650px) {
            .tl-splash { min-height: 78vh; padding: 22px; }
            .tl-features { grid-template-columns: repeat(2, minmax(0, 1fr)); }
            .tl-feature:nth-child(2) { border-right: 0; }
            .tl-title { letter-spacing: -1.5px; }
        }
    </style>

    <section class="tl-splash">
        <div class="tl-brand">
            ✦ Talent<span>Lens</span>
            <small>AI Career Intelligence</small>
        </div>

        <div class="tl-center">
            <div class="tl-pill">✨ Welcome to TalentLens</div>
            <div class="tl-title">TalentLens</div>
            <div class="tl-subtitle">Your AI-Powered CV Analyzer</div>
            <div class="tl-tagline">ANALYZE&nbsp; • &nbsp;IMPROVE&nbsp; • &nbsp;GROW</div>

            <div class="tl-loading">
                <div class="tl-loading-text">✨ Welcome! Let's analyze your CV...</div>
                <div class="tl-track"><div class="tl-progress"></div></div>
            </div>
        </div>

        <div class="tl-features">
            <div class="tl-feature">
                <div class="tl-feature-icon">🎯</div>
                Get Your CV Score
            </div>
            <div class="tl-feature">
                <div class="tl-feature-icon">📊</div>
                Discover Skill Gaps
            </div>
            <div class="tl-feature">
                <div class="tl-feature-icon">💡</div>
                Personalized Suggestions
            </div>
            <div class="tl-feature">
                <div class="tl-feature-icon">🚀</div>
                Career Growth
            </div>
        </div>
    </section>
    """

    splash_placeholder = st.empty()
    with splash_placeholder:
        # st.html bypasses Markdown code-block parsing, so HTML is rendered as a page.
        st.html(splash_html)

    time.sleep(5)
    splash_placeholder.empty()
    st.session_state["talentlens_welcome_shown"] = True


# ==========================================
# PREMIUM DASHBOARD STYLING
# ==========================================
st.markdown(
    """
    <style>
        .stApp {
            background: #F8F9FC;
        }

        .hero {
            background: linear-gradient(135deg, #111827 0%, #4338CA 70%, #7C3AED 100%);
            padding: 34px 30px;
            border-radius: 18px;
            margin-bottom: 22px;
        }

        .hero h1 {
            color: #ffffff !important;
            font-size: 34px;
            line-height: 1.2;
            margin: 8px 0;
        }

        .hero p {
            color: #E0E7FF !important;
            font-size: 15px;
        }

        .hero span {
            color: #C7D2FE !important;
            font-size: 12px;
            font-weight: 700;
            letter-spacing: 2px;
        }

        .card {
            background: #ffffff;
            padding: 22px;
            border-radius: 16px;
            border: 1px solid #E5E7EB;
            margin-bottom: 16px;
            color: #111827;
        }

        .card h3 {
            margin-top: 0;
            font-size: 17px;
            color: #111827;
        }

        .tag {
            display: inline-block;
            background: #EEF2FF;
            color: #4338CA;
            padding: 6px 12px;
            border-radius: 20px;
            font-size: 13px;
            font-weight: 600;
            margin: 3px;
        }

        .tag-orange {
            background: #FEF3C7;
            color: #92400E;
        }

        div.stButton > button[kind="primary"] {
            background: #4F46E5 !important;
            color: #ffffff !important;
            min-height: 50px;
            border-radius: 12px !important;
            font-size: 16px !important;
            font-weight: 700 !important;
            border: none !important;
        }

        [data-testid="stFileUploader"] section {
            background: #ffffff;
        }
    </style>
    """,
    unsafe_allow_html=True,
)


# ==========================================
# CV TEXT EXTRACTION
# ==========================================
def extract_text(uploaded_file):
    """Extract text from PDF, DOCX, or TXT uploads."""
    filename = uploaded_file.name.lower()

    if filename.endswith(".pdf"):
        uploaded_file.seek(0)
        reader = PdfReader(uploaded_file)
        pages_text = [(page.extract_text() or "") for page in reader.pages]
        return "\n".join(pages_text)

    if filename.endswith(".docx"):
        uploaded_file.seek(0)
        document = docx.Document(uploaded_file)
        paragraphs = [paragraph.text for paragraph in document.paragraphs]
        return "\n".join(paragraphs)

    if filename.endswith(".txt"):
        uploaded_file.seek(0)
        return uploaded_file.read().decode("utf-8", errors="ignore")

    return ""


# ==========================================
# GROQ AI CV ANALYSIS
# ==========================================
def get_groq_api_key():
    """Read the API key from Streamlit Secrets or environment variables."""
    try:
        api_key = st.secrets.get("GROQ_API_KEY", "")
    except Exception:
        api_key = ""

    return api_key or os.getenv("GROQ_API_KEY", "")


def analyze_cv(cv_text, role, level, focus):
    api_key = get_groq_api_key()
    if not api_key:
        raise RuntimeError(
            "GROQ_API_KEY not found. Add it in Streamlit Cloud → App settings → Secrets."
        )

    client = Groq(api_key=api_key)

    prompt = f"""
You are an experienced career coach and ATS resume reviewer.
Analyze the CV for the target role: {role}.
Experience level: {level}.
Review focus: {focus}.

Use only evidence present in the CV. Do not invent qualifications, employment,
education, achievements, or skills. Be constructive and specific.

CV TEXT:
{cv_text[:7000]}

Return only a valid JSON object with exactly these fields:
{{
  "score": 0,
  "summary": "A concise 2-3 sentence summary",
  "skills": {{
    "technical": ["Skill 1"],
    "soft": ["Skill 1"]
  }},
  "missing_skills": ["Relevant skill not demonstrated in the CV"],
  "skills_to_learn": ["Practical learning recommendation"],
  "career_opportunities": ["Relevant job title"],
  "improvements": ["Specific CV improvement"],
  "ats_tips": ["Specific ATS recommendation"]
}}

The score must be an integer from 0 to 100.
Use empty arrays when there is no relevant item.
"""

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3,
        response_format={"type": "json_object"},
    )

    content = response.choices[0].message.content or "{}"
    result = json.loads(content)

    # Normalize expected fields so missing model fields do not break the UI.
    result.setdefault("score", 0)
    result.setdefault("summary", "No summary was returned.")
    result.setdefault("skills", {})
    result["skills"].setdefault("technical", [])
    result["skills"].setdefault("soft", [])

    for key in (
        "missing_skills",
        "skills_to_learn",
        "career_opportunities",
        "improvements",
        "ats_tips",
    ):
        result.setdefault(key, [])

    try:
        result["score"] = max(0, min(100, int(result["score"])))
    except (TypeError, ValueError):
        result["score"] = 0

    return result


# ==========================================
# TOP BAR
# ==========================================
top_left, top_right = st.columns([3, 1])

with top_left:
    st.markdown(
        "**✦ TalentLens** &nbsp; "
        "<span style='color:#6B7280'>— AI Career Intelligence</span>",
        unsafe_allow_html=True,
    )

with top_right:
    st.markdown(
        "<p style='text-align:right;color:#6B7280;font-size:13px;'>"
        "AI-powered CV insights</p>",
        unsafe_allow_html=True,
    )


# ==========================================
# HERO SECTION
# ==========================================
st.markdown(
    """
    <div class="hero">
        <span>CAREER INTELLIGENCE • AI POWERED</span>
        <h1>Turn your CV into a clear<br>career direction.</h1>
        <p>Upload your CV. Get your score, skills, gaps, and a roadmap to your next job.</p>
    </div>
    """,
    unsafe_allow_html=True,
)


# ==========================================
# DASHBOARD METRICS
# ==========================================
metric1, metric2, metric3, metric4 = st.columns(4)
metric1.metric("AI-Powered Analysis", "CV Review")
metric2.metric("Career Insights", "Personalized")
metric3.metric("File Formats", "PDF / DOCX / TXT")
metric4.metric("Analysis", "On Demand")


# ==========================================
# INPUT SECTION
# ==========================================
left_column, right_column = st.columns([1.25, 0.85], gap="large")

with left_column:
    st.markdown(
        """
        <div class="card">
            <h3>📄 Analyze Your CV</h3>
            <p style="color:#6B7280;font-size:14px;">
                Upload your resume and tell us your career goal.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    uploaded = st.file_uploader(
        "Upload CV (PDF, DOCX, TXT)",
        type=["pdf", "docx", "txt"],
        help="For scanned PDFs, use an OCR-readable or text-based PDF.",
    )

    role = st.text_input(
        "Target Job Title",
        placeholder="e.g. Python Developer, Data Analyst, Designer",
    )

    level_col, focus_col = st.columns(2)

    with level_col:
        level = st.selectbox(
            "Experience Level",
            [
                "Student / Fresh Graduate",
                "Entry Level",
                "Mid Level",
                "Senior Level",
            ],
        )

    with focus_col:
        focus = st.selectbox(
            "Focus",
            [
                "Full CV Review",
                "Technical Skills",
                "Career Opportunities",
                "CV Improvement",
            ],
        )

    run_analysis = st.button(
        "✦ Analyze My CV →",
        type="primary",
        use_container_width=True,
    )


with right_column:
    st.markdown(
        """
        <div class="card">
            <h3>What you will get</h3>
            <p>✅ <b>CV Score</b> — An overall CV review</p>
            <p>✅ <b>Skills Profile</b> — Technical and soft skills</p>
            <p>✅ <b>Missing Skills</b> — Areas to develop</p>
            <p>✅ <b>Career Opportunities</b> — Relevant role ideas</p>
            <p>✅ <b>Learning Roadmap</b> — Suggested next steps</p>
        </div>
        <div class="card" style="background:#EEF2FF;border-color:#C7D2FE;">
            <h3>⭐ Built for Career Growth</h3>
            <p style="color:#4338CA;">
                Get practical, AI-generated feedback to help you improve
                how your experience and skills are presented.
            </p>
            <p style="font-size:13px;color:#6B7280;">
                TalentLens provides guidance, not a hiring decision.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ==========================================
# ANALYSIS RESULTS
# ==========================================
if run_analysis:
    if uploaded is None:
        st.warning("Please upload your CV first.")
    elif not role.strip():
        st.warning("Please enter your target job title.")
    else:
        try:
            with st.spinner("TalentLens is reading your CV and preparing your analysis..."):
                cv_text = extract_text(uploaded)

                if len(cv_text.strip()) < 80:
                    st.error(
                        "We could not extract enough text from this file. "
                        "Try a text-based PDF, DOCX, or TXT file."
                    )
                    st.stop()

                analysis = analyze_cv(cv_text, role.strip(), level, focus)

            st.success("✅ Analysis complete!")
            st.divider()

            score = analysis.get("score", 0)
            skills = analysis.get("skills", {})
            technical_skills = skills.get("technical", []) or []
            soft_skills = skills.get("soft", []) or []
            missing_skills = analysis.get("missing_skills", []) or []

            score_col, technical_col, missing_col = st.columns(3)
            score_col.metric("CV Score", f"{score} / 100")
            technical_col.metric("Technical Skills", len(technical_skills))
            missing_col.metric("Missing Skills", len(missing_skills))

            st.progress(score / 100)

            st.markdown("### 📌 CV Summary")
            st.write(analysis.get("summary", ""))

            skills_col, gaps_col = st.columns(2)

            with skills_col:
                st.markdown("### 🛠 Technical Skills")
                if technical_skills:
                    st.markdown(
                        " ".join(
                            f'<span class="tag">{escape(str(skill))}</span>'
                            for skill in technical_skills
                        ),
                        unsafe_allow_html=True,
                    )
                else:
                    st.info("No technical skills were identified.")

                st.markdown("### 🤝 Soft Skills")
                if soft_skills:
                    st.write(", ".join(str(skill) for skill in soft_skills))
                else:
                    st.info("No soft skills were identified.")

                st.markdown("### 📚 Skills To Learn")
                learning_items = analysis.get("skills_to_learn", []) or []
                if learning_items:
                    for item in learning_items:
                        st.write(f"• {item}")
                else:
                    st.write("No specific learning recommendations returned.")

            with gaps_col:
                st.markdown("### ⚠️ Missing Skills")
                if missing_skills:
                    st.markdown(
                        " ".join(
                            f'<span class="tag tag-orange">{escape(str(skill))}</span>'
                            for skill in missing_skills
                        ),
                        unsafe_allow_html=True,
                    )
                else:
                    st.success("No major missing skills were identified for this review.")

                st.markdown("### 🚀 Career Opportunities")
                opportunities = analysis.get("career_opportunities", []) or []
                if opportunities:
                    for item in opportunities:
                        st.write(f"• {item}")
                else:
                    st.write("No career opportunities were returned.")

            st.markdown("### ✨ Improvement Plan")
            improvements = analysis.get("improvements", []) or []
            ats_tips = analysis.get("ats_tips", []) or []

            if improvements or ats_tips:
                for item in improvements:
                    st.write(f"• {item}")
                for item in ats_tips:
                    st.write(f"• ATS tip: {item}")
            else:
                st.info("No improvement tips were returned.")

            st.caption(
                "Made with ❤️ by TalentLens — AI suggestions are guidance, "
                "not a hiring decision. Review recommendations before using them."
            )

        except json.JSONDecodeError:
            st.error("The AI returned an unexpected response format. Please try again.")
        except Exception as error:
            st.error(f"Analysis failed: {error}")

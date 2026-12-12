import streamlit as st
import os, json, re, time
from pypdf import PdfReader
import docx
from groq import Groq
st.set_page_config(page_title="TalentLens | AI CV Analyzer", page_icon="✦", layout="wide")

# ==========================================
# TALENTLENS 2026 - 5 SECOND WELCOME SCREEN
# ==========================================

if "talentlens_welcome_shown" not in st.session_state:

    splash = st.empty()

    with splash.container():
        st.markdown("""
        <style>
        .splash {
            height: 90vh;
            min-height: 560px;
            background:
                radial-gradient(circle at 80% 20%, #25218a 0%, transparent 35%),
                radial-gradient(circle at 10% 90%, #32116c 0%, transparent 35%),
                linear-gradient(135deg, #030817, #071b45, #100b36);
            border: 1px solid #343b80;
            border-radius: 24px;
            padding: 35px;
            color: white;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
            overflow: hidden;
            animation: appear 0.8s ease;
        }

        @keyframes appear {
            from {opacity: 0; transform: scale(.97);}
            to {opacity: 1; transform: scale(1);}
        }

        .brand {
            font-size: 25px;
            font-weight: 800;
            color: white;
        }

        .brand span {
            color: #8b83ff;
        }

        .main-content {
            text-align: center;
            padding: 35px 5px;
        }

        .welcome-label {
            display: inline-block;
            background: #202653;
            border: 1px solid #5553a8;
            border-radius: 30px;
            padding: 10px 22px;
            color: #c7c9ff;
            animation: float 2s infinite ease-in-out;
        }

        .main-content h1 {
            font-size: clamp(42px, 7vw, 76px);
            font-weight: 900;
            margin: 20px 0 5px;
            background: linear-gradient(90deg, #fff, #9b8cff, #20caff);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }

        .subtitle {
            font-size: 23px;
            color: #d5ddff;
        }

        .tagline {
            color: #9c9bff;
            font-size: 18px;
            margin-top: 15px;
            letter-spacing: 3px;
        }

        .loading-box {
            max-width: 550px;
            margin: 35px auto;
            padding: 22px;
            background: rgba(255,255,255,.07);
            border: 1px solid #393d80;
            border-radius: 20px;
        }

        .loading-text {
            font-size: 19px;
            color: white;
            text-align: center;
        }

        .loading-track {
            height: 9px;
            background: #252653;
            border-radius: 20px;
            margin-top: 18px;
            overflow: hidden;
        }

        .loading-fill {
            height: 100%;
            width: 0%;
            background: linear-gradient(90deg,#20caff,#8b5cf6);
            border-radius: 20px;
            animation: loading 5s linear forwards;
        }

        @keyframes loading {
            to {width: 100%;}
        }

        @keyframes float {
            0%,100% {transform: translateY(0);}
            50% {transform: translateY(-8px);}
        }

        .features {
            display: grid;
            grid-template-columns: repeat(4,1fr);
            gap: 12px;
            text-align: center;
            color: #d7d9ff;
            font-size: 14px;
        }

        .feature-icon {
            font-size: 30px;
            margin-bottom: 8px;
        }

        @media(max-width:600px) {
            .splash {padding: 20px; height: 85vh;}
            .features {grid-template-columns: repeat(2,1fr);}
            .subtitle {font-size: 17px;}
        }
        </style>

        <div class="splash">

            <div class="brand">
                ✦ Talent<span>Lens</span>
                <div style="font-size:12px;color:#a5b4fc;font-weight:400;">
                    AI Career Intelligence
                </div>
            </div>

            <div class="main-content">
                <div class="welcome-label">
                    ✨ Welcome to TalentLens
                </div>

                <h1>TalentLens</h1>

                <div class="subtitle">
                    Your AI-Powered CV Analyzer
                </div>

                <div class="tagline">
                    ANALYZE • IMPROVE • GROW
                </div>

                <div class="loading-box">
                    <div class="loading-text">
                        ✨ Welcome! Let's analyze your CV...
                    </div>
                    <div class="loading-track">
                        <div class="loading-fill"></div>
                    </div>
                </div>
            </div>

            <div class="features">
                <div>
                    <div class="feature-icon">🎯</div>
                    Get Your CV Score
                </div>
                <div>
                    <div class="feature-icon">📊</div>
                    Discover Skill Gaps
                </div>
                <div>
                    <div class="feature-icon">💡</div>
                    Personalized Suggestions
                </div>
                <div>
                    <div class="feature-icon">🚀</div>
                    Career Growth
                </div>
            </div>

        </div>
        """, unsafe_allow_html=True)

    time.sleep(5)
    splash.empty()

    st.session_state.talentlens_welcome_shown = True

# ==========================================
# YOUR EXISTING CSS AND APP CONTINUE BELOW
# ==========================================

# --- PREMIUM BUT SAFE CSS ---
st.markdown("""
<style>
.stApp { background-color: #F8F9FC; }
.hero {
  background: linear-gradient(135deg, #111827 0%, #4338CA 70%, #7C3AED 100%);
  padding: 34px 30px; border-radius: 18px; margin-bottom: 22px;
}
.hero h1 { color: white !important; font-size: 34px; line-height: 1.2; margin: 8px 0; }
.hero p { color: #E0E7FF !important; font-size: 15px; }
.hero span { color: #A5B4FC !important; font-size: 12px; font-weight: 700; letter-spacing: 2px; }
.card { background: white; padding: 22px; border-radius: 16px; border: 1px solid #E5E7EB; margin-bottom: 16px; }
.card h3 { margin-top: 0; font-size: 17px; }
.tag { display: inline-block; background: #EEF2FF; color: #4338CA; padding: 6px 12px; border-radius: 20px; font-size: 13px; font-weight: 600; margin: 3px; }
.tag-orange { background: #FEF3C7; color: #92400E; }
.tag-green { background: #D1FAE5; color: #065F46; }
div.stButton > button[kind="primary"] {
  background: #4F46E5 !important; color: white !important; height: 50px !important;
  border-radius: 12px !important; font-size: 16px !important; font-weight: 700 !important; border: none !important;
}
</style>
""", unsafe_allow_html=True)

def extract_text(file):
    name = file.name.lower()
    if name.endswith(".pdf"):
        reader = PdfReader(file)
        return "\n".join([(p.extract_text() or "") for p in reader.pages])
    elif name.endswith(".docx"):
        doc = docx.Document(file)
        return "\n".join([p.text for p in doc.paragraphs])
    elif name.endswith(".txt"):
        return file.read().decode("utf-8", errors="ignore")
    return ""

def analyze_cv(cv_text, role, level, focus):
    try:
        api_key = st.secrets["GROQ_API_KEY"]
    except Exception:
        api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise Exception("GROQ_API_KEY not found in Secrets")
    client = Groq(api_key=api_key)
    prompt = f"""
    You are a Senior Career Coach & ATS Expert. Analyze CV for Role: {role}, Level: {level}, Focus: {focus}.
    CV: {cv_text[:7000]}
    Return ONLY valid JSON:
    {{
        "score": 78,
        "summary": "2-3 lines summary",
        "skills": {{"technical": ["Python"], "soft": ["Communication"]}},
        "missing_skills": ["Docker"],
        "skills_to_learn": ["Learn Docker in 2 weeks"],
        "career_opportunities": ["Backend Developer"],
        "improvements": ["Add numbers to achievements"],
        "ats_tips": ["Add keywords"]
    }}
    """
    res = client.chat.completions.create(model="openai/gpt-oss-120b", messages=[{"role":"user","content":prompt}], temperature=0.3, response_format={"type":"json_object"})
    txt = re.sub(r"```json|```","",res.choices[0].message.content).strip()
    return json.loads(txt)
# --- TOP BAR ---
c_top1, c_top2 = st.columns([3,1])
with c_top1:
    st.markdown("**✦ TalentLens** &nbsp; <span style='color:#6B7280'>— AI Career Intelligence</span>", unsafe_allow_html=True)
with c_top2:
    st.markdown("<p style='text-align:right; color:#6B7280; font-size:13px;'>Trusted by Job Seekers</p>", unsafe_allow_html=True)

# --- HERO ---
st.markdown("""
<div class="hero">
<span>CAREER INTELLIGENCE • AI POWERED</span>
<h1>Turn your CV into a clear<br>career direction.</h1>
<p>Upload your CV. Get your score, skills, gaps, and a roadmap to your next job — in seconds.</p>
</div>
""", unsafe_allow_html=True)

# --- TRUST BADGES ---
b1, b2, b3, b4 = st.columns(4)
b1.metric("CVs Analyzed", "2,500+")
b2.metric("Avg. Score Boost", "+32%")
b3.metric("Career Paths", "50+")
b4.metric("Analysis Time", "10 sec")

left, right = st.columns([1.25, 0.85], gap="large")

with left:
    st.markdown('<div class="card"><h3>📄 Analyze Your CV</h3><p style="color:#6B7280; font-size:14px;">Upload your resume and tell us your goal.</p></div>', unsafe_allow_html=True)
    uploaded = st.file_uploader("Upload CV (PDF, DOCX, TXT)", type=["pdf","docx","txt"])
    role = st.text_input("Target Job Title", placeholder="e.g. Python Developer, Data Analyst, Designer")
    cc1, cc2 = st.columns(2)
    with cc1:
        level = st.selectbox("Experience Level", ["Student / Fresh Graduate", "Entry Level", "Mid Level", "Senior Level"])
    with cc2:
        focus = st.selectbox("Focus", ["Full CV Review", "Technical Skills", "Career Opportunities", "CV Improvement"])
    run = st.button("✦ Analyze My CV →", type="primary", use_container_width=True)

with right:
    st.markdown("""
    <div class="card">
    <h3>What you will get</h3>
    <p>✅ <b>CV Score</b> <span style="color:#6B7280">— How strong is your CV?</span></p>
    <p>✅ <b>Skills Profile</b> <span style="color:#6B7280">— Technical + Soft Skills</span></p>
    <p>✅ <b>Missing Skills</b> <span style="color:#6B7280">— What recruiters want</span></p>
    <p>✅ <b>Career Opportunities</b> <span style="color:#6B7280">— Roles that fit you</span></p>
    <p>✅ <b>Learning Roadmap</b> <span style="color:#6B7280">— What to learn next</span></p>
    </div>
    <div class="card" style="background:#EEF2FF; border-color:#C7D2FE;">
    <h3>⭐ Client Review</h3>
    <p style="color:#4338CA; font-style:italic;">"This tool showed me exactly what was missing in my CV. I fixed it and got 3 interview calls in one week!"</p>
    <p style="font-size:13px; color:#6B7280;">— Ayesha K., Python Developer</p>
    </div>
    """, unsafe_allow_html=True)

# --- RESULT ---
if run:
    if not uploaded:
        st.warning("Please upload your CV first.")
    elif not role:
        st.warning("Please enter your target job title.")
    else:
        try:
            with st.spinner("AI is reading your CV..."):
                text = extract_text(uploaded)
                if len(text.strip()) < 80:
                    st.error("Could not read CV. Try a text-based file.")
                    st.stop()
                r = analyze_cv(text, role, level, focus)
            st.success("✅ Analysis Complete!")
            st.divider()
            m1, m2, m3 = st.columns(3)
            m1.metric("CV Score", f"{r.get('score',0)} / 100")
            m2.metric("Technical Skills", len(r.get('skills',{}).get('technical',[])))
            m3.metric("Missing Skills", len(r.get('missing_skills',[])))
            st.progress(r.get('score',0)/100)
            st.markdown(f'<div class="card"><h3>📌 Summary</h3><p>{r.get("summary","")}</p></div>', unsafe_allow_html=True)
            a, b = st.columns(2)
            with a:
                st.markdown('<div class="card"><h3>🛠 Technical Skills</h3>', unsafe_allow_html=True)
                for s in r.get('skills',{}).get('technical',[]): st.markdown(f'<span class="tag">{s}</span>', unsafe_allow_html=True)
                st.markdown('</div>', unsafe_allow_html=True)
                st.markdown('<div class="card"><h3>📚 Skills To Learn</h3>', unsafe_allow_html=True)
                for s in r.get('skills_to_learn',[]): st.write(f"• {s}")
                st.markdown('</div>', unsafe_allow_html=True)
            with b:
                st.markdown('<div class="card"><h3>⚠️ Missing Skills</h3>', unsafe_allow_html=True)
                for s in r.get('missing_skills',[]): st.markdown(f'<span class="tag tag-orange">{s}</span>', unsafe_allow_html=True)
                st.markdown('</div>', unsafe_allow_html=True)
                st.markdown('<div class="card"><h3>🚀 Career Opportunities</h3>', unsafe_allow_html=True)
                for s in r.get('career_opportunities',[]): st.write(f"• {s}")
                st.markdown('</div>', unsafe_allow_html=True)
            st.markdown('<div class="card"><h3>✨ Improvement Plan</h3>', unsafe_allow_html=True)
            for s in r.get('improvements',[])+r.get('ats_tips',[]): st.write(f"• {s}")
            st.markdown('</div>', unsafe_allow_html=True)
            st.caption("Made with ❤️ by TalentLens — AI suggestions are guidance, not a hiring decision.")
        except Exception as e:
            st.error(f"Error: {e}")

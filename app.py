# app.py

import streamlit as st
from login import show_login_page
from dataset_processor import get_dynamic_career_skills

@st.cache_data
def load_career_skills():
    return get_dynamic_career_skills("job_title_des.csv")

CAREER_SKILLS = load_career_skills()
from skill_extractor import extract_skills_from_text, calculate_match_score, get_skill_gap
from roadmap import generate_roadmap
from database import auto_login
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import fitz

# ── Page Config ──────────────────────────────────────────────
st.set_page_config(
    page_title="Nextoria AI",
    page_icon="🧠",
    layout="wide"
)

# ── Auto Login ───────────────────────────────────────────────
auto_login()

# ── Show Login if Not Logged In ──────────────────────────────
if not st.session_state.logged_in:
    show_login_page()
    st.stop()

# ── Dark Theme CSS ────────────────────────────────────────────
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    * { font-family: 'Inter', sans-serif; }

    .stApp { background-color: #0a0a0a; }

    section[data-testid="stSidebar"] {
        background-color: #111111 !important;
        border-right: 1px solid #1a1a1a !important;
    }

    .main-title {
        font-size: 2.5rem;
        font-weight: 700;
        background: linear-gradient(90deg, #00ff88, #00cc66);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
    }

    .sub-title {
        font-size: 1rem;
        color: #aaaaaa;
        text-align: center;
        margin-bottom: 1rem;
    }

    .score-box {
        background: linear-gradient(135deg, #00ff88, #00cc66);
        border-radius: 15px;
        padding: 20px;
        text-align: center;
        color: #000000;
    }

    .skill-tag {
        background-color: rgba(0, 255, 136, 0.15);
        color: #00ff88;
        padding: 5px 12px;
        border-radius: 20px;
        display: inline-block;
        margin: 4px;
        font-size: 0.85rem;
        border: 1px solid #00ff88;
    }

    .missing-tag {
        background-color: rgba(255, 50, 50, 0.15);
        color: #ff5555;
        padding: 5px 12px;
        border-radius: 20px;
        display: inline-block;
        margin: 4px;
        font-size: 0.85rem;
        border: 1px solid #ff5555;
    }

    .step-box {
        background-color: #111111;
        border-left: 4px solid #00ff88;
        padding: 12px;
        margin: 8px 0;
        border-radius: 5px;
        color: #ffffff;
    }

    .welcome-box {
        background: #111111;
        border: 1px solid #1a1a1a;
        border-radius: 16px;
        padding: 1.5rem;
        border-left: 4px solid #00ff88;
        margin-bottom: 1rem;
    }

    .stat-box {
        background: #111111;
        border: 1px solid #1a1a1a;
        border-radius: 12px;
        padding: 1.2rem;
        text-align: center;
    }

    .stat-number {
        font-size: 2rem;
        font-weight: 700;
        color: #00ff88;
    }

    .stat-label {
        color: #aaaaaa;
        font-size: 0.85rem;
    }

    .how-box {
        background: #111111;
        border: 1px solid #1a1a1a;
        border-radius: 12px;
        padding: 1.2rem;
        text-align: center;
        min-height: 120px;
    }

    div[data-testid="stTextInput"] input {
        background-color: #1a1a1a !important;
        color: #ffffff !important;
        border: 1px solid #2a2a2a !important;
        border-radius: 8px !important;
    }

    div[data-testid="stTextInput"] label { color: #aaaaaa !important; }

    .stButton > button {
        background: linear-gradient(90deg, #00ff88, #00cc66) !important;
        color: #000000 !important;
        font-weight: 700 !important;
        border: none !important;
        border-radius: 8px !important;
    }

    .stSelectbox label { color: #aaaaaa !important; }

    div[data-testid="stSelectbox"] > div {
        background-color: #1a1a1a !important;
        color: #ffffff !important;
        border: 1px solid #2a2a2a !important;
        border-radius: 8px !important;
        cursor: pointer !important;
    }

div[data-testid="stSelectbox"] span {
        color: #ffffff !important;
    }

    div[data-testid="stSelectbox"] > div > div {
        color: #ffffff !important;
        cursor: pointer !important;
    }

    div[data-testid="stSelectbox"] svg {
        fill: #00ff88 !important;
        cursor: pointer !important;
    }

    .stTextArea textarea {
        background-color: #1a1a1a !important;
        color: #ffffff !important;
        border: 1px solid #2a2a2a !important;
        border-radius: 8px !important;
    }

    .stTextArea label { color: #aaaaaa !important; }

    p, h1, h2, h3, h4, h5 { color: #ffffff !important; }

    .stMetric {
        background: #111111 !important;
        border: 1px solid #1a1a1a !important;
        border-radius: 12px !important;
        padding: 1rem !important;
    }

    [data-testid="stMetricValue"] { color: #00ff88 !important; }
    [data-testid="stMetricLabel"] { color: #aaaaaa !important; }

    hr { border-color: #1a1a1a !important; }

    .stExpander {
        background-color: #111111 !important;
        border: 1px solid #1a1a1a !important;
        border-radius: 8px !important;
    }

    [data-testid="stFileUploader"] {
        background-color: #1a1a1a !important;
        border: 2px dashed #00ff88 !important;
        border-radius: 12px !important;
        padding: 1rem !important;
    }

    [data-testid="stFileUploader"] label { color: #aaaaaa !important; }
</style>
""", unsafe_allow_html=True)

# ── PDF Text Extractor ────────────────────────────────────────
def extract_text_from_pdf(pdf_file):
    text = ""
    pdf_bytes = pdf_file.read()
    doc = fitz.open(stream=pdf_bytes, filetype="pdf")
    for page in doc:
        text += page.get_text()
    return text

# ── Sidebar ───────────────────────────────────────────────────
with st.sidebar:
    st.markdown(f"""
    <div style="text-align:center; padding: 1rem 0;">
        <div style="font-size:3rem;">🧠</div>
        <div style="color:#00ff88; font-size:1.3rem; font-weight:700;">Nextoria AI</div>
        <div style="color:#aaaaaa; font-size:0.8rem;">Welcome, {st.session_state.user_name}</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    page = st.selectbox("Navigate", [
        "Dashboard",
        "Analyze Resume",
        "My Results",
        "My Profile"
    ])

    st.markdown("---")

    if st.button("Logout"):
        st.session_state.logged_in  = False
        st.session_state.user       = None
        st.session_state.user_name  = ""
        st.session_state.user_email = ""
        st.query_params.clear()
        st.rerun()

# ── Dashboard Page ────────────────────────────────────────────
if page == "Dashboard":
    st.markdown('<div class="main-title">Nextoria AI</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-title">AI-Powered Skill Gap Detection & Career Roadmap</div>', unsafe_allow_html=True)
    st.markdown("---")

    st.markdown(f"""
    <div class="welcome-box">
        <h3 style="color:#00ff88;">Welcome back, {st.session_state.user_name}!</h3>
        <p style="color:#aaaaaa;">Ready to analyze your skills and boost your career? Let's get started!</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)
    stats = [(str(len(CAREER_SKILLS)), "Career Roles"), ("100+", "Skills Tracked"), ("NLP", "AI Powered"), ("Free", "Always Free")]
    for col, (num, label) in zip([c1, c2, c3, c4], stats):
        with col:
            st.markdown(f"""
            <div class="stat-box">
                <div class="stat-number">{num}</div>
                <div class="stat-label">{label}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("### How It Works")

    s1, s2, s3, s4 = st.columns(4)
    steps = [
        ("Step 1", "Upload Resume",   "Upload PDF or paste text"),
        ("Step 2", "Select Role",     "Choose your dream career"),
        ("Step 3", "Get Analysis",    "AI detects skill gaps"),
        ("Step 4", "Follow Roadmap",  "Learn missing skills"),
    ]
    for col, (step, title, desc) in zip([s1, s2, s3, s4], steps):
        with col:
            st.markdown(f"""
            <div class="how-box">
                <div style="color:#00ff88; font-weight:700; font-size:0.85rem;">{step}</div>
                <div style="color:#ffffff; font-weight:600; margin-top:8px; font-size:1rem;">{title}</div>
                <div class="stat-label" style="margin-top:5px;">{desc}</div>
            </div>
            """, unsafe_allow_html=True)

# ── Analyze Resume Page ───────────────────────────────────────
elif page == "Analyze Resume":
    st.markdown('<div class="main-title">Resume Analyzer</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-title">Upload your PDF resume or paste text manually</div>', unsafe_allow_html=True)
    st.markdown("---")

    col1, col2 = st.columns([3, 2])

    with col1:
        st.subheader("Your Resume")
        input_method = st.radio("Choose input method:", ["Upload PDF", "Paste Text"], horizontal=True)
        resume_text = ""

        if input_method == "Upload PDF":
            uploaded_file = st.file_uploader("Upload your resume (PDF only)", type=["pdf"])
            if uploaded_file is not None:
                with st.spinner("Extracting text from PDF..."):
                    resume_text = extract_text_from_pdf(uploaded_file)
                if resume_text.strip():
                    st.success("PDF extracted successfully!")
                    with st.expander("Preview extracted text"):
                        st.text(resume_text[:1000] + "..." if len(resume_text) > 1000 else resume_text)
                else:
                    st.error("Could not extract text. Try pasting manually.")
        else:
            resume_text = st.text_area("Paste your resume text here:", height=300,
                placeholder="Paste your resume content here...")

    with col2:
        st.subheader("Select Career Role")
        career_role = st.selectbox("Choose your target role:", list(CAREER_SKILLS.keys()))
        st.markdown("<br>", unsafe_allow_html=True)
        required = CAREER_SKILLS[career_role]
        st.markdown("**Required Skills:**")
        tags = " ".join([f'<span class="skill-tag">{s}</span>' for s in required])
        st.markdown(tags, unsafe_allow_html=True)

    st.markdown("---")

    if st.button("Analyze My Resume", type="primary", use_container_width=True):
        if not resume_text.strip():
            st.error("Please upload a PDF or paste your resume text first!")
        else:
            with st.spinner("Analyzing your resume with AI..."):
                required_skills   = CAREER_SKILLS[career_role]
                matched_skills    = extract_skills_from_text(resume_text, required_skills)
                missing_skills    = get_skill_gap(matched_skills, required_skills)
                match_score       = calculate_match_score(resume_text, required_skills)
                skill_based_score = (len(matched_skills) / len(required_skills)) * 100
                final_score       = round((match_score * 0.4 + skill_based_score * 0.6), 1)

                st.session_state.results = {
                    "career_role"    : career_role,
                    "matched_skills" : matched_skills,
                    "missing_skills" : missing_skills,
                    "final_score"    : final_score,
                    "required_skills": required_skills,
                }
            st.success("Analysis Complete! Go to My Results to see details.")

# ── Results Page ──────────────────────────────────────────────
elif page == "My Results":
    st.markdown('<div class="main-title">My Results</div>', unsafe_allow_html=True)
    st.markdown("---")

    if "results" not in st.session_state:
        st.warning("No analysis found. Please go to Analyze Resume first!")
    else:
        r = st.session_state.results

        s1, s2, s3 = st.columns(3)
        with s1:
            st.markdown(f"""
            <div class="score-box">
                <h2>{r['final_score']}%</h2>
                <p style="color:#000;">Job Readiness Score</p>
            </div>""", unsafe_allow_html=True)
        with s2:
            st.metric("Skills Matched", f"{len(r['matched_skills'])} / {len(r['required_skills'])}")
        with s3:
            st.metric("Skills Missing", len(r['missing_skills']))

        st.markdown("---")

        c1, c2 = st.columns(2)
        with c1:
            st.subheader("Skills You Have")
            if r['matched_skills']:
                tags = " ".join([f'<span class="skill-tag">{s}</span>' for s in r['matched_skills']])
                st.markdown(tags, unsafe_allow_html=True)
            else:
                st.warning("No matching skills found.")

        with c2:
            st.subheader("Missing Skills")
            if r['missing_skills']:
                tags = " ".join([f'<span class="missing-tag">{s}</span>' for s in r['missing_skills']])
                st.markdown(tags, unsafe_allow_html=True)
            else:
                st.success("You have all required skills!")

        st.markdown("---")
        st.subheader("Visual Analysis")

        ch1, ch2 = st.columns(2)
        with ch1:
            fig_gauge = go.Figure(go.Indicator(
                mode="gauge+number",
                value=r['final_score'],
                title={'text': "Job Readiness Score", 'font': {'color': '#ffffff'}},
                gauge={
                    'axis'     : {'range': [0, 100], 'tickcolor': '#ffffff'},
                    'bar'      : {'color': "#00ff88"},
                    'bgcolor'  : "#111111",
                    'steps'    : [
                        {'range': [0,  40], 'color': "#2a0000"},
                        {'range': [40, 70], 'color': "#2a2000"},
                        {'range': [70,100], 'color': "#002a00"},
                    ],
                    'threshold': {'line': {'color': "#00ff88", 'width': 4}, 'value': 70}
                }
            ))
            fig_gauge.update_layout(height=300, paper_bgcolor="#111111", font_color="#ffffff")
            st.plotly_chart(fig_gauge, use_container_width=True)

        with ch2:
            fig_pie = px.pie(
                values=[len(r['matched_skills']), len(r['missing_skills'])],
                names=["Skills Matched", "Skills Missing"],
                color_discrete_sequence=["#00ff88", "#ff5555"],
                title="Skill Coverage"
            )
            fig_pie.update_layout(height=300, paper_bgcolor="#111111",
                                  font_color="#ffffff", title_font_color="#ffffff")
            st.plotly_chart(fig_pie, use_container_width=True)

        if r['matched_skills'] or r['missing_skills']:
            all_skills = r['matched_skills'] + r['missing_skills']
            status     = ["Have"] * len(r['matched_skills']) + ["Missing"] * len(r['missing_skills'])
            df_skills  = pd.DataFrame({"Skill": all_skills, "Status": status})
            fig_bar = px.bar(
                df_skills, x="Skill", color="Status",
                color_discrete_map={"Have": "#00ff88", "Missing": "#ff5555"},
                title="Skills Overview"
            )
            fig_bar.update_layout(height=350, paper_bgcolor="#111111",
                                  plot_bgcolor="#111111", font_color="#ffffff",
                                  xaxis_tickangle=-35)
            st.plotly_chart(fig_bar, use_container_width=True)

        st.markdown("---")
        st.subheader("Your Learning Roadmap")
        if r['missing_skills']:
            roadmap = generate_roadmap(r['missing_skills'])
            for i, (skill, steps) in enumerate(roadmap.items(), 1):
                with st.expander(f"Skill {i}: {skill.title()}", expanded=(i <= 3)):
                    for j, step in enumerate(steps, 1):
                        st.markdown(f'<div class="step-box">Step {j}: {step}</div>',
                                    unsafe_allow_html=True)
        else:
            st.balloons()
            st.success("Congratulations! You have all required skills!")

        st.markdown("---")
        st.subheader("Summary Table")
        summary_data = {
            "Category": ["Career Role", "Total Required", "Skills Matched",
                         "Skills Missing", "Readiness Score"],
            "Details"  : [r['career_role'], len(r['required_skills']),
                          len(r['matched_skills']), len(r['missing_skills']),
                          f"{r['final_score']}%"]
        }
        st.dataframe(pd.DataFrame(summary_data), use_container_width=True)

# ── Profile Page ──────────────────────────────────────────────
elif page == "My Profile":
    st.markdown('<div class="main-title">My Profile</div>', unsafe_allow_html=True)
    st.markdown("---")

    c1, c2 = st.columns(2)
    with c1:
        st.markdown(f"""
        <div class="welcome-box">
            <h3 style="color:#00ff88;">Student Information</h3>
            <p style="color:#aaaaaa;">Full Name &nbsp;&nbsp;: <span style="color:#ffffff;">{st.session_state.user_name}</span></p>
            <p style="color:#aaaaaa;">Email &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;: <span style="color:#ffffff;">{st.session_state.user_email}</span></p>
            <p style="color:#aaaaaa;">College &nbsp;&nbsp;&nbsp;&nbsp;: <span style="color:#ffffff;">{st.session_state.college}</span></p>
            <p style="color:#aaaaaa;">Department : <span style="color:#ffffff;">{st.session_state.department}</span></p>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown(f"""
        <div class="welcome-box">
            <h3 style="color:#00ff88;">Activity Summary</h3>
            <p style="color:#aaaaaa;">Last Analysis : <span style="color:#ffffff;">
                {st.session_state.results['career_role'] if 'results' in st.session_state else 'No analysis yet'}
            </span></p>
            <p style="color:#aaaaaa;">Readiness Score : <span style="color:#00ff88; font-weight:700;">
                {str(st.session_state.results['final_score']) + '%' if 'results' in st.session_state else 'N/A'}
            </span></p>
        </div>
        """, unsafe_allow_html=True)
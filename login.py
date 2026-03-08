
import streamlit as st
from database import login_user, register_user

def show_login_page():
    """Display login and register page."""

    # ── Dark Theme CSS ─────────────────────────────────────
    st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

        * { font-family: 'Inter', sans-serif; }

        .stApp {
            background-color: #0a0a0a;
        }

        .main-container {
            background: linear-gradient(135deg, #0a0a0a 0%, #0d1a0d 100%);
            min-height: 100vh;
        }

        .login-title {
            font-size: 3rem;
            font-weight: 700;
            text-align: center;
            background: linear-gradient(90deg, #00ff88, #00cc66);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 0.5rem;
        }

        .login-subtitle {
            font-size: 1rem;
            color: #aaaaaa;
            text-align: center;
            margin-bottom: 2rem;
        }

        .card {
            background: #111111;
            border: 1px solid #1a1a1a;
            border-radius: 16px;
            padding: 2rem;
            box-shadow: 0 0 30px rgba(0, 255, 136, 0.05);
        }

        .tab-header {
            font-size: 1.3rem;
            font-weight: 600;
            color: #00ff88;
            text-align: center;
            margin-bottom: 1.5rem;
        }

        div[data-testid="stTextInput"] input {
            background-color: #1a1a1a !important;
            color: #ffffff !important;
            border: 1px solid #2a2a2a !important;
            border-radius: 8px !important;
            padding: 10px !important;
        }

        div[data-testid="stTextInput"] input:focus {
            border-color: #00ff88 !important;
            box-shadow: 0 0 10px rgba(0, 255, 136, 0.2) !important;
        }

        div[data-testid="stTextInput"] label {
            color: #aaaaaa !important;
        }

        .stButton > button {
            background: linear-gradient(90deg, #00ff88, #00cc66) !important;
            color: #000000 !important;
            font-weight: 700 !important;
            border: none !important;
            border-radius: 8px !important;
            padding: 0.6rem 2rem !important;
            width: 100% !important;
            font-size: 1rem !important;
            transition: all 0.3s ease !important;
        }

        .stButton > button:hover {
            transform: translateY(-2px) !important;
            box-shadow: 0 5px 20px rgba(0, 255, 136, 0.4) !important;
        }

        .stTabs [data-baseweb="tab"] {
            background-color: #111111 !important;
            color: #aaaaaa !important;
            border-radius: 8px 8px 0 0 !important;
        }

        .stTabs [aria-selected="true"] {
            background-color: #00ff88 !important;
            color: #000000 !important;
            font-weight: 700 !important;
        }

        .success-msg {
            background: rgba(0, 255, 136, 0.1);
            border: 1px solid #00ff88;
            border-radius: 8px;
            padding: 10px;
            color: #00ff88;
            text-align: center;
        }

        .error-msg {
            background: rgba(255, 50, 50, 0.1);
            border: 1px solid #ff3232;
            border-radius: 8px;
            padding: 10px;
            color: #ff3232;
            text-align: center;
        }

        .feature-box {
            background: #111111;
            border: 1px solid #1a1a1a;
            border-radius: 12px;
            padding: 1.2rem;
            margin: 0.5rem 0;
            border-left: 3px solid #00ff88;
        }

        .feature-text {
            color: #aaaaaa;
            font-size: 0.9rem;
        }
    </style>
    """, unsafe_allow_html=True)

    # ── Header ─────────────────────────────────────────────
    st.markdown('<div class="login-title">🤖 Nextoria AI</div>', unsafe_allow_html=True)
    st.markdown('<div class="login-subtitle">AI-Powered Skill Gap Detection & Career Roadmap System</div>', unsafe_allow_html=True)
    st.markdown("---")

    # ── Two Column Layout ──────────────────────────────────
    left, right = st.columns([1.2, 1])

    with left:
        st.markdown("""
        <div style="padding: 1rem;">
            <h3 style="color: #00ff88; margin-bottom: 1rem;">🚀 Why Nextoria AI?</h3>
        </div>
        """, unsafe_allow_html=True)

        features = [
            ("🎯", "Smart Skill Detection", "Analyzes your resume using advanced NLP"),
            ("📊", "Job Readiness Score", "Know exactly how ready you are for your dream job"),
            ("🗺️", "Career Roadmap", "Get a personalized step-by-step learning plan"),
            ("📈", "Visual Analytics", "Beautiful charts to track your progress"),
            ("💼", "5 Career Roles", "Data Scientist, AI Engineer, Web Dev & more"),
        ]

        for icon, title, desc in features:
            st.markdown(f"""
            <div class="feature-box">
                <span style="font-size: 1.5rem;">{icon}</span>
                <span style="color: #ffffff; font-weight: 600; margin-left: 10px;">{title}</span>
                <p class="feature-text" style="margin: 5px 0 0 35px;">{desc}</p>
            </div>
            """, unsafe_allow_html=True)

    with right:
        # ── Login / Register Tabs ──────────────────────────
        tab1, tab2 = st.tabs(["🔐  Login", "📝  Register"])

        with tab1:
            st.markdown('<div class="tab-header">Welcome Back!</div>', unsafe_allow_html=True)

            email    = st.text_input("📧 Email Address", key="login_email", placeholder="Enter your email")
            password = st.text_input("🔒 Password", type="password", key="login_password", placeholder="Enter your password")

            st.markdown("<br>", unsafe_allow_html=True)

            if st.button("🚀 Login", key="login_btn"):
                if not email or not password:
                    st.markdown('<div class="error-msg">⚠️ Please fill all fields!</div>', unsafe_allow_html=True)
                else:
                    success, user = login_user(email, password)
                    if success:
                        st.session_state.logged_in   = True
                        st.session_state.user        = user
                        st.session_state.user_name   = user[1]
                        st.session_state.user_email  = user[2]
                        st.session_state.college     = user[4]
                        st.session_state.department  = user[5]
                        st.markdown('<div class="success-msg">✅ Login Successful! Redirecting...</div>', unsafe_allow_html=True)
                        st.rerun()
                    else:
                        st.markdown('<div class="error-msg">❌ Invalid email or password!</div>', unsafe_allow_html=True)

        with tab2:
            st.markdown('<div class="tab-header">Create Account</div>', unsafe_allow_html=True)

            full_name  = st.text_input("👤 Full Name",    key="reg_name",  placeholder="Enter your full name")
            reg_email  = st.text_input("📧 Email",        key="reg_email", placeholder="Enter your email")
            college    = st.text_input("🏫 College Name", key="reg_college", placeholder="Enter your college")
            department = st.text_input("📚 Department",   key="reg_dept",  placeholder="e.g. Computer Science")
            reg_pass   = st.text_input("🔒 Password",     type="password", key="reg_pass", placeholder="Create a password")
            reg_pass2  = st.text_input("🔒 Confirm Password", type="password", key="reg_pass2", placeholder="Confirm your password")

            st.markdown("<br>", unsafe_allow_html=True)

            if st.button("📝 Create Account", key="register_btn"):
                if not full_name or not reg_email or not reg_pass or not college or not department:
                    st.markdown('<div class="error-msg">⚠️ Please fill all fields!</div>', unsafe_allow_html=True)
                elif reg_pass != reg_pass2:
                    st.markdown('<div class="error-msg">❌ Passwords do not match!</div>', unsafe_allow_html=True)
                elif len(reg_pass) < 6:
                    st.markdown('<div class="error-msg">❌ Password must be at least 6 characters!</div>', unsafe_allow_html=True)
                else:
                    success, msg = register_user(full_name, reg_email, reg_pass, college, department)
                    if success:
                        st.markdown('<div class="success-msg">✅ Account created! Please login.</div>', unsafe_allow_html=True)
                    else:
                        st.markdown(f'<div class="error-msg">❌ {msg}</div>', unsafe_allow_html=True)
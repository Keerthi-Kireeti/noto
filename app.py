"""
app.py — Main entry point for the AI Study Buddy application.

Run with:  python -m streamlit run app.py

This file sets up the sidebar navigation, applies custom styling
with light/dark theme support, and routes to the correct page.
"""

import streamlit as st

# ── Page Configuration ───────────────────────────────────────────
st.set_page_config(
    page_title="AI Study Buddy",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Theme State ──────────────────────────────────────────────────
if "theme" not in st.session_state:
    st.session_state.theme = "dark"


def toggle_theme():
    """Toggle between light and dark themes."""
    st.session_state.theme = (
        "light" if st.session_state.theme == "dark" else "dark"
    )


is_dark = st.session_state.theme == "dark"

# ── CSS Variables for Theming ────────────────────────────────────
# Using CSS custom properties so both themes share the same markup.

if is_dark:
    theme_vars = """
    :root {
        --bg-primary: #0f0c29;
        --bg-secondary: #1a1a2e;
        --bg-tertiary: #16213e;
        --bg-card: rgba(255, 255, 255, 0.04);
        --bg-card-hover: rgba(255, 255, 255, 0.08);
        --bg-input: rgba(255, 255, 255, 0.05);
        --bg-stat: rgba(255, 255, 255, 0.03);
        --bg-cta: rgba(255, 255, 255, 0.03);
        --border-subtle: rgba(255, 255, 255, 0.08);
        --border-hover: rgba(102, 126, 234, 0.3);
        --border-input: rgba(255, 255, 255, 0.1);
        --text-primary: #e0e0ff;
        --text-secondary: rgba(255, 255, 255, 0.6);
        --text-muted: rgba(255, 255, 255, 0.5);
        --text-faint: rgba(255, 255, 255, 0.3);
        --text-sidebar-sub: rgba(255, 255, 255, 0.4);
        --shadow-card: rgba(102, 126, 234, 0.15);
        --shadow-btn: rgba(102, 126, 234, 0.35);
        --scrollbar-track: rgba(0, 0, 0, 0.1);
        --scrollbar-thumb: rgba(102, 126, 234, 0.3);
        --sidebar-bg: linear-gradient(180deg, #1a1a2e 0%, #16213e 100%);
        --sidebar-border: rgba(255, 255, 255, 0.05);
        --divider: rgba(255, 255, 255, 0.06);
        --radio-hover: rgba(102, 126, 234, 0.15);
        --dl-btn-bg: rgba(255, 255, 255, 0.05);
        --dl-btn-hover: rgba(102, 126, 234, 0.15);
    }
    """
else:
    theme_vars = """
    :root {
        --bg-primary: #f0f2f6;
        --bg-secondary: #ffffff;
        --bg-tertiary: #e8eaf6;
        --bg-card: rgba(255, 255, 255, 0.85);
        --bg-card-hover: rgba(255, 255, 255, 1);
        --bg-input: rgba(255, 255, 255, 0.9);
        --bg-stat: rgba(255, 255, 255, 0.7);
        --bg-cta: rgba(255, 255, 255, 0.6);
        --border-subtle: rgba(102, 126, 234, 0.12);
        --border-hover: rgba(102, 126, 234, 0.4);
        --border-input: rgba(102, 126, 234, 0.18);
        --text-primary: #1a1a2e;
        --text-secondary: #4a4a6a;
        --text-muted: #6a6a8a;
        --text-faint: #9a9ab0;
        --text-sidebar-sub: #8a8aa0;
        --shadow-card: rgba(102, 126, 234, 0.12);
        --shadow-btn: rgba(102, 126, 234, 0.25);
        --scrollbar-track: rgba(0, 0, 0, 0.04);
        --scrollbar-thumb: rgba(102, 126, 234, 0.25);
        --sidebar-bg: linear-gradient(180deg, #f5f5ff 0%, #e8eaf6 100%);
        --sidebar-border: rgba(102, 126, 234, 0.1);
        --divider: rgba(102, 126, 234, 0.1);
        --radio-hover: rgba(102, 126, 234, 0.08);
        --dl-btn-bg: rgba(102, 126, 234, 0.06);
        --dl-btn-hover: rgba(102, 126, 234, 0.12);
    }
    """

# ── Custom CSS ───────────────────────────────────────────────────
st.markdown(
    f"""
    <style>
    /* ─── Theme Variables ─── */
    {theme_vars}

    /* ─── Import Google Fonts ─── */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

    /* ─── Global Styles ─── */
    html, body, [class*="css"] {{
        font-family: 'Inter', sans-serif;
    }}

    .stApp {{
        background: {"linear-gradient(135deg, #0f0c29 0%, #1a1a2e 40%, #16213e 100%)" if is_dark else "linear-gradient(135deg, #f0f2f6 0%, #e8eaf6 40%, #f5f5ff 100%)"};
    }}

    {"" if not is_dark else '''
    /* ─── Dark Mode: Override Streamlit internals ─── */
    .stApp, .stApp > header,
    .main .block-container,
    [data-testid="stAppViewContainer"],
    [data-testid="stHeader"] {
        color: #e0e0ff;
    }

    /* All text elements */
    .stMarkdown, .stMarkdown p, .stMarkdown li,
    .stMarkdown h1, .stMarkdown h2, .stMarkdown h3,
    .stMarkdown h4, .stMarkdown h5, .stMarkdown h6,
    .stText, label, .stRadio label,
    [data-testid="stWidgetLabel"],
    .stSelectbox label, .stMultiSelect label,
    .stTextInput label, .stTextArea label,
    .stNumberInput label, .stSlider label,
    span, p {
        color: #e0e0ff !important;
    }

    /* Selectbox / dropdown */
    [data-baseweb="select"] {
        background-color: rgba(255, 255, 255, 0.05);
    }
    [data-baseweb="select"] > div {
        background-color: rgba(255, 255, 255, 0.05);
        border-color: rgba(255, 255, 255, 0.1);
        color: #e0e0ff;
    }
    [data-baseweb="select"] span {
        color: #e0e0ff !important;
    }

    /* File uploader */
    [data-testid="stFileUploader"] {
        background: rgba(255, 255, 255, 0.03);
        border-color: rgba(255, 255, 255, 0.08);
    }
    [data-testid="stFileUploader"] span,
    [data-testid="stFileUploader"] small {
        color: rgba(255, 255, 255, 0.6) !important;
    }

    /* Sidebar internal background */
    section[data-testid="stSidebar"] > div {
        background: transparent;
    }
    section[data-testid="stSidebar"] span,
    section[data-testid="stSidebar"] p,
    section[data-testid="stSidebar"] label {
        color: rgba(255, 255, 255, 0.8) !important;
    }

    /* Expander */
    [data-testid="stExpander"] {
        background: rgba(255, 255, 255, 0.03);
        border-color: rgba(255, 255, 255, 0.06);
    }
    [data-testid="stExpander"] summary span {
        color: #e0e0ff !important;
    }

    /* Warning / Info / Success boxes */
    [data-testid="stAlert"] {
        background: rgba(255, 255, 255, 0.05);
        color: #e0e0ff;
    }

    /* Tabs */
    .stTabs [data-baseweb="tab"] {
        color: rgba(255, 255, 255, 0.6);
    }
    .stTabs [aria-selected="true"] {
        color: #e0e0ff !important;
    }

    /* Placeholder text */
    ::placeholder {
        color: rgba(255, 255, 255, 0.3) !important;
    }

    /* Spinner */
    .stSpinner > div {
        color: rgba(255, 255, 255, 0.7) !important;
    }
    '''}

    /* ─── Sidebar Styling ─── */
    section[data-testid="stSidebar"] {{
        background: var(--sidebar-bg);
        border-right: 1px solid var(--sidebar-border);
    }}

    section[data-testid="stSidebar"] .stRadio > label {{
        color: var(--text-primary) !important;
        font-weight: 600;
        font-size: 0.9rem;
    }}

    section[data-testid="stSidebar"] .stRadio > div > label {{
        padding: 0.6rem 1rem;
        border-radius: 10px;
        transition: all 0.3s ease;
        cursor: pointer;
    }}

    section[data-testid="stSidebar"] .stRadio > div > label:hover {{
        background: var(--radio-hover);
    }}

    /* ─── Page Header ─── */
    .page-header {{
        padding: 1.5rem 0;
        margin-bottom: 1rem;
    }}

    .page-header h1 {{
        font-size: 2.2rem;
        font-weight: 800;
        background: linear-gradient(135deg, #667eea 0%, #f093fb 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.5rem;
    }}

    .page-header p {{
        color: var(--text-secondary);
        font-size: 1.05rem;
        line-height: 1.6;
    }}

    /* ─── Result Header ─── */
    .result-header h2 {{
        font-size: 1.6rem;
        font-weight: 700;
        color: var(--text-primary);
    }}

    .result-header p {{
        color: var(--text-muted);
        font-size: 0.9rem;
    }}

    /* ─── Feature Cards ─── */
    .feature-card {{
        background: var(--bg-card);
        border: 1px solid var(--border-subtle);
        border-radius: 16px;
        padding: 1.8rem;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        height: 100%;
        backdrop-filter: blur(10px);
    }}

    .feature-card:hover {{
        background: var(--bg-card-hover);
        border-color: var(--border-hover);
        transform: translateY(-4px);
        box-shadow: 0 12px 40px var(--shadow-card);
    }}

    .feature-card .icon {{
        font-size: 2.4rem;
        margin-bottom: 0.8rem;
        display: block;
    }}

    .feature-card h3 {{
        font-size: 1.15rem;
        font-weight: 700;
        color: var(--text-primary);
        margin-bottom: 0.5rem;
    }}

    .feature-card p {{
        color: var(--text-muted);
        font-size: 0.88rem;
        line-height: 1.6;
    }}

    /* ─── Hero Section ─── */
    .hero-section {{
        text-align: center;
        padding: 3rem 1rem 2rem;
    }}

    .hero-section h1 {{
        font-size: 3.2rem;
        font-weight: 800;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 50%, #f093fb 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.8rem;
        line-height: 1.2;
    }}

    .hero-section .subtitle {{
        font-size: 1.2rem;
        color: var(--text-secondary);
        margin-bottom: 2rem;
        line-height: 1.6;
    }}

    .hero-badge {{
        display: inline-block;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 0.4rem 1.2rem;
        border-radius: 50px;
        font-size: 0.8rem;
        font-weight: 600;
        letter-spacing: 0.5px;
        margin-bottom: 1.5rem;
    }}

    /* ─── Stats Section ─── */
    .stat-card {{
        text-align: center;
        padding: 1.5rem;
        background: var(--bg-stat);
        border: 1px solid var(--border-subtle);
        border-radius: 12px;
    }}

    .stat-card .stat-number {{
        font-size: 2rem;
        font-weight: 800;
        background: linear-gradient(135deg, #667eea, #f093fb);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }}

    .stat-card .stat-label {{
        color: var(--text-muted);
        font-size: 0.85rem;
        margin-top: 0.3rem;
    }}

    /* ─── Buttons ─── */
    .stButton > button {{
        border-radius: 10px;
        font-weight: 600;
        transition: all 0.3s ease;
        border: 1px solid var(--border-input);
    }}

    .stButton > button[kind="primary"] {{
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border: none;
        color: white;
    }}

    .stButton > button[kind="primary"]:hover {{
        box-shadow: 0 8px 30px var(--shadow-btn);
        transform: translateY(-2px);
    }}

    /* ─── Input Fields ─── */
    .stTextInput > div > div > input,
    .stTextArea > div > div > textarea {{
        background: var(--bg-input);
        border: 1px solid var(--border-input);
        border-radius: 10px;
        color: var(--text-primary);
    }}

    .stTextInput > div > div > input:focus,
    .stTextArea > div > div > textarea:focus {{
        border-color: #667eea;
        box-shadow: 0 0 0 2px rgba(102, 126, 234, 0.2);
    }}

    /* ─── Expanders ─── */
    .streamlit-expanderHeader {{
        background: var(--bg-card);
        border-radius: 10px;
        font-weight: 600;
    }}

    /* ─── Tabs ─── */
    .stTabs [data-baseweb="tab-list"] {{
        gap: 8px;
    }}

    .stTabs [data-baseweb="tab"] {{
        border-radius: 8px;
        padding: 8px 16px;
    }}

    /* ─── Download Buttons ─── */
    .stDownloadButton > button {{
        background: var(--dl-btn-bg);
        border: 1px solid var(--border-input);
        border-radius: 10px;
    }}

    .stDownloadButton > button:hover {{
        background: var(--dl-btn-hover);
        border-color: var(--border-hover);
    }}

    /* ─── Dividers ─── */
    hr {{
        border-color: var(--divider);
    }}

    /* ─── Footer ─── */
    .footer {{
        text-align: center;
        padding: 2rem 0;
        color: var(--text-faint);
        font-size: 0.8rem;
        border-top: 1px solid var(--divider);
        margin-top: 3rem;
    }}

    /* ─── CTA Box ─── */
    .cta-box {{
        text-align: center;
        padding: 2rem;
        background: var(--bg-cta);
        border: 1px solid var(--border-subtle);
        border-radius: 16px;
    }}

    .cta-box h3 {{
        color: var(--text-primary);
        font-weight: 700;
        margin-bottom: 0.8rem;
    }}

    .cta-box p {{
        color: var(--text-muted);
        max-width: 600px;
        margin: 0 auto;
        line-height: 1.7;
    }}

    /* ─── Section Header ─── */
    .section-header h2 {{
        font-size: 1.8rem;
        font-weight: 700;
        color: var(--text-primary);
    }}

    .section-header p {{
        color: var(--text-muted);
        font-size: 0.95rem;
    }}

    /* ─── Theme Toggle Button ─── */
    .theme-toggle {{
        display: inline-flex;
        align-items: center;
        gap: 0.5rem;
        padding: 0.45rem 1rem;
        border-radius: 50px;
        border: 1px solid var(--border-subtle);
        background: var(--bg-card);
        color: var(--text-muted);
        font-size: 0.78rem;
        font-weight: 600;
        cursor: pointer;
        transition: all 0.3s ease;
        text-decoration: none;
    }}

    .theme-toggle:hover {{
        border-color: var(--border-hover);
        background: var(--bg-card-hover);
    }}

    /* ─── Animations ─── */
    @keyframes fadeInUp {{
        from {{ opacity: 0; transform: translateY(20px); }}
        to   {{ opacity: 1; transform: translateY(0); }}
    }}

    .page-header, .result-header {{
        animation: fadeInUp 0.5s ease-out;
    }}

    .feature-card {{
        animation: fadeInUp 0.5s ease-out;
    }}

    /* ─── Scrollbar ─── */
    ::-webkit-scrollbar {{
        width: 6px;
    }}
    ::-webkit-scrollbar-track {{
        background: var(--scrollbar-track);
    }}
    ::-webkit-scrollbar-thumb {{
        background: var(--scrollbar-thumb);
        border-radius: 3px;
    }}
    </style>
    """,
    unsafe_allow_html=True,
)


# ── Sidebar Navigation ──────────────────────────────────────────
with st.sidebar:
    st.markdown(
        f"""
        <div style="text-align: center; padding: 1rem 0 1.5rem;">
            <div style="font-size: 3rem; margin-bottom: 0.3rem;">🎓</div>
            <h2 style="
                font-size: 1.4rem;
                font-weight: 800;
                background: linear-gradient(135deg, #667eea, #f093fb);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
                margin: 0;
            ">AI Study Buddy</h2>
            <p style="color: var(--text-sidebar-sub); font-size: 0.8rem; margin-top: 0.3rem;">
                Your personal AI tutor
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("---")

    page = st.radio(
        "Navigation",
        options=[
            "🏠  Home",
            "📖  Topic Explainer",
            "📝  Notes Summarizer",
            "🧠  Quiz Generator",
            "🃏  Flashcards",
            "❓  Doubt Solver",
        ],
        label_visibility="collapsed",
    )

    st.markdown("---")

    # ── Theme Toggle ─────────────────────────────────────────
    theme_label = "🌙 Dark Mode" if is_dark else "☀️ Light Mode"
    toggle_label = "Switch to Light" if is_dark else "Switch to Dark"
    st.button(
        f"{'☀️' if is_dark else '🌙'}  {toggle_label}",
        on_click=toggle_theme,
        use_container_width=True,
        key="theme_toggle_btn",
    )

    st.markdown("---")

    # Sidebar footer
    st.markdown(
        f"""
        <div style="text-align: center; padding-top: 0.5rem;">
            <p style="color: var(--text-faint); font-size: 0.75rem;">
                Powered by Google Gemini AI<br>
                Built with Streamlit ❤️
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ── Page Routing ─────────────────────────────────────────────────
if "Home" in page:
    # ── HOME PAGE ────────────────────────────────────────────
    st.markdown(
        """
        <div class="hero-section">
            <div class="hero-badge">✨ AI-POWERED LEARNING</div>
            <h1>AI Study Buddy</h1>
            <p class="subtitle">
                Your intelligent study companion powered by Google Gemini AI.<br>
                Understand concepts, summarize notes, generate quizzes, and more — all in one place.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Stats row
    stat_cols = st.columns(4)
    stats = [
        ("5+", "AI Features"),
        ("∞", "Topics Covered"),
        ("⚡", "Instant Answers"),
        ("📚", "Study Modes"),
    ]
    for col, (number, label) in zip(stat_cols, stats):
        with col:
            st.markdown(
                f"""
                <div class="stat-card">
                    <div class="stat-number">{number}</div>
                    <div class="stat-label">{label}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown("<br>", unsafe_allow_html=True)

    # Feature cards header
    st.markdown(
        """
        <div class="section-header" style="text-align: center; margin-bottom: 1.5rem;">
            <h2>What can Study Buddy do?</h2>
            <p>Explore our AI-powered features designed to supercharge your learning.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    features = [
        (
            "📖",
            "Topic Explainer",
            "Enter any topic and get a clear explanation with real-world examples, "
            "key points, and a quick summary.",
        ),
        (
            "📝",
            "Notes Summarizer",
            "Upload your study notes (PDF or TXT) and get a concise summary, "
            "important points, and exam-ready notes.",
        ),
        (
            "🧠",
            "Quiz Generator",
            "Generate custom MCQ quizzes on any topic with adjustable difficulty "
            "and instant answer explanations.",
        ),
        (
            "🃏",
            "Flashcard Generator",
            "Create interactive flashcards for any topic. Hover to flip and "
            "test your knowledge.",
        ),
        (
            "❓",
            "Doubt Solver",
            "Ask any academic question and get a clear, structured answer "
            "with examples in simple language.",
        ),
    ]

    # Create 3-column grid for top features
    row1_cols = st.columns(3)
    for i, (icon, title, desc) in enumerate(features[:3]):
        with row1_cols[i]:
            st.markdown(
                f"""
                <div class="feature-card">
                    <span class="icon">{icon}</span>
                    <h3>{title}</h3>
                    <p>{desc}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown("<br>", unsafe_allow_html=True)

    row2_cols = st.columns([1, 1, 1])
    for i, (icon, title, desc) in enumerate(features[3:]):
        with row2_cols[i]:
            st.markdown(
                f"""
                <div class="feature-card">
                    <span class="icon">{icon}</span>
                    <h3>{title}</h3>
                    <p>{desc}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

    # Getting Started CTA
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown(
        """
        <div class="cta-box">
            <h3>🚀 Getting Started</h3>
            <p>
                Select a feature from the sidebar to begin studying.
                Each tool is powered by Google Gemini AI to give you
                accurate, student-friendly responses instantly.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Footer
    st.markdown(
        """
        <div class="footer">
            Made with ❤️ by AI Study Buddy · Powered by Google Gemini AI · 2024
        </div>
        """,
        unsafe_allow_html=True,
    )

elif "Topic Explainer" in page:
    from views.topic_explainer import render
    render()

elif "Notes Summarizer" in page:
    from views.summarizer import render
    render()

elif "Quiz Generator" in page:
    from views.quiz_generator import render
    render()

elif "Flashcards" in page:
    from views.flashcards import render
    render()

elif "Doubt Solver" in page:
    from views.doubt_solver import render
    render()

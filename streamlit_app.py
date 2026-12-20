import streamlit as st
from src.graph import app_graph

st.set_page_config(page_title="OutreachPilot", page_icon="✈️", layout="wide")

st.markdown("""
<style>
    /* Global Light Canvas */
    .stApp { background-color: #FFFFFF; color: #0B2545; }
    header[data-testid="stHeader"] {
        background: rgba(255, 255, 255, 0.92);
        backdrop-filter: blur(6px);
    }
    .block-container {
        max-width: 960px;
        padding-top: 4.5rem;
        padding-bottom: 3rem;
    }

    /* Centered Hero */
    .hero-wrap { text-align: center; margin-top: 0.5rem; margin-bottom: 2rem; }
    .hero-pill {
        display: inline-flex;
        align-items: center;
        line-height: 1.4;
        background-color: #EFF6FF;
        color: #1D4ED8;
        border: 1px solid #BFDBFE;
        font-size: 0.72rem;
        font-weight: 700;
        letter-spacing: 0.08em;
        padding: 0.35rem 0.95rem;
        border-radius: 999px;
        margin-bottom: 0.85rem;
    }
    .hero-title {
        color: #0B2545;
        font-size: 2.9rem;
        font-weight: 800;
        letter-spacing: -0.02em;
        margin: 0;
        line-height: 1.1;
    }
    .hero-sub {
        color: #475569;
        font-size: 1.05rem;
        margin-top: 0.55rem;
        margin-bottom: 0;
    }

    /* Input Card Header */
    .input-card-top {
        display: flex;
        justify-content: space-between;
        align-items: center;
        background: #FFFFFF;
        border: 1px solid #CBD5E1;
        border-bottom: 1px solid #E2E8F0;
        border-radius: 14px 14px 0 0;
        padding: 0.75rem 1.1rem;
        margin-top: 0.4rem;
    }
    .input-label-left {
        font-size: 0.78rem;
        font-weight: 700;
        letter-spacing: 0.06em;
        text-transform: uppercase;
        color: #0B2545;
    }
    .dot-orange {
        display: inline-block;
        width: 8px; height: 8px;
        background: #F97316;
        border-radius: 50%;
        margin-right: 0.45rem;
        vertical-align: middle;
    }
    .input-hint-right {
        background: #FEF3C7;
        color: #92400E;
        font-size: 0.72rem;
        font-weight: 600;
        padding: 0.22rem 0.65rem;
        border-radius: 999px;
    }

    label[data-testid="stWidgetLabel"] { display: none; }

    /* Textarea */
    div[data-testid="stTextArea"] {
        margin-top: 0;
        box-shadow: 0 8px 24px rgba(11, 37, 69, 0.05);
        border-radius: 0 0 14px 14px;
    }
    textarea {
        background-color: #F6FAFF !important;
        color: #0B2545 !important;
        border: 1px solid #CBD5E1 !important;
        border-top: none !important;
        border-radius: 0 0 14px 14px !important;
        padding: 1rem 1.1rem !important;
        font-size: 0.96rem !important;
        box-shadow: none !important;
    }
    textarea::placeholder { color: #64748B !important; opacity: 1 !important; }
    textarea:focus { border-color: #1D4ED8 !important; }

    /* Primary Button */
    .action-note { color: #64748B; font-size: 0.85rem; padding-top: 0.68rem; }
    div.stButton > button {
        background: linear-gradient(135deg, #F97316 0%, #EA580C 100%);
        color: #FFFFFF !important;
        font-weight: 700;
        font-size: 0.95rem;
        border: none;
        border-radius: 10px;
        padding: 0.62rem 1.4rem;
        width: 100%;
        box-shadow: 0 6px 16px rgba(249, 115, 22, 0.25);
    }
    div.stButton > button:hover {
        color: #FFFFFF !important;
        box-shadow: 0 8px 20px rgba(234, 88, 12, 0.34);
    }

    /* Fix Download Button Dark Mode Bug */
    div[data-testid="stDownloadButton"] > button {
        background-color: #EFF6FF !important;
        color: #1D4ED8 !important;
        border: 1px solid #1D4ED8 !important;
        border-radius: 8px !important;
        font-weight: 700 !important;
        padding: 0.5rem 1.2rem !important;
        box-shadow: none !important;
    }
    div[data-testid="stDownloadButton"] > button:hover {
        background-color: #1D4ED8 !important;
        color: #FFFFFF !important;
    }

    /* Metric Tiles */
    .metric-tile {
        background: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 12px;
        padding: 0.9rem 1rem;
        box-shadow: 0 4px 12px rgba(11, 37, 69, 0.04);
    }
    .metric-label { font-size: 0.72rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.06em; color: #64748B; }
    .metric-value { font-size: 1.35rem; font-weight: 800; color: #0B2545; margin-top: 0.2rem; }
    .top-navy { border-top: 4px solid #0B2545; }
    .top-blue { border-top: 4px solid #1D4ED8; }
    .top-amber { border-top: 4px solid #FBBF24; }
    .top-orange { border-top: 4px solid #F97316; }

    /* Full-Width Email Card */
    .email-card {
        background-color: #F6FAFF;
        border: 1px solid #CBD5E1;
        border-left: 5px solid #1D4ED8;
        border-radius: 12px;
        padding: 1.3rem 1.5rem;
        color: #0B2545;
        font-size: 0.98rem;
        line-height: 1.65;
        white-space: pre-wrap;
        word-wrap: break-word;
        margin-bottom: 0.85rem;
    }

    /* Content Cards */
    .accent-card {
        background-color: #F6FAFF;
        border: 1px solid #DBEAFE;
        border-left: 4px solid #FBBF24;
        padding: 0.9rem 1.1rem;
        border-radius: 10px;
        margin-bottom: 0.75rem;
        color: #0B2545;
    }
    .section-head {
        color: #0B2545;
        font-size: 1.1rem;
        font-weight: 800;
        margin-top: 1.4rem;
        margin-bottom: 0.6rem;
    }
</style>
""", unsafe_allow_html=True)

# Hero Section (Centered)
st.markdown("""
<div class="hero-wrap">
    <div class="hero-pill">LANGGRAPH &middot; TAVILY &middot; GEMINI</div>
    <h1 class="hero-title">OutreachPilot</h1>
    <p class="hero-sub">Autonomous AI job research &amp; source-grounded cold outreach agent.</p>
</div>
""", unsafe_allow_html=True)

# Centered Input Card
_, center, _ = st.columns([0.08, 1, 0.08])
with center:
    st.markdown("""
    <div class="input-card-top">
        <span class="input-label-left"><span class="dot-orange"></span>Job Target Input</span>
        <span class="input-hint-right">URL or pasted JD</span>
    </div>
    """, unsafe_allow_html=True)

    job_input = st.text_area(
        "Job Target Input",
        height=145,
        placeholder="Paste a job posting URL (https://...) or paste the role requirements here...",
        label_visibility="collapsed",
    )

    note_col, btn_col = st.columns([2.2, 1])
    with note_col:
        st.markdown(
            '<div class="action-note">4-node LangGraph pipeline with self-critique loop</div>',
            unsafe_allow_html=True,
        )
    with btn_col:
        run_clicked = st.button("Generate Outreach")

# Pipeline Execution & Results Deck
if run_clicked:
    if not job_input.strip():
        st.warning("Please paste a job URL or description first.")
    else:
        with st.spinner("Researching company, matching resume, and running self-critique..."):
            result = app_graph.invoke({"job_input": job_input.strip()})

        job = result.get("job_summary", {})
        draft = result.get("draft_email", "")
        word_count = len(draft.split())

        st.markdown("<br>", unsafe_allow_html=True)
        c1, c2, c3, c4 = st.columns(4)
        c1.markdown(
            f'<div class="metric-tile top-navy"><div class="metric-label">Company</div>'
            f'<div class="metric-value">{job.get("company_name", "Unknown")}</div></div>',
            unsafe_allow_html=True,
        )
        c2.markdown(
            f'<div class="metric-tile top-blue"><div class="metric-label">Critique Score</div>'
            f'<div class="metric-value">{result.get("critique_score", 0)}/10</div></div>',
            unsafe_allow_html=True,
        )
        c3.markdown(
            f'<div class="metric-tile top-amber"><div class="metric-label">Revisions</div>'
            f'<div class="metric-value">{result.get("revision_count", 0)}</div></div>',
            unsafe_allow_html=True,
        )
        c4.markdown(
            f'<div class="metric-tile top-orange"><div class="metric-label">Word Count</div>'
            f'<div class="metric-value">{word_count} / 150</div></div>',
            unsafe_allow_html=True,
        )

        # Full-width Final Outreach Email first
        st.markdown('<div class="section-head">Final Outreach Email</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="email-card">{draft}</div>', unsafe_allow_html=True)
        st.download_button("Download Draft (.txt)", draft, file_name="outreach_email.txt")

        # Full-width Critique Feedback
        st.markdown(
            f'<div class="accent-card" style="margin-top: 0.9rem;"><strong>Critique Feedback:</strong> '
            f'{result.get("critique_feedback", "")}</div>',
            unsafe_allow_html=True,
        )

        # Two-column bottom row: Matched Projects + Company News Sources
        left, right = st.columns([1.2, 1])
        with left:
            st.markdown('<div class="section-head">Matched Resume Projects</div>', unsafe_allow_html=True)
            for p in result.get("matched_projects", []):
                st.markdown(
                    f'<div class="accent-card"><strong>{p.get("project_name", "")}</strong><br>'
                    f'{p.get("why_it_fits", "")}</div>',
                    unsafe_allow_html=True,
                )

        with right:
            st.markdown('<div class="section-head">Company News Sources</div>', unsafe_allow_html=True)
            for n in result.get("company_news", []):
                st.markdown(f"- [{n.get('title', 'Source')}]({n.get('url', '')})")

        with st.expander("Inspect Raw Agent State (JSON)"):
            st.json(result)
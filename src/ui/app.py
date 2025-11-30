import streamlit as st
from src.model.predict import predict_fake_probability
import requests
import os
import re

st.set_page_config(
    page_title="Fake Job Detector",
    page_icon="search.png",
    layout="centered"
)

#for hiding Footer
hide_footer ="""
<style>
footer {visibility:hidden !important;}
<style>
"""
st.markdown(hide_footer, unsafe_allow_html=True)

#Custom CSS
custom_css = """
<style>
/* Import real fonts */
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&family=Playfair+Display:wght@600;700&display=swap');

html, body, [data-testid="stAppViewContainer"] {
    font-family: "Poppins", system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    -webkit-font-smoothing: antialiased;
}

/* Background */
[data-testid="stAppViewContainer"] {
    background:
        radial-gradient(circle at top left, #1f2937 0%, #020617 45%, #000000 90%);
    color: #e5e7eb;
}

/* Main content padding */
.block-container {
    padding-top: 2.2rem;
    padding-bottom: 3rem;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, rgba(15,23,42,0.92), rgba(17,24,39,0.8));
    backdrop-filter: blur(22px);
    border-right: 1px solid rgba(148,163,184,0.35);
}
[data-testid="stSidebar"] * {
    color: #e5e7eb !important;
}

/* Title */
.app-title {
    font-family: "Playfair Display", "Poppins", system-ui, sans-serif;
    font-weight: 700;
    letter-spacing: 0.06em;
    font-size: 2.6rem;
    text-align: center;
    margin-bottom: 0.35rem;

    /* Visible fallback */
    color: #f9fafb;

    /* Gradient text */
    background-image: linear-gradient(120deg, #f9fafb, #e5e7eb, #a5b4fc);
    -webkit-background-clip: text;
    background-clip: text;
}

/* Subtitle */
.app-subtitle {
    color: #9ca3af;
    font-size: 0.96rem;
    text-align: center;
    max-width: 700px;
    margin: 0 auto 1.4rem auto;
}

/* Main glass card wrapper */


/* Inner glowing border for glass card */
.main-card::before {
    content: "";
    position: absolute;
    inset: 0;
    border-radius: inherit;
    border: 1px solid rgba(255,255,255,0.55);
    opacity: 0.45;
    pointer-events: none;
    mix-blend-mode: screen;
}

/* Soft highlight in corner */
.main-card::after {
    content: "";
    position: absolute;
    top: -30%;
    left: -15%;
    width: 50%;
    height: 60%;
    background: radial-gradient(circle at center,
                rgba(129,140,248,0.4),
                transparent 70%);
    opacity: 0.45;
    pointer-events: none;
}

/* Label text */
label, .stTextArea label {
    color: #e5e7eb !important;
    font-weight: 500;
}

/* Text area glass effect */
textarea {
    background: radial-gradient(circle at top left,
                rgba(15,23,42,0.9),
                rgba(15,23,42,0.6)) !important;
    border-radius: 1.1rem !important;
    border: 1px solid rgba(255,255,255,0.28) !important;
    color: #e5e7eb !important;
    font-size: 0.95rem !important;
    box-shadow:
        0 18px 40px rgba(15,23,42,0.9),
        0 0 0 1px rgba(15,23,42,0.7);
}
textarea:focus {
    outline: none !important;
    border: 1px solid rgba(129,140,248,0.95) !important;
    box-shadow:
        0 0 0 1px rgba(129,140,248,0.85) !important,
        0 20px 45px rgba(30,64,175,0.9);
}

/* Button */
.stButton > button {
    border-radius: 999px;
    border: none;
    padding: 0.65rem 1.9rem;
    font-weight: 600;
    font-size: 0.96rem;
    background: linear-gradient(135deg, #2582aa, #4b4dba, #4d0393);
    color: #f9fafb;
    box-shadow: 0 16px 28px rgba(30,64,175,0.85);
    cursor: pointer;
    transition: all 0.18s ease-out;
}
.stButton > button:hover {
    transform: translateY(-1px) scale(1.01);
    box-shadow: 0 20px 50px rgba(30,64,175,0.95);
}
.stButton > button:active {
    transform: translateY(0) scale(0.99);
    box-shadow: 0 10px 24px rgba(15,23,42,0.95);
}

/* Metric cards glass look */
[data-testid="stMetric"] {
    background: linear-gradient(135deg,
                rgba(15,23,42,0.85),
                rgba(30,64,175,0.7));
    padding: 1rem 1.25rem;
    border-radius: 1.3rem;
    box-shadow: 0 18px 40px rgba(15,23,42,0.95);
    border: 1px solid rgba(255,255,255,0.22);
    backdrop-filter: blur(18px) saturate(150%);
    position: relative;
    overflow: hidden;
}
[data-testid="stMetric"]::before {
    content: "";
    position: absolute;
    inset: 0;
    border-radius: inherit;
    border: 1px solid rgba(191,219,254,0.9);
    opacity: 0.45;
    pointer-events: none;
}
[data-testid="stMetric"] > div {
    color: #e5e7eb;
}
[data-testid="stMetric"] label {
    color: #9ca3af !important;
    font-size: 0.78rem;
    text-transform: uppercase;
    letter-spacing: 0.09em;
}

/* Alerts */
[data-testid="stAlert"] {
    border-radius: 1.1rem;
    border: 1px solid rgba(255,255,255,0.22);
    box-shadow: 0 14px 34px rgba(15,23,42,0.95);
}

/* Headings */
h2, h3, h4 {
    color: #e5e7eb;
}
</style>
"""
#disclaimer message
st.markdown(
    """
    <style>
    .floating-disclaimer {
        position: fixed;
        bottom: -70px;
        left: 50%;
        transform: translateX(-50%);
        background: rgba(255, 255, 255, 0.10);
        backdrop-filter: blur(14px) saturate(160%);
        -webkit-backdrop-filter: blur(14px) saturate(160%);
        padding: 12px 45px 12px 25px;
        border-radius: 30px;
        color: #e5e7eb;
        font-family: 'Poppins', sans-serif;
        font-size: 0.9rem;
        letter-spacing: 0.5px;
        border: 1px solid rgba(180, 200, 255, 0.25);
        box-shadow: 0 0 18px rgba(110, 140, 255, 0.35);
        opacity: 0;
        animation: slideFadeIn 1.8s ease-out forwards;
        z-index: 99999;
    }

    .dismiss-btn {
        position: absolute;
        right: 12px;
        top: 10px;
        cursor: pointer;
        color: #d1d5db;
        font-size: 1.0rem;
        background: rgba(255, 255, 255, 0.08);
        padding: 2px 7px;
        border-radius: 50%;
        transition: 0.2s ease;
        border: 1px solid rgba(255,255,255,0.2);
    }

    .dismiss-btn:hover {
        color: #fff;
        background: rgba(255, 255, 255, 0.18);
        box-shadow: 0 0 8px rgba(180,200,255,0.5);
    }

    @keyframes slideFadeIn {
        0% { bottom: -70px; opacity: 0; }
        50% { opacity: 0.4; }
        100% { bottom: 25px; opacity: 1; }
    }
    </style>

    <div class="floating-disclaimer" id="disclaimer-box">
        ⚠️ Disclaimer:Always conduct your own independent Research & verification before responding to any job posting Or Suspicious Links.
        <span class="dismiss-btn" onclick="document.getElementById('disclaimer-box').style.display='none';">✖</span>
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown(custom_css, unsafe_allow_html=True)

# Main UI 
st.markdown('<h1 class="app-title">Fake Job Posting Detector</h1>', unsafe_allow_html=True)

st.markdown(
    '<p class="app-subtitle">Quickly Scan job descriptions for common scam patterns using simple rule-based checks and an ML model.</p>',
    unsafe_allow_html=True,
)

# Glass card wrapper
st.markdown('<div class="main-card">', unsafe_allow_html=True)

# text area
job_text = st.text_area(
    "Paste job description",
    height=200,
    placeholder="Copy and paste the full job description here...",
    key="job_input"
)

# callback to clear
def clear_job_input():
    st.session_state["job_input"] = ""

# buttons in one row (safe keys added)
colA, colB = st.columns([1, 1])
with colA:
    analyze = st.button("Analyze Text", key="analyze_btn")
with colB:
    st.button("Clear Text", on_click=clear_job_input, key="clear_btn")


#mail based
FREE_EMAIL_DOMAINS = {
    "gmail.com", "yahoo.com", "hotmail.com", "outlook.com", "rediffmail.com",
    "icloud.com", "zoho.com", "yandex.com", "protonmail.com"
}

EMAIL_REGEX = re.compile(r"[A-Za-z0-9._%+-]+@([A-Za-z0-9.-]+\.[A-Za-z]{2,})")

def extract_email_domain(text: str):
    m = EMAIL_REGEX.search(text)
    if not m:
        return ""
    return m.group(1).lower()


if analyze:
    if job_text:
        # Short input guard
        if len(job_text.strip()) < 30:
            st.warning("Please paste a longer job description (at least 30 characters).")
            st.stop()

        st.info("Analyzing job posting for potential red flags...")

        # 1) ML MODEL PREDICTION

        prob_fake = predict_fake_probability(job_text)   # returns 0.0 - 1.0
        #new block
        domain = extract_email_domain(job_text)

        if domain:
            if domain in FREE_EMAIL_DOMAINS:
                # free email increase fake score
                prob_fake = min(0.99, prob_fake + 0.20)
            else:
                # company-like domain decrease fake score
                prob_fake = max(0.0, prob_fake - 0.10)


        # Cap at 99% so we never show 100% certainty
        try:
            prob_fake = float(prob_fake)
        except Exception:
            prob_fake = 0.0
        prob_fake = max(0.0, min(prob_fake, 0.99))


        # 2) OPTIONAL RULE-BASED REASONS (for explanation only)

        reasons = []
        lower_text = job_text.lower()

        if "gmail.com" in lower_text or "yahoo.com" in lower_text:
            reasons.append("Uses free email domain (e.g., Gmail/Yahoo) instead of official company email.")
        if any(word in lower_text for word in ["urgent", "immediate", "asap", "quick hiring"]):
            reasons.append("Contains overly urgent language, which is common in scam posts.")
        if "payment" in lower_text or "fee" in lower_text:
            reasons.append("Mentions payments/fees, which is often a strong warning sign.")
        if len(job_text) < 100:
            reasons.append("Description is very short and lacks proper details.")

        # 3) UI RESULTS (safer wording)

        def verdict_from_prob(p):
            if p >= 0.95:
                return "Very high risk — likely fake. Manual verification strongly recommended."
            if p >= 0.7:
                return "High risk — treat as suspicious and verify carefully."
            if p >= 0.4:
                return "Medium risk — may be suspicious; check details and verify."
            return "Low risk — likely legitimate but verify essentials."

        verdict_text = verdict_from_prob(prob_fake)
        pct = prob_fake * 100.0

        col1, col2 = st.columns(2)
        with col1:
            st.metric("Estimated Fake Probability", f"{pct:.1f}%")
        with col2:
            if prob_fake >= 0.7:
                st.error(f"🚨 {verdict_text}")
            else:
                st.success(f"✅ {verdict_text}")

        if reasons:
            st.subheader("Suspicious Factors Detected")
            for reason in reasons:
                st.write(f"• {reason}")

    else:
        st.error("Please enter some text to analyze.")

st.markdown("</div>", unsafe_allow_html=True)

# Sidebar
st.sidebar.title("About")
st.sidebar.info(
    "This tool uses a machine-learning model supported by heuristic checks that analyses and predicts the potential fraud risk or legitimacy of a job posting."
    " The results are probabilistic and should not be treated as a final determination."
)

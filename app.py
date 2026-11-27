import streamlit as st
from parser import extract_text_from_pdf
from matcher import calculate_match_score, analyze_skill_gap

st.set_page_config(page_title="Resume Matcher", page_icon="🎯", layout="wide")

st.markdown("""
<style>
    .block-container {
        padding-top: 1.5rem;
        max-width: 1050px;
    }
    .hero-banner {
        background: linear-gradient(135deg, #0A66C2 0%, #00356B 100%);
        color: #FFFFFF;
        padding: 1.8rem 2rem;
        border-radius: 14px;
        margin-bottom: 1.5rem;
        box-shadow: 0 4px 16px rgba(10, 102, 194, 0.28);
    }
    .hero-banner h1 {
        color: #FFFFFF;
        font-size: 1.9rem;
        margin: 0 0 0.35rem 0;
        font-weight: 700;
    }
    .hero-banner p {
        color: rgba(255, 255, 255, 0.88);
        margin: 0;
        font-size: 0.98rem;
    }
    .st-key-upload_box, .st-key-jd_box {
        background-color: #121212 !important;
        border: 1px solid #262626 !important;
        border-radius: 12px !important;
        padding: 1rem !important;
    }
    .result-card {
        background-color: #121212;
        border: 1px solid #262626;
        border-radius: 12px;
        padding: 1.4rem;
        height: 100%;
    }
    .card-matched {
        border-top: 4px solid #22C55E;
    }
    .card-missing {
        border-top: 4px solid #EF4444;
    }
    .card-title {
        font-size: 1.1rem;
        font-weight: 700;
        color: #F8FAFC;
        margin-bottom: 0.9rem;
    }
    .score-wrapper {
        display: flex;
        align-items: center;
        justify-content: space-around;
        flex-wrap: wrap;
        gap: 1.5rem;
        padding: 0.5rem 0;
    }
    .stat-box {
        text-align: center;
    }
    .stat-num {
        font-size: 2rem;
        font-weight: 700;
        color: #F8FAFC;
    }
    .stat-label {
        font-size: 0.88rem;
        color: #94A3B8;
        font-weight: 500;
    }
    .badge-container {
        display: flex;
        flex-wrap: wrap;
        gap: 8px;
    }
    .badge {
        padding: 6px 13px;
        border-radius: 999px;
        font-size: 0.84rem;
        font-weight: 600;
    }
    .badge-match {
        background-color: rgba(34, 197, 94, 0.16);
        color: #4ADE80;
        border: 1px solid rgba(34, 197, 94, 0.35);
    }
    .badge-missing {
        background-color: rgba(239, 68, 68, 0.16);
        color: #F87171;
        border: 1px solid rgba(239, 68, 68, 0.35);
    }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero-banner">
    <h1>Resume & Job Description Matcher</h1>
    <h1>By Harinandan Sunil</h1>
    <p>Uses Hybrid ATS scoring powered by TF-IDF, Cosine Similarity, and Skill Gap Analysis.</p>
</div>
""", unsafe_allow_html=True)

col1, col2 = st.columns(2, gap="medium")

with col1:
    with st.container(border=True, height=250, key="upload_box"):
        st.subheader("1. Upload Resume (PDF)")
        uploaded_file = st.file_uploader("Upload PDF", type=["pdf"], label_visibility="collapsed")

with col2:
    with st.container(border=True, height=250, key="jd_box"):
        st.subheader("2. Job Description")
        jd_text = st.text_area("Paste JD", height=150, placeholder="Paste the job requirements here...", label_visibility="collapsed")

if st.button("Analyze Match", type="primary", use_container_width=True):
    if not uploaded_file:
        st.warning("Please upload a PDF resume.")
    elif not jd_text.strip():
        st.warning("Please paste a job description.")
    else:
        with st.spinner("Analyzing resume..."):
            resume_text = extract_text_from_pdf(uploaded_file)

        if not resume_text:
            st.error("Could not extract text from this PDF. Make sure it is not a scanned image.")
        else:
            score = calculate_match_score(resume_text, jd_text)
            matched_skills, missing_skills = analyze_skill_gap(resume_text, jd_text)

            ring_color = "#22C55E" if score >= 70 else "#F59E0B" if score >= 40 else "#EF4444"
            circumference = 2 * 3.14159 * 42
            offset = circumference * (1 - min(score, 100) / 100)

            st.write("")
            st.markdown(f"""
            <div class="result-card">
                <div class="score-wrapper">
                    <div style="display:flex; align-items:center; gap:1.2rem;">
                        <svg width="105" height="105" viewBox="0 0 100 100">
                            <circle cx="50" cy="50" r="42" fill="none" stroke="#262626" stroke-width="9"/>
                            <circle cx="50" cy="50" r="42" fill="none" stroke="{ring_color}" stroke-width="9"
                                stroke-dasharray="{circumference}" stroke-dashoffset="{offset}"
                                stroke-linecap="round" transform="rotate(-90 50 50)"/>
                            <text x="50" y="55" text-anchor="middle" font-size="18" font-weight="700" fill="#F8FAFC">{score}%</text>
                        </svg>
                        <div>
                            <div style="font-size:1.2rem; font-weight:700; color:#F8FAFC;">Overall Match Score</div>
                            <div style="font-size:0.9rem; color:#94A3B8;">70% Skill Match + 30% Text Similarity</div>
                        </div>
                    </div>
                    <div class="stat-box">
                        <div class="stat-num" style="color:#4ADE80;">{len(matched_skills)}</div>
                        <div class="stat-label">Matched Skills</div>
                    </div>
                    <div class="stat-box">
                        <div class="stat-num" style="color:#F87171;">{len(missing_skills)}</div>
                        <div class="stat-label">Missing Skills</div>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)

            st.write("")
            c1, c2 = st.columns(2, gap="medium")

            with c1:
                if matched_skills:
                    badges = "".join(f'<span class="badge badge-match">{s}</span>' for s in matched_skills)
                    body = f'<div class="badge-container">{badges}</div>'
                else:
                    body = '<div style="color:#94A3B8;">No matching skills found.</div>'

                st.markdown(f"""
                <div class="result-card card-matched">
                    <div class="card-title">Matched Skills</div>
                    {body}
                </div>
                """, unsafe_allow_html=True)

            with c2:
                if missing_skills:
                    badges = "".join(f'<span class="badge badge-missing">{s}</span>' for s in missing_skills)
                    body = f'<div class="badge-container">{badges}</div>'
                else:
                    body = '<div style="color:#94A3B8;">No missing skills detected.</div>'

                st.markdown(f"""
                <div class="result-card card-missing">
                    <div class="card-title">Missing Skills</div>
                    {body}
                </div>
                """, unsafe_allow_html=True)
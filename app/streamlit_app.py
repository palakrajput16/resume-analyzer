import streamlit as st
import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from src.parser import extract_resume_text
from src.scorer import compute_match_score, load_skills_taxonomy, skill_gap_analysis
from src.critique import run_all_checks
from src.llm_feedback import generate_feedback

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

st.set_page_config(page_title="AI Resume Analyzer", layout="wide")

st.title("AI Resume Analyzer")
st.write("Upload your resume and a job description to get a match score, skill-gap breakdown, and AI-written feedback.")

col1, col2 = st.columns(2)

with col1:
    resume_file = st.file_uploader("Upload your resume (PDF or DOCX)", type=["pdf", "docx"])

with col2:
    jd_text = st.text_area("Paste the job description here", height=250)

if st.button("Analyze"):
    if resume_file is None or not jd_text.strip():
        st.error("Please upload a resume and paste a job description before analyzing.")
    else:
        with st.spinner("Extracting resume text..."):
            resume_text = extract_resume_text(resume_file)

        if not resume_text.strip():
            st.error("Couldn't extract any text from this file. It may be a scanned/image-based PDF, which isn't supported.")
        else:
            skills_list = load_skills_taxonomy(os.path.join(BASE_DIR, '..', 'data', 'skills_taxonomy.json'))

            match_score = compute_match_score(resume_text, jd_text)
            gap_result = skill_gap_analysis(resume_text, jd_text, skills_list)
            critique_results = run_all_checks(resume_text)

            st.subheader("Match Score")
            st.metric("Resume-to-Job Match", f"{match_score}%")
            st.caption("Based on word overlap between your resume and the job description. A lower score doesn't always mean a bad fit, see the AI feedback below for nuance this number misses.")

            st.subheader("Skill Gap Analysis")
            tab1, tab2 = st.tabs(["Matched Skills", "Missing Skills"])
            with tab1:
                if gap_result["matched_skills"]:
                    st.write(", ".join(gap_result["matched_skills"]))
                else:
                    st.write("No overlapping skills detected from the taxonomy.")
            with tab2:
                if gap_result["missing_skills"]:
                    st.write(", ".join(gap_result["missing_skills"]))
                else:
                    st.write("No gaps detected, your resume covers every skill from the taxonomy found in the job description.")

            st.subheader("Structural Checks")
            for status, message in critique_results:
                if status == "ok":
                    st.success(message)
                else:
                    st.warning(message)

            st.subheader("AI-Written Feedback")
            with st.spinner("Generating detailed feedback, this takes a few seconds..."):
                try:
                    feedback = generate_feedback(resume_text, jd_text, gap_result)
                    st.markdown(feedback)
                except Exception as e:
                    st.error(f"Couldn't generate AI feedback: {e}")
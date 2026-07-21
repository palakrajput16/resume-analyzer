from src.parser import extract_text_from_pdf
from src.scorer import (
    load_skills_taxonomy,
    skill_gap_analysis,
    compute_match_score,
)
from src.llm_feedback import generate_feedback

# Load resume
with open("sample_resume.pdf", "rb") as f:
    resume_text = extract_text_from_pdf(f)

# Example job description
job_description = """
We are looking for a Python Data Analyst with experience in:

- Python
- SQL
- Tableau
- AWS
- Machine Learning
- Git
- Docker

The candidate should have experience working with data pipelines
and creating dashboards.
"""

# Load skills
skills = load_skills_taxonomy()

# Compute match score
score = compute_match_score(resume_text, job_description)

print("=" * 60)
print("MATCH SCORE")
print(score)
print("=" * 60)

# Skill gap
gap = skill_gap_analysis(
    resume_text,
    job_description,
    skills
)

print("\nSKILL GAP")
print(gap)

print("\nGenerating AI feedback...\n")

# Gemini feedback
feedback = generate_feedback(
    resume_text,
    job_description,
    gap
)

print(feedback)
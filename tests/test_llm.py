from src.llm_feedback import generate_feedback

fake_resume = """
Built a Python data pipeline that processed 10,000 records daily.
"""

fake_jd = """
Looking for a data engineer
with Python and AWS experience.
"""

fake_gap = {
    "missing_skills": ["AWS"],
    "matched_skills": ["Python"],
}

feedback = generate_feedback(
    fake_resume,
    fake_jd,
    fake_gap,
)

print(feedback)
from src.scorer import extract_skills

test_text = """
I have background in marketing
and worked at Google.
"""

skills = [
    "R",
    "Go",
    "Marketing"
]

print(extract_skills(test_text, skills))
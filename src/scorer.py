import json
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def compute_match_score(resume_text, jd_text):
    """Cosine similarity between resume and job description, as a 0-100 score."""
    vectorizer = TfidfVectorizer(stop_words="english")
    tfidf_matrix = vectorizer.fit_transform([resume_text, jd_text])
    score = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
    return round(score * 100, 2)


def load_skills_taxonomy(path="data/skills_taxonomy.json"):
    with open(path) as f:
        return json.load(f)


def extract_skills(text, skills_list):
    """Case-insensitive whole-word match against the skills taxonomy."""
    text_lower = text.lower()
    found = set()
    for skill in skills_list:
        pattern = r"\b" + re.escape(skill.lower()) + r"\b"
        if re.search(pattern, text_lower):
            found.add(skill)
    return found


def skill_gap_analysis(resume_text, jd_text, skills_list):
    resume_skills = extract_skills(resume_text, skills_list)
    jd_skills = extract_skills(jd_text, skills_list)

    return {
        "matched_skills": sorted(jd_skills & resume_skills),
        "missing_skills": sorted(jd_skills - resume_skills),
        "resume_skills": sorted(resume_skills),
        "jd_skills": sorted(jd_skills),
    }
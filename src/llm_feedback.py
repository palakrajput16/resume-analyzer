import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()


def configure_gemini():
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY not found. Add it to your .env file.")
    genai.configure(api_key=api_key)


def generate_feedback(resume_text, jd_text, skill_gap_result):
    configure_gemini()
    model = genai.GenerativeModel("gemini-2.5-flash")

    missing = skill_gap_result["missing_skills"]
    missing_str = ", ".join(missing) if missing else "None detected"

    prompt = f"""You are an expert resume reviewer and career coach.

Below is a candidate's resume and a job description they are applying to.

RESUME:
{resume_text[:4000]}

JOB DESCRIPTION:
{jd_text[:2000]}

The candidate's resume appears to be missing these skills mentioned in the job description: {missing_str}

Provide your feedback in this exact structure:

STRENGTHS:
(3 specific strengths of this resume for this particular role, referencing actual content from the resume)

WEAKNESSES:
(3 specific weaknesses or gaps, referencing actual content, not generic advice)

REWRITTEN BULLET EXAMPLES:
(Take 2 actual bullet points from their resume and rewrite them to be stronger and more quantified, showing before and after)

SKILL GAP ADVICE:
(A short paragraph on how they could realistically close the missing skill gaps above, mention specific courses, certifications, or project ideas)

Keep the tone direct and constructive. Be specific to this resume, not generic resume advice that could apply to anyone."""

    response = model.generate_content(prompt)
    return response.text
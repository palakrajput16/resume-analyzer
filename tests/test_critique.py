from src.parser import extract_text_from_pdf
from src.critique import run_all_checks

with open("sample_resume.pdf", "rb") as f:
    resume_text = extract_text_from_pdf(f)

for status, message in run_all_checks(resume_text):
    print(f"[{status.upper()}] {message}")
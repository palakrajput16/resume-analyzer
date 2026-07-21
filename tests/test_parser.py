from src.parser import extract_text_from_pdf

with open("sample_resume.pdf", "rb") as f:
    text = extract_text_from_pdf(f)

print(text[:500])
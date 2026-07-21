# AI Resume Analyzer

> **An AI-powered resume analysis tool that combines deterministic NLP techniques with LLM-generated feedback to help job seekers understand how well their resume aligns with a specific job description.**

![Python](https://img.shields.io/badge/Python-3.11+-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-Deployed-red)
![Google Gemini](https://img.shields.io/badge/Google-Gemini-blue)
![License](https://img.shields.io/badge/License-MIT-green)

**Live Demo:** https://iinzkjepkrgzqsckncrozk.streamlit.app/

# Why I Built This

During my internship search, I found myself constantly tailoring my resume for different roles.

Sometimes I'd receive interviews, other times I'd hear nothing back. The difficult part wasn't rejection itself; it was not knowing **why**.

Was I missing important technical skills?

Was my resume not aligned with the job description?

Or was I simply not presenting my experience effectively?

Most resume checkers I tried either focused only on formatting or gave generic suggestions that could apply to almost anyone.

I wanted to build something that answered a much more useful question:

> **"How well does my resume match this specific job description, and what can I improve before applying?"**

That idea became **AI Resume Analyzer**.

Instead of relying entirely on an AI model, the application combines explainable NLP techniques with AI-generated recommendations, giving users both measurable insights and personalized feedback.

---

# Features

- Upload resumes in **PDF** or **DOCX**
- ATS-style Resume Match Score
- Skill Gap Detection
- Rule-based Resume Quality Checks
- AI-generated Resume Feedback (Google Gemini)
- Resume Bullet Point Rewriting
- Personalized Suggestions to Improve Missing Skills

---

# Architecture

The application intentionally separates **deterministic analysis** from **AI-generated feedback**.

This makes the results more transparent and easier to explain.

## Deterministic Components

These produce reproducible results.

- Resume parsing
- TF-IDF Resume Match Score
- Cosine Similarity
- Skill Gap Analysis
- Rule-based Resume Checks

## AI Component

Google Gemini is responsible only for qualitative analysis:

- Resume strengths
- Resume weaknesses
- Bullet point rewriting
- Suggestions for closing skill gaps

Keeping these two parts separate ensures that numerical scores remain consistent while AI is used where language understanding actually adds value.

---

# Tech Stack

### Backend

- Python

### NLP

- Scikit-learn
- TF-IDF Vectorizer
- Cosine Similarity

### AI

- Google Gemini API

### Resume Parsing

- pdfplumber
- python-docx

### Frontend

- Streamlit

---

# Project Structure

```text
resume-analyzer/
│
├── app/
│   └── streamlit_app.py
│
├── src/
│   ├── parser.py
│   ├── scorer.py
│   ├── critique.py
│   └── llm_feedback.py
│
├── data/
│   └── skills_taxonomy.json
│
├── tests/
│   ├── test_parser.py
│   ├── test_scorer.py
│   ├── test_critique.py
│   ├── test_llm.py
│   └── test_pipeline.py
│
├── requirements.txt
├── README.md
├── .env.example
└── .gitignore
```

---

# How It Works

1. Upload a resume.
2. Paste a job description.
3. Extract text from the resume.
4. Compute an ATS-style match score.
5. Detect matching and missing skills.
6. Run structural resume checks.
7. Generate personalized AI feedback.
8. Display the complete analysis.

---

# Installation

Clone the repository.

```bash
git clone https://github.com/yourusername/resume-analyzer.git

cd resume-analyzer
```

Create a virtual environment.

```bash
python -m venv venv
```

Activate it.

Windows

```bash
venv\Scripts\activate
```

macOS/Linux

```bash
source venv/bin/activate
```

Install dependencies.

```bash
pip install -r requirements.txt
```

Create a `.env` file.

```env
GEMINI_API_KEY=your_api_key_here
```

Run the app.

```bash
cd app

streamlit run streamlit_app.py
```

---

# Testing

Each component was tested independently before integration.

| Test | Purpose |
|------|----------|
| `test_parser.py` | Verify PDF/DOCX text extraction |
| `test_scorer.py` | Validate TF-IDF scoring and skill-gap detection |
| `test_critique.py` | Check rule-based resume quality metrics |
| `test_llm.py` | Test Gemini API integration |
| `test_pipeline.py` | End-to-end pipeline validation |

---

# Limitations

Like any resume analysis tool, this project has a few limitations.

- TF-IDF measures word overlap rather than semantic similarity.
- Scanned/image-based PDFs are not supported.
- Skill detection depends on a curated taxonomy.
- AI feedback should be treated as guidance rather than absolute truth.

---

# Future Improvements

- Resume comparison against multiple job descriptions
- Dynamic skill extraction instead of a fixed taxonomy
- Semantic embeddings for improved similarity scoring
- OCR support for scanned resumes
- Downloadable PDF reports
- Resume history
- Interactive visual analytics
- Support for multiple LLM providers

---

# What I Learned

Building this project taught me that not every problem should be solved using an LLM.

Some tasks such as scoring resume similarity or identifying missing skills, benefit from deterministic, explainable algorithms.

Other tasks like rewriting resume bullets or providing constructive feedback, benefit from the contextual understanding of a large language model.

Combining both approaches resulted in a system that is more transparent, more reliable, and easier to explain than relying solely on AI.

---

# License

MIT License
# AI Resume Analyzer

Structured ATS resume auditing, job-description keyword matching, STAR bullet rewriting, and tailored mock-interview prep built with **Streamlit**, **Google Gemini 2.5 Flash**, and **pdfplumber / PyMuPDF**.

## Features

- **ATS Resume Audit:** Scores completeness, keyword alignment, formatting quality, and impact phrasing with visual gauges and structured action items.
- **Job Description Matcher:** Compares uploaded resumes against any target JD to highlight matched vs. missing keywords and tailoring steps.
- **STAR Bullet Optimizer:** Rewrites weak experience bullets into three focused STAR variations (technical depth, quantified outcomes, ownership).
- **Interview Prep Assistant:** Generates personalized technical and behavioral questions directly from resume content.

## Deploy to Streamlit Community Cloud

This repository ships ready for one-click deployment on [Streamlit Community Cloud](https://share.streamlit.io/):

1. Connect `Sohham01/AI_Resume_Analyzer` with main file path `app.py` and branch `main`.
2. Open **App Settings → Secrets** and add (see [`.streamlit/secrets.toml.example`](.streamlit/secrets.toml.example)):
   ```toml
   GEMINI_API_KEY = "your-gemini-api-key"
   ```
3. Visitors can also enter their own Gemini API key in the sidebar if no global secret is configured.

## Local Quickstart

```bash
git clone https://github.com/Sohham01/AI_Resume_Analyzer.git
cd AI_Resume_Analyzer
python -m venv .venv
# Windows: .venv\Scripts\activate  |  macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt

# Configure your key via environment variable or .streamlit/secrets.toml
export GEMINI_API_KEY="your-gemini-api-key"
streamlit run app.py
```

## Tests & CI

Offline unit tests cover JSON response sanitization, API key resolution, error handling, and PDF text cleaning:

```bash
pytest tests -q
```

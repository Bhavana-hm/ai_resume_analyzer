# CareerLens AI — Resume Analyzer & Job Recommendation System

A Streamlit-based educational NLP application that extracts resume text, identifies skills, ranks job roles, highlights skill gaps and creates a learning roadmap.

## Features
- PDF and DOCX text extraction with file validation (5 MB limit).
- Resume section detection and a 100+ term skill dictionary.
- Hybrid job-role ranking using TF-IDF/cosine similarity and explicit required-skill coverage.
- 18 starter job-role profiles, skill-gap analysis and learning roadmap.
- Resume quality checklist, optional Gemini feedback and PDF report download.
- SQLite analysis history with optional account registration/login and PBKDF2 password hashing; original resume files are not persisted.
- Tests and Windows PowerShell instructions.

## Requirements
Python 3.10–3.12 recommended. Install Python from python.org and select **Add Python to PATH**. Open this folder in VS Code.

## Windows PowerShell setup
```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
streamlit run app.py
```
If PowerShell blocks activation, run this once in the current terminal: `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`, then activate again.

## Optional Gemini feedback
Open `.env`, add your own `GEMINI_API_KEY`, and load environment variables before starting Streamlit. This project can also run without Gemini; the improvement page provides rule-based fallback feedback. Never commit `.env` to GitHub.

For Streamlit Cloud, add `GEMINI_API_KEY` under App settings → Secrets if you want the optional AI feature. The app otherwise runs without it.

## Run tests
```powershell
pytest -q
```

## GitHub
```powershell
git init
git add .
git commit -m "Initial CareerLens AI project"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/ai-resume-analyzer.git
git push -u origin main
```

## Deploy on Streamlit Community Cloud
1. Push this project to GitHub.
2. Sign in to Streamlit Community Cloud and create an app.
3. Select the repository, branch `main`, and `app.py`.
4. Deploy. Add the optional Gemini secret only if needed.

## How the matching score works
The starter implementation combines TF-IDF cosine similarity between resume text and each role description with required-skill coverage: `score = 100 × (0.55 × text_similarity + 0.45 × required_skill_coverage)`. It is a heuristic compatibility indicator, not a probability of getting hired. The role dataset is a manually authored starter dataset and should be reviewed/expanded for a real deployment.

## Limitations and responsible use
- Image-only/scanned PDFs are not OCR'd. Convert them to searchable PDFs before upload.
- Skill extraction uses a controlled keyword dictionary. It can miss synonyms, context and skills not explicitly written.
- Sentence Transformers is an optional extension and is not required by the default installation. The default implemented matcher is TF-IDF plus cosine similarity; install it with `pip install sentence-transformers` and select the advanced semantic-matching checkbox on the Analyze Resume page to use the included embedding-based ranking function.
- Resume quality score checks basic section completeness and text length; it is not a professional recruiter score.
- This is an educational career-guidance tool, not an automated hiring/rejection system. Never score protected personal characteristics. A missing keyword does not prove a candidate lacks a skill.
- The database stores filename, timestamp, quality score, skill count and top role names, not the original resume text. Use a non-identifying filename if privacy is important.

## Project structure
```text
ai_resume_analyzer/
├── app.py
├── requirements.txt
├── README.md
├── .env.example
├── config/settings.py
├── modules/ (parsing, NLP, matching, roadmap, reports)
├── data/ (job_roles.csv, skill_dictionary.csv)
├── database/db.py
├── components/styles.py
├── tests/
└── sample_resumes/
```

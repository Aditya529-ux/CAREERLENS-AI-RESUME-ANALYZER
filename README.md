# CareerLens — AI Resume Analyzer

**Tagline:** *Your Resume. Your Next Opportunity.*

CareerLens is an intelligent, privacy-first resume analysis platform built with Python, Streamlit, spaCy, scikit-learn, and local sentence embeddings (`all-MiniLM-L6-v2`). It helps students and professionals evaluate resume structure, detect technical and soft skills, compare resumes against target job descriptions, identify weak phrasing, explore matching career roles, and export a polished multi-page PDF report — **completely free and running 100% locally on your computer**.

> **Zero Paid APIs:** CareerLens does not use OpenAI, Gemini, or any external AI API. After one-time dependency and model installation, analysis works offline.

---

## Key Features

- **PDF & DOCX Resume Parsing**: Text, paragraph, heading, table, and readability extraction via `pdfplumber` and `python-docx`, with graceful handling for empty, corrupted, password-protected, and scanned image-only PDFs.
- **Structured Information Extraction**: Detects contact details (name, email, phone, LinkedIn, GitHub, portfolio) and 8 standard resume sections without fabricating missing values (`"Not detected"` when absent).
- **500+ Categorized Skills Database**: Matches 508 practical technical and professional skills across 20 categories with exact, alias, and guarded fuzzy matching (`rapidfuzz`).
- **3-Method Job Description Matching**: Combines exact keyword/skill matching (40%), TF-IDF cosine similarity (20%), and local semantic embedding similarity via `all-MiniLM-L6-v2` (40%), with automatic TF-IDF + keyword fallback if embeddings are unavailable.
- **Explainable ATS-Style Readiness Score (0–100)**: Transparent 6-category weighted scoring breakdown (`Keyword Optimization`, `Skills Relevance`, `Section Completeness`, `Formatting & Readability`, `Action Verbs & Achievements`, `Length & Structure`). Supports **General ATS Readiness** mode when no job description is provided.
- **Safe Resume Highlighting**: Highlights matched skills (green), additional/supporting skills (amber), and weak verbs/formatting patterns (red underline) while preserving original text and listing absent job keywords in a separate panel.
- **Actionable Suggestions & Role Recommendations**: Prioritized High/Medium/Low recommendations with copyable snippets and skill-based matching across 34 entry-level and professional roles.
- **Interactive Plotly Dashboard & PDF Export**: Gauge, radar, skill-gap, and breakdown charts plus multi-page `ReportLab` PDF export with page numbers and branding.

---

## Screenshots

*(Run `streamlit run app.py` locally to explore the interactive views)*

- **Upload & Landing Page**: Clean emerald-accented drag-and-drop PDF/DOCX uploader, optional job description input, and 5-step progress indicator.
- **Analytics Dashboard**: ATS readiness gauge, 4 dynamic KPI cards, Skills Radar, Skills Gap bar chart, Score Breakdown, Highlighted Resume Preview, and Role Recommendations.
- **Skills Analysis / Suggestions / Report / Settings**: Dedicated filterable skill explorer, prioritized rewrites, PDF export, and local model/privacy controls.

---

## Technology Stack

| Layer | Technology |
|---|---|
| Frontend & App Framework | Streamlit, Custom CSS (Inter + system fallbacks) |
| Document Parsing | `pdfplumber`, `python-docx` |
| Local NLP & Embeddings | `spaCy` (`en_core_web_sm`), `sentence-transformers` (`all-MiniLM-L6-v2`), `scikit-learn` (TF-IDF) |
| Skill Matching | `rapidfuzz`, custom JSON database (`508` skills, `20` categories) |
| Visualizations | `Plotly` (Gauge, Radar, Horizontal Bar charts) |
| PDF Export | `ReportLab` |
| Testing | `pytest` |

---

## Folder Structure

```text
CareerLens/
├── app.py
├── config.py
├── requirements.txt
├── README.md
├── .gitignore
├── .streamlit/
│   └── config.toml
├── assets/
│   ├── logo.svg
│   ├── favicon.svg
│   └── styles.css
├── data/
│   ├── skills_db.json
│   ├── action_verbs.json
│   ├── roles.json
│   └── section_aliases.json
├── core/
│   ├── __init__.py
│   ├── parser.py
│   ├── extractor.py
│   ├── scorer.py
│   ├── matcher.py
│   ├── highlighter.py
│   ├── suggestions.py
│   ├── roles.py
│   └── analyzer.py
├── ui/
│   ├── __init__.py
│   ├── components.py
│   ├── charts.py
│   ├── theme.py
│   ├── sidebar.py
│   └── pages/
│       ├── overview.py
│       ├── upload.py
│       ├── dashboard.py
│       ├── skills.py
│       ├── suggestions.py
│       ├── report.py
│       └── settings.py
├── utils/
│   ├── __init__.py
│   ├── report.py
│   ├── helpers.py
│   ├── privacy.py
│   └── validation.py
├── scripts/
│   └── setup_models.py
├── tests/
│   ├── test_parser.py
│   ├── test_extractor.py
│   ├── test_scorer.py
│   ├── test_matcher.py
│   ├── test_suggestions.py
│   ├── test_report.py
│   └── fixtures/
│       ├── sample_resume_1.docx
│       ├── sample_resume_2.pdf
│       └── sample_job_description.txt
├── run.bat
└── run.sh
```

---

## System Requirements

- **OS**: Windows 10/11, macOS, or Linux
- **Python**: Python 3.10, 3.11, or 3.12 (3.10 or 3.11 recommended for broadest wheel compatibility)
- **RAM**: 4 GB minimum (8 GB recommended when running local transformer embeddings)
- **Disk Space**: ~1.5 GB free for Python virtual environment, PyTorch CPU runtime, `en_core_web_sm`, and `all-MiniLM-L6-v2`
- **Internet**: Required **only once** during installation to download Python packages and local model weights

---

## Installation & Running the Application

### Option 1: One-Command Launch (Recommended)

**Windows (PowerShell or CMD):**
```bat
run.bat
```

**macOS / Linux:**
```bash
chmod +x run.sh
./run.sh
```

`run.bat` and `run.sh` automatically create `.venv`, install `requirements.txt`, download/cache the spaCy and sentence-transformer models on first launch, and start Streamlit. Repeat launches skip re-installation and start immediately.

### Option 2: Manual Setup in VS Code Terminal

**Windows PowerShell:**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python scripts\setup_models.py
streamlit run app.py
```

**macOS / Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python scripts/setup_models.py
streamlit run app.py
```

---

## How Local AI Models Work

1. **`en_core_web_sm` (spaCy)**: Runs locally on CPU for tokenization, POS tagging of job-description noun phrases, and optional person-name disambiguation.
2. **`all-MiniLM-L6-v2` (sentence-transformers)**: Cached locally in the Hugging Face cache on first run (`scripts/setup_models.py`), then loaded with `local_files_only=True` and cached via `@st.cache_resource` so model weights remain in memory across page navigation.
3. **Automatic Fallback**: If `all-MiniLM-L6-v2` is unavailable or fails to load, CareerLens automatically falls back to exact keyword/skill matching (65%) + TF-IDF cosine similarity (35%) and informs the user in the UI.

---

## How ATS Scoring & Matching Work

> **Important Disclaimer:** CareerLens produces an **estimated ATS-readiness and job-match score** based on transparent heuristics and local NLP. It is **not** an official score from any employer's proprietary Applicant Tracking System (such as Workday, Greenhouse, or Lever).

### ATS Readiness Weights
| Metric | Weight |
|---|---:|
| Keyword optimization | 30% |
| Skills relevance | 25% |
| Section completeness | 15% |
| Formatting and readability | 10% |
| Action verbs and achievements | 10% |
| Resume length and structure | 10% |

### Job Description Matching Weights
- **Exact Keyword & Skill Coverage**: 40%
- **TF-IDF Cosine Similarity**: 20%
- **Local Semantic Similarity (`all-MiniLM-L6-v2`)**: 40%

When no job description is pasted, CareerLens runs in **General ATS Readiness** mode and never fabricates job-match percentages.

---

## Privacy Explanation

- **Local Processing Only**: Resumes and job descriptions never leave your machine.
- **Ephemeral Storage**: Analysis results live only in `st.session_state` for your active browser session. Temporary files created during parsing are deleted immediately after extraction.
- **No PII Logging**: Candidate personal information is never written to application logs.

---

## Known Limitations

- **Scanned / Image-Only PDFs**: OCR is not included; image-only PDFs are detected and rejected with a clear message asking for a text-based PDF or DOCX.
- **Visual Layout Inspection**: Text extraction cannot measure margins, font families, colors, or multi-column visual alignment.
- **Skill Taxonomy Scope**: While `skills_db.json` includes 508 skills and aliases, highly niche domain certifications or proprietary internal tools may not be recognized automatically.

---

## Troubleshooting

- **PowerShell script execution policy error when activating `.venv`**: Run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` or invoke `.\.venv\Scripts\streamlit.exe run app.py` directly.
- **`en_core_web_sm` missing**: Run `python -m spacy download en_core_web_sm` inside `.venv`.
- **Slow first run**: The first time `all-MiniLM-L6-v2` is cached (~90 MB download), PyTorch initializes local weights; subsequent launches reuse the cached model.

---

## Running Unit Tests

```powershell
.\.venv\Scripts\python.exe -m pytest -v
```

---

## Future Improvements

- Optional offline OCR support (e.g., local Tesseract) for scanned PDFs.
- Side-by-side comparison of multiple resume revisions.
- Custom user-editable skill taxonomy profiles inside Settings.

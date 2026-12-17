"""Central configuration and constants for CareerLens."""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
ASSETS_DIR = BASE_DIR / "assets"
DATA_DIR = BASE_DIR / "data"

APP_NAME = "CareerLens"
APP_TAGLINE = "Your Resume. Your Next Opportunity."
APP_DESCRIPTION = (
    "An intelligent resume analysis platform that helps students and "
    "professionals understand, evaluate and improve their resumes."
)
APP_VERSION = "1.0.0"

# Upload limits and supported formats
MAX_UPLOAD_SIZE_MB = 10
MAX_UPLOAD_SIZE_BYTES = MAX_UPLOAD_SIZE_MB * 1024 * 1024
SUPPORTED_EXTENSIONS = (".pdf", ".docx")

# NLP & AI local model identifiers
SPACY_MODEL_NAME = "en_core_web_sm"
EMBEDDING_MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

# ATS Scoring Weights (must sum to 1.0)
ATS_WEIGHTS = {
    "keyword_optimization": 0.30,
    "skills_relevance": 0.25,
    "section_completeness": 0.15,
    "formatting_readability": 0.10,
    "action_verbs_achievements": 0.10,
    "length_structure": 0.10,
}

# Job-Description Matching Weights
JD_MATCH_WEIGHTS = {
    "keyword": 0.40,
    "tfidf": 0.20,
    "semantic": 0.40,
}

JD_MATCH_FALLBACK_WEIGHTS = {
    "keyword": 0.65,
    "tfidf": 0.35,
    "semantic": 0.00,
}

# Score Labels & Colors
SCORE_BANDS = [
    (90, 100, "Excellent", "#16A34A"),
    (75, 89, "Strong", "#0F766E"),
    (60, 74, "Needs Improvement", "#D97706"),
    (40, 59, "Weak", "#EA580C"),
    (0, 39, "Poor", "#DC2626"),
]

# Design System Palette
COLORS = {
    "bg_main": "#FAFAF7",
    "bg_card": "#FFFFFF",
    "bg_secondary": "#F4F5F0",
    "text_primary": "#1F2937",
    "text_secondary": "#6B7280",
    "border": "#E7E5DF",
    "accent": "#0F766E",
    "accent_hover": "#115E59",
    "success": "#16A34A",
    "warning": "#D97706",
    "danger": "#DC2626",
}

# Fuzzy matching settings
FUZZY_SKILL_THRESHOLD = 88
MIN_FUZZY_SKILL_LENGTH = 4

# Navigation Pages
NAV_PAGES = [
    {"id": "overview", "label": "Overview", "icon": "compass"},
    {"id": "upload", "label": "Upload Resume", "icon": "upload"},
    {"id": "dashboard", "label": "Dashboard", "icon": "bar-chart-2"},
    {"id": "skills", "label": "Skills Analysis", "icon": "layers"},
    {"id": "suggestions", "label": "Suggestions", "icon": "sparkles"},
    {"id": "report", "label": "Report", "icon": "file-text"},
    {"id": "settings", "label": "Settings", "icon": "settings"},
]

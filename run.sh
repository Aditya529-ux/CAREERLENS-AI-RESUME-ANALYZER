#!/usr/bin/env bash
set -euo pipefail

echo "=================================================="
echo "  CareerLens — Local AI Resume Analyzer Launcher"
echo "=================================================="

PYTHON_BIN="${PYTHON_BIN:-python3}"
if ! command -v "$PYTHON_BIN" >/dev/null 2>&1; then
  PYTHON_BIN="python"
fi

if ! command -v "$PYTHON_BIN" >/dev/null 2>&1; then
  echo "[ERROR] Python 3.10+ is required but was not found on PATH."
  exit 1
fi

echo "[INFO] Using $("$PYTHON_BIN" --version)"

if [ ! -d ".venv" ]; then
  echo "[INFO] Creating virtual environment in .venv ..."
  "$PYTHON_BIN" -m venv .venv
fi

# shellcheck disable=SC1091
source .venv/bin/activate

if [ ! -f ".venv/.deps_installed" ]; then
  echo "[INFO] Installing Python dependencies..."
  python -m pip install --upgrade pip
  pip install -r requirements.txt
  touch ".venv/.deps_installed"
else
  echo "[OK] Dependencies already installed in .venv"
fi

if [ ! -f ".venv/.models_ready" ]; then
  echo "[INFO] Verifying / downloading local spaCy and embedding models..."
  python scripts/setup_models.py
  touch ".venv/.models_ready"
else
  echo "[OK] Local NLP/AI models already cached."
fi

echo "[INFO] Starting CareerLens..."
exec streamlit run app.py

@echo off
setlocal enabledelayedexpansion

echo ==================================================
echo   CareerLens — Local AI Resume Analyzer Launcher
echo ==================================================

REM 1. Check whether Python is installed
where python >nul 2>nul
if errorlevel 1 (
    echo [ERROR] Python is not installed or not on PATH.
    echo Please install Python 3.10 or 3.11+ from https://www.python.org/downloads/
    pause
    exit /b 1
)

for /f "tokens=*" %%v in ('python --version') do echo [INFO] Found %%v

REM 2. Create virtual environment if missing
set "FIRST_SETUP=0"
if not exist ".venv\Scripts\python.exe" (
    echo [INFO] Creating virtual environment in .venv ...
    python -m venv .venv
    if errorlevel 1 (
        echo [ERROR] Failed to create virtual environment.
        pause
        exit /b 1
    )
    set "FIRST_SETUP=1"
)

REM 3. Activate the environment
call ".venv\Scripts\activate.bat"

REM 4. Install dependencies only on first setup or if marker is missing
if not exist ".venv\.deps_installed" (
    echo [INFO] Installing Python dependencies from requirements.txt ...
    python -m pip install --upgrade pip
    pip install -r requirements.txt
    if errorlevel 1 (
        echo [ERROR] Failed to install dependencies. Check internet connection or Python version.
        pause
        exit /b 1
    )
    echo installed > ".venv\.deps_installed"
    set "FIRST_SETUP=1"
) else (
    echo [OK] Dependencies already installed in .venv
)

REM 5 & 6. Download and cache spaCy + sentence-transformers models if not yet verified
if not exist ".venv\.models_ready" (
    echo [INFO] Verifying / downloading local spaCy and embedding models ...
    python scripts\setup_models.py
    echo ready > ".venv\.models_ready"
) else (
    echo [OK] Local NLP/AI models already cached.
)

REM 7. Start Streamlit
echo [INFO] Launching CareerLens in your browser ...
streamlit run app.py

endlocal

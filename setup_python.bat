@echo off
chcp 65001 >nul

REM Check for Python
python --version >nul 2>&1
if %errorlevel% neq 0 exit /b 1

REM Create venv if not exists
if not exist .venv (
    python -m venv .venv
)

REM Install dependencies silently
call .venv\Scripts\activate.bat
python -m pip install --upgrade pip --quiet
pip install -r requirements.txt --quiet

exit /b 0

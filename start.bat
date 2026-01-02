@echo off
chcp 65001 >nul
setlocal
title JAESOO : VIRAL RESONANCE PRO v2.5

echo ==================================================================================
echo   🧬 JAESOO : VIRAL RESONANCE PRO (Shorts Factory)
echo   "Masterpiece crafted by Jaesoo"
echo ==================================================================================
echo.

:: 1. Fallback to Python Script (WebUI Mode)
:: Ensure virtual environment is ready
if not exist ".venv" (
    echo 🏗️ [Setup] Preparing fresh environment...
    python -m venv .venv
)

call .venv\Scripts\activate
echo 🏗️ [Phase 1] Checking dependencies...
pip install -r requirements.txt >nul 2>&1

echo 🚀 [Launch] Starting Jaesoo GPU Maestro...
python gpu_ui.py

:end
pause
echo 🎼 [Status] Session concluded.
pause

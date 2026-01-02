@echo off
chcp 65001 >nul
color 0A
title JAESOO Setup - Automatic Installation

echo.
echo ==================================================================================
echo   🚀 JAESOO : VIRAL RESONANCE PRO - Automatic Setup
echo   "One-Click Installation for Windows"
echo ==================================================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Python is not installed!
    echo.
    echo Please install Python 3.10 or higher from:
    echo https://www.python.org/downloads/
    echo.
    echo Make sure to check "Add Python to PATH" during installation!
    pause
    exit /b 1
)

echo ✅ Python detected
python --version
echo.

REM Check Python version
for /f "tokens=2" %%i in ('python --version 2^>^&1') do set PYTHON_VERSION=%%i
echo 📌 Python Version: %PYTHON_VERSION%
echo.

REM Create virtual environment
echo 🏗️ [Step 1/4] Creating virtual environment...
if exist .venv (
    echo ⚠️ Virtual environment already exists, skipping...
) else (
    python -m venv .venv
    if %errorlevel% neq 0 (
        echo ❌ Failed to create virtual environment!
        pause
        exit /b 1
    )
    echo ✅ Virtual environment created
)
echo.

REM Activate virtual environment
echo 🔧 [Step 2/4] Activating virtual environment...
call .venv\Scripts\activate.bat
if %errorlevel% neq 0 (
    echo ❌ Failed to activate virtual environment!
    pause
    exit /b 1
)
echo ✅ Virtual environment activated
echo.

REM Upgrade pip
echo 📦 [Step 3/4] Upgrading pip...
python -m pip install --upgrade pip --quiet
echo ✅ Pip upgraded
echo.

REM Install dependencies
echo 📚 [Step 4/4] Installing dependencies...
echo This may take 2-3 minutes, please wait...
echo.

pip install fastapi uvicorn python-multipart pillow requests google-generativeai --quiet
if %errorlevel% neq 0 (
    echo ❌ Failed to install dependencies!
    pause
    exit /b 1
)
echo ✅ All dependencies installed
echo.

REM Create necessary directories
echo 📁 Creating directories...
if not exist "output_assets" mkdir output_assets
if not exist "assets\fonts" mkdir assets\fonts
echo ✅ Directories created
echo.

REM Check for API key
echo 🔑 Checking API key...
if "%GEMINI_API_KEY%"=="" (
    echo.
    echo ⚠️ WARNING: GEMINI_API_KEY environment variable is not set!
    echo.
    echo You have two options:
    echo   1. Set it as a system environment variable (recommended)
    echo   2. Enter it in the web UI when using the application
    echo.
    echo To set it now, run this command in PowerShell (as Administrator):
    echo   [System.Environment]::SetEnvironmentVariable('GEMINI_API_KEY', 'your-api-key-here', 'User')
    echo.
    echo Or get your API key from: https://aistudio.google.com/app/apikey
    echo.
) else (
    echo ✅ API key found in environment
)

echo.
echo ==================================================================================
echo   ✅ SETUP COMPLETE!
echo ==================================================================================
echo.
echo 🎉 JAESOO is ready to use!
echo.
echo To start the application:
echo   1. Double-click "start.bat"
echo   2. Open your browser to http://localhost:8000
echo.
echo For detailed instructions, see MANUAL.md
echo.
echo Press any key to exit...
pause >nul

@echo off
chcp 65001 >nul
color 0B
title JAESOO - Build EXE with PyInstaller

echo.
echo ==================================================================================
echo   🔨 JAESOO : VIRAL RESONANCE PRO - EXE Builder
echo   "Building standalone executable with PyInstaller"
echo ==================================================================================
echo.

REM Check if virtual environment exists
if not exist .venv (
    echo ❌ Virtual environment not found!
    echo Please run setup.bat first.
    pause
    exit /b 1
)

REM Activate virtual environment
echo 🔧 Activating virtual environment...
call .venv\Scripts\activate.bat
echo.

REM Install PyInstaller
echo 📦 Installing PyInstaller...
pip install pyinstaller --quiet
if %errorlevel% neq 0 (
    echo ❌ Failed to install PyInstaller!
    pause
    exit /b 1
)
echo ✅ PyInstaller installed
echo.

REM Clean previous builds
echo 🧹 Cleaning previous builds...
if exist build rmdir /s /q build
if exist dist rmdir /s /q dist
echo ✅ Cleaned
echo.

REM Build executable
echo 🔨 Building executable...
echo This may take 5-10 minutes, please wait...
echo.

pyinstaller JAESOO.spec --clean
if %errorlevel% neq 0 (
    echo ❌ Build failed!
    pause
    exit /b 1
)

echo.
echo ✅ Build successful!
echo.

REM Copy additional files to dist
echo 📋 Copying additional files...
copy README.md dist\ >nul
copy MANUAL.md dist\ >nul
copy INSTALL.txt dist\ >nul
copy start.bat dist\ >nul
copy requirements.txt dist\ >nul

if not exist dist\output_assets mkdir dist\output_assets
if not exist dist\assets\fonts mkdir dist\assets\fonts

echo ✅ Files copied
echo.

echo ==================================================================================
echo   ✅ BUILD COMPLETE!
echo ==================================================================================
echo.
echo 📁 Executable location: dist\JAESOO.exe
echo.
echo Next steps:
echo   1. Test the executable: cd dist ^&^& JAESOO.exe
echo   2. Build installer: Open installer.iss with Inno Setup
echo.
echo Press any key to exit...
pause >nul

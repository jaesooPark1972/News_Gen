import os
import subprocess
import shutil
from PIL import Image
import customtkinter

def build():
    print("🏗️  [Build] Starting JAESOO EXE construction...")
    
    # 1. Clean previous builds
    for folder in ['build', 'dist']:
        if os.path.exists(folder):
            shutil.rmtree(folder)
            print(f"🧹 Cleaned {folder}")

    # 1.1 Generate ICO from PNG for Windows
    try:
        img = Image.open("assets/logo.png")
        img.save("assets/icon.ico", format='ICO', sizes=[(256, 256), (128, 128), (64, 64), (32, 32), (16, 16)])
        print("🎨 Generated assets/icon.ico")
    except Exception as e:
        print(f"⚠️ ICO generation failed: {e}")

    # 2. Get CustomTkinter path
    ctk_path = os.path.dirname(customtkinter.__file__)
    print(f"📦 CTK Path: {ctk_path}")

    # 3. Build Command
    cmd = [
        "pyinstaller",
        "--noconfirm",
        "--onefile",
        "--windowed",
        "--name", "JAESOO_Maestro",
        "--collect-all", "google",
        "--collect-all", "customtkinter",
        "--collect-all", "PyPDF2",
        "--collect-all", "docx",
        f"--add-data={ctk_path};customtkinter/",
        "--add-data=assets;assets/",
        "--add-data=assets/icon.ico;assets/",
        "--add-data=core;core/",
        "--add-data=main.py;.",
        "--add-data=requirements.txt;.",
        "--add-data=MANUAL.md;.",
        "--add-data=README.md;.",
        "--icon=assets/icon.ico",
        "gpu_ui.py"
    ]

    print(f"🚀 Running: {' '.join(cmd)}")
    subprocess.run(cmd, check=True)
    print("✅ [Build] JAESOO_Maestro.exe created in dist/ folder")

if __name__ == "__main__":
    build()

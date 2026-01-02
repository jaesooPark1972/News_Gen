from fastapi import FastAPI, Request, Form, BackgroundTasks
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import JSONResponse, FileResponse
import uvicorn
import os
import signal
import time
import threading
from main import JaesooOrchestrator
from datetime import datetime
import sys
import webbrowser
import shutil
import traceback
from pathlib import Path

# Helper for PyInstaller paths
def resource_path(relative_path):
    """ Get absolute path to resource, works for dev and for PyInstaller """
    try:
        # PyInstaller creates a temp folder and stores path in _MEIPASS
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

app = FastAPI()

# Global state for auto-shutdown
last_heartbeat = time.time()
shutdown_event = threading.Event()

def checker():
    global last_heartbeat
    while not shutdown_event.is_set():
        time.sleep(10)
        if time.time() - last_heartbeat > 60: # Extended to 60 seconds
            print("🛑 [Auto-Shutdown] No active browser detected. Closing Jaesoo...")
            os.kill(os.getpid(), signal.SIGINT)
            break

# Start the checker thread
threading.Thread(target=checker, daemon=True).start()

# Mount static files correctly for EXE or Dev
app.mount("/static", StaticFiles(directory=resource_path("static")), name="static")

# Ensure output directory exists in the actual execution directory
OUTPUT_DIR = "output_assets"
if not os.path.exists(OUTPUT_DIR):
    os.makedirs(OUTPUT_DIR)

app.mount("/outputs", StaticFiles(directory=OUTPUT_DIR), name="outputs")
templates = Jinja2Templates(directory=resource_path("static"))

# Initialize Orchestrator with safety
def get_orchestrator():
    try:
        return JaesooOrchestrator()
    except Exception as e:
        print(f"❌ [Error] Failed to initialize Orchestrator: {str(e)}")
        import traceback
        traceback.print_exc()
        return None

orchestrator = get_orchestrator()
current_orchestrator = orchestrator

@app.get("/favicon.ico", include_in_schema=False)
async def favicon():
    return JSONResponse(content={}, status_code=204)

@app.get("/")
async def read_root(request: Request):
    global last_heartbeat
    last_heartbeat = time.time()
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/heartbeat")
async def heartbeat():
    global last_heartbeat
    last_heartbeat = time.time()
    return {"status": "alive"}

@app.post("/generate")
def generate_shorts(
    article: str = Form(...), 
    api_key: str = Form(None), 
    mode: str = Form('news'),
    regenerate_voice: bool = Form(False),
    regenerate_images: bool = Form(False)
):
    """Generate viral shorts content based on selected mode."""
    global current_orchestrator
    
    try:
        # Override API key if provided
        if api_key:
            os.environ['GEMINI_API_KEY'] = api_key
            current_orchestrator = JaesooOrchestrator()
        
        file_id = f"web_{datetime.now().strftime('%m%d_%H%M%S')}"
        
        # Phase 1: Analysis (mode-dependent) - Always needed for metadata
        print(f"💎 [Mode] {mode.upper()} Shorts Generation")
        if regenerate_voice:
            print("🎙️ [Selective] Voice-only regeneration")
        if regenerate_images:
            print("🎨 [Selective] Images-only regeneration")
            
        metadata = current_orchestrator.news_analyzer.analyze_with_empathy(article, mode=mode)
        
        # Phase 2: Vocal (skip if only regenerating images)
        if not regenerate_images:
            vocal_path = os.path.join(current_orchestrator.output_dir, f"{file_id}_vocal.wav")
            current_orchestrator.voice_engine.generate_wav(metadata['vocal_script'], vocal_path)
        else:
            print("⏭️ [Skip] Voice generation skipped (images-only mode)")
        
        # Phase 3: Visual (skip if only regenerating voice)
        image_paths = []
        if not regenerate_voice:
            if metadata.get('visual_scenes'):
                # New format: with Korean text overlays
                from core.text_overlay import TextOverlayEngine
                overlay_engine = TextOverlayEngine()
                
                img_dir = os.path.join(current_orchestrator.output_dir, f"{file_id}_images")
                os.makedirs(img_dir, exist_ok=True)
                
                for i, scene in enumerate(metadata['visual_scenes'], 1):
                    try:
                        # Use .jpg extension to match what Nano Banana Pro saves
                        img_path = os.path.join(img_dir, f"scene_{i}.jpg")
                        
                        # Ensure scene is a dictionary
                        if isinstance(scene, str):
                            # Fallback: treat as prompt only
                            prompt = scene
                            text = None
                        elif isinstance(scene, dict):
                            prompt = scene.get('prompt', scene.get('text', 'A beautiful scene'))
                            text = scene.get('text')
                            bubble_position = scene.get('position', 'top-left')  # Get position from AI
                        else:
                            print(f"⚠️ [Scene {i}] Invalid format, skipping")
                            continue
                        
                        # Generate base image
                        current_orchestrator.style_transformer.transform_style(prompt, img_path)
                        
                        # Add Korean text overlay if available
                        if text and isinstance(text, str) and len(text) > 0:
                            try:
                                overlay_engine.add_text_overlay(img_path, text, position=bubble_position)
                            except Exception as overlay_error:
                                print(f"⚠️ [Overlay] Failed for scene {i}: {str(overlay_error)}")
                        
                        image_paths.append(f"/outputs/{file_id}_images/scene_{i}.jpg")
                        
                    except Exception as e:
                        print(f"❌ [Scene {i}] Error: {str(e)}")
                        import traceback
                        traceback.print_exc()
                        continue
            else:
                print("⏭️ [Skip] Image generation skipped (voice-only mode)")
        else:
            print("⏭️ [Skip] Image generation skipped (voice-only mode)")
        
        # Open the output folder for the user (Windows only)
        try:
            os.startfile(os.path.abspath(current_orchestrator.output_dir))
        except Exception:
            pass # Non-windows or other issues
        
        return JSONResponse(content={
            "status": "success",
            "file_id": file_id,
            "title": metadata['thumbnail_title'],
            "script": metadata['vocal_script'],
            "emotion": metadata['emotion_key']
        })
    except Exception as e:
        import traceback
        traceback.print_exc()  # Print full error to console
        print(f"❌ [Error] {str(e)}")
        return JSONResponse(content={"status": "error", "message": str(e)}, status_code=500)

if __name__ == "__main__":
    try:
        print("\n🚀 JAESOO : VIRAL RESONANCE PRO - Starting Server...")
        print("🔗 UI Access: http://localhost:8000")
        print("--------------------------------------------------")
        
        # Open browser automatically
        threading.Timer(1.5, lambda: webbrowser.open("http://localhost:8000")).start()
        
        uvicorn.run(app, host="127.0.0.1", port=8000, log_level="info")
    except Exception as e:
        print("\n" + "="*50)
        print("❌ FATAL ERROR DURING STARTUP")
        print("="*50)
        traceback.print_exc()
        print("\nPress Enter to close this window...")
        input()
    finally:
        print("\nServer stopped. Press Enter to exit...")
        # input() # Optional: keeping it commented for normal exits unless you want it

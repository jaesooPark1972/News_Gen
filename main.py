import sys
import os
import json
import time
from datetime import datetime
from dotenv import load_dotenv
from core.style_engine import KAestheticTransformer
from core.news_analyzer import JaesooNewsAnalyzer
from core.voice_engine import JaesooVoiceEngine

# Load environment variables
load_dotenv()

# Ensure console handles Hangeul properly (with None-safe checking for Windowed mode)
try:
    if sys.stdout and hasattr(sys.stdout, "encoding") and sys.stdout.encoding and sys.stdout.encoding != 'utf-8':
        try:
            sys.stdout.reconfigure(encoding='utf-8')
        except AttributeError:
            # Fallback for older python or specific environments
            import codecs
            sys.stdout = codecs.getwriter("utf-8")(sys.stdout.detach())
except (AttributeError, TypeError):
    # If stdout is None or problematic, skip encoding configuration
    pass

# Helper for PyInstaller paths (needed here too for standalone run)
def resource_path(relative_path):
    """ Get absolute path to resource, works for dev and for PyInstaller """
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

def get_writable_base_dir():
    """ Get a writable directory for application data, prioritizing D: drive if possible """
    app_name = "JAESOO_Resonance"
    
    if getattr(sys, 'frozen', False):
        # 1. Try D: Drive first (User Preference)
        d_path = os.path.join("D:\\", app_name)
        try:
            os.makedirs(d_path, exist_ok=True)
            test_file = os.path.join(d_path, '.write_test')
            with open(test_file, 'w') as f: f.write('test')
            os.remove(test_file)
            return d_path
        except:
            pass

        # 2. Try EXE directory
        exe_dir = os.path.dirname(sys.executable)
        try:
            test_file = os.path.join(exe_dir, '.write_test')
            with open(test_file, 'w') as f: f.write('test')
            os.remove(test_file)
            return exe_dir
        except:
            # 3. Last resort: Documents folder
            docs_path = os.path.join(os.path.expanduser("~"), "Documents", app_name)
            os.makedirs(docs_path, exist_ok=True)
            return docs_path
    else:
        # Running as script - use current directory
        return os.getcwd()

class JaesooOrchestrator:
    """
    Jaesoo Master Orchestrator: Comprehensive News-to-Shorts Automation.
    Monitors news texts and generates Photo + WAV Masterpieces.
    """
    
    def __init__(self, config_path=None, api_key_override=None):
        # Determine writable base directory
        self.base_dir = get_writable_base_dir()

        if config_path is None:
            config_path = resource_path("config/config.json")
            
        try:
            with open(config_path, 'r', encoding='utf-8') as f:
                self.config = json.load(f)
        except FileNotFoundError:
            print(f"⚠️ [Warning] Config file not found at {config_path}. Using internal defaults...")
            # Fallback hardcoded defaults if config is missing even in bundle
            self.config = {
                "paths": {"input_dir": "input_news", "output_dir": "output_assets", "log_dir": "logs"},
                "engine_settings": {"vocal_gender": "Female"},
                "automation": {"polling_interval_seconds": 10},
                "premium_api": {"nanobanana_pro": {"enabled": True, "api_key": "USE_ENV_OR_WEB_UI"}}
            }
        
        # Use absolute paths in writable directory
        self.input_dir = os.path.join(self.base_dir, self.config['paths']['input_dir'])
        self.output_dir = os.path.join(self.base_dir, self.config['paths']['output_dir'])
        self.log_dir = os.path.join(self.base_dir, self.config['paths']['log_dir'])
        
        # Determine API Key: Web UI Override > .env > config.json
        self.api_key = api_key_override or os.getenv("GEMINI_API_KEY") or self.config.get('premium_api', {}).get('nanobanana_pro', {}).get('api_key')
        
        # Initialize Engines with dynamic key
        premium_cfg = self.config.get('premium_api', {}).get('nanobanana_pro', {}).copy()
        if self.api_key and self.api_key != "USE_ENV_OR_WEB_UI":
            premium_cfg['enabled'] = True
            premium_cfg['api_key'] = self.api_key
            
        self.style_transformer = KAestheticTransformer(premium_config=premium_cfg)
        self.news_analyzer = JaesooNewsAnalyzer(premium_config=premium_cfg)
        self.voice_engine = JaesooVoiceEngine(premium_config=premium_cfg, gender=self.config['engine_settings'].get('vocal_gender', 'Female'))
        
        # Ensure directories exist (in the writable Base Directory)
        import zipfile
        self.zipfile = zipfile # For Nanobanana Pro bundling
        os.makedirs(self.input_dir, exist_ok=True)
        os.makedirs(self.output_dir, exist_ok=True)
        os.makedirs(self.log_dir, exist_ok=True)

    def log_event(self, message):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        try:
            os.makedirs(self.log_dir, exist_ok=True)
            log_file = os.path.join(self.log_dir, "automation.log")
            with open(log_file, 'a', encoding='utf-8') as f:
                f.write(f"[{timestamp}] {message}\n")
        except:
            pass

        # Safe print that handles None stdout (common in windowed mode)
        try:
            print(f"🚀 [Orchestrator] {message}")
        except (AttributeError, TypeError):
            pass

    def run_forever(self):
        self.log_event(f"Jaesoo 'Empathy Maestro' Started. Base: {self.base_dir}")
        
        processed_files = set()
        supported_extensions = ('.txt', '.pdf', '.docx', '.doc')
        
        try:
            while True:
                # 1. Look for News Documents
                try:
                    all_files = os.listdir(self.input_dir)
                except FileNotFoundError:
                    os.makedirs(self.input_dir, exist_ok=True)
                    all_files = []
                
                news_files = set(f for f in all_files if f.lower().endswith(supported_extensions))
                
                for file_name in news_files - processed_files:
                    try:
                        file_id = os.path.splitext(file_name)[0]
                        file_path = os.path.join(self.input_dir, file_name)
                        
                        self.log_event(f"Resonating with document: {file_name}")
                        
                        # Phase 1: High-Fidelity Loading & Empathy Analysis
                        raw_content = self.news_analyzer.load_content(file_path)
                        metadata = self.news_analyzer.analyze_with_empathy(raw_content)
                        
                        # Phase 2: Vocal Metamorphosis (WAV)
                        vocal_path = os.path.join(self.output_dir, f"{file_id}_vocal.wav")
                        self.voice_engine.generate_wav(metadata['vocal_script'], vocal_path)
                        
                        # Phase 3: Visual Stylization (Shorts Cover & Thumbnail)
                        if metadata.get('visual_scenes'):
                            # Nanobanana Pro: Multi-image Scenario with Text Overlays
                            from core.text_overlay import TextOverlayEngine
                            overlay_engine = TextOverlayEngine()
                            
                            images_dir = os.path.join(self.output_dir, f"{file_id}_images")
                            os.makedirs(images_dir, exist_ok=True)
                            image_paths = []
                            
                            for i, scene in enumerate(metadata['visual_scenes'], 1):
                                img_path = os.path.join(images_dir, f"scene_{i}.png")
                                
                                # Generate base image (no text)
                                self.style_transformer.transform_style(scene['prompt'], img_path)
                                
                                # Add Korean text overlay
                                if scene.get('text'):
                                    overlay_engine.add_text_overlay(
                                        img_path, 
                                        scene['text'], 
                                        position='top'
                                    )
                                
                                image_paths.append(img_path)
                            
                            # Zip for Nanobanana Pro
                            zip_path = os.path.join(self.output_dir, f"{file_id}_bundle.zip")
                            with self.zipfile.ZipFile(zip_path, 'w', self.zipfile.ZIP_DEFLATED) as zf:
                                zf.write(vocal_path, arcname=f"narration.wav")
                                for i, imgp in enumerate(image_paths, 1):
                                    zf.write(imgp, arcname=f"images/scene_{i}.png")
                        elif metadata.get('visual_prompts'):
                            # Fallback: Old format
                            images_dir = os.path.join(self.output_dir, f"{file_id}_images")
                            os.makedirs(images_dir, exist_ok=True)
                            image_paths = []
                            for i, p in enumerate(metadata['visual_prompts'], 1):
                                img_path = os.path.join(images_dir, f"scene_{i}.jpg")
                                self.style_transformer.transform_style(f"GEMINI_3: {p}", img_path)
                                image_paths.append(img_path)
                            
                            # Zip for Nanobanana Pro
                            zip_path = os.path.join(self.output_dir, f"{file_id}_bundle.zip")
                            with self.zipfile.ZipFile(zip_path, 'w', self.zipfile.ZIP_DEFLATED) as zf:
                                zf.write(vocal_path, arcname=f"narration.wav")
                                for i, imgp in enumerate(image_paths, 1):
                                    zf.write(imgp, arcname=f"images/scene_{i}.jpg")
                        else:
                            # Local Mode: Single Cover
                            cover_path = os.path.join(self.output_dir, f"{file_id}_cover.jpg")
                            self.style_transformer.transform_style(
                                f"CONTEXT: {metadata['visual_prompt']}", 
                                cover_path
                            )
                        
                        thumbnail_path = os.path.join(self.output_dir, f"{file_id}_thumbnail.jpg")
                        self.style_transformer.transform_style(
                            f"THUMBNAIL: {metadata['thumbnail_prompt']}", 
                            thumbnail_path
                        )
                        
                        # Phase 4: Production Report
                        report_path = os.path.join(self.output_dir, f"{file_id}_production_plan.txt")
                        with open(report_path, 'w', encoding='utf-8') as rf:
                            rf.write(f"=== Jaesoo Shorts Production Plan ===\n")
                            rf.write(f"Target Duration: 35-40 seconds\n")
                            rf.write(f"Producer: 나노바나나Pro\n")
                            rf.write(f"Emotion: {metadata['emotion_key']}\n\n")
                            rf.write(f"--- SCRIPT ---\n")
                            rf.write(metadata['vocal_script'])
                            rf.write("\n\n--- ASSETS ---\n")
                            rf.write(f"Audio: {file_id}_vocal.wav\n")
                            rf.write(f"Images: {file_id}_images folder\n")

                        self.log_event(f"🎼 [Masterpiece Ready] {file_id}")
                        processed_files.add(file_name)
                        
                    except Exception as e:
                        self.log_event(f"❌ Error in {file_name}: {str(e)}")
                
                # 2. Image Stylization
                try:
                    image_files = set(f for f in os.listdir(self.input_dir) if f.lower().endswith(('.png', '.jpg', '.jpeg')))
                    for img in image_files - processed_files:
                        input_path = os.path.join(self.input_dir, img)
                        output_path = os.path.join(self.output_dir, f"stylized_{img}")
                        self.style_transformer.transform_style(input_path, output_path)
                        processed_files.add(img)
                except: pass

                time.sleep(self.config['automation']['polling_interval_seconds'])
                
        except KeyboardInterrupt:
            self.log_event("Orchestrator stopped.")

if __name__ == "__main__":
    orchestrator = JaesooOrchestrator()
    orchestrator.run_forever()

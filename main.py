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

# Ensure console handles Hangeul properly
if sys.stdout.encoding != 'utf-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except AttributeError:
        # Fallback for older python or specific environments
        import codecs
        sys.stdout = codecs.getwriter("utf-8")(sys.stdout.detach())

# Helper for PyInstaller paths (needed here too for standalone run)
def resource_path(relative_path):
    """ Get absolute path to resource, works for dev and for PyInstaller """
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

class JaesooOrchestrator:
    """
    Jaesoo Master Orchestrator: Comprehensive News-to-Shorts Automation.
    Monitors news texts and generates Photo + WAV Masterpieces.
    """
    
    def __init__(self, config_path=None, api_key_override=None):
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
        
        self.input_dir = self.config['paths']['input_dir']
        self.output_dir = self.config['paths']['output_dir']
        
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
        
        # Ensure directories exist (in the CWD, not in _MEIPASS!)
        import zipfile
        self.zipfile = zipfile # For Nanobanana Pro bundling
        os.makedirs(self.input_dir, exist_ok=True)
        os.makedirs(self.output_dir, exist_ok=True)
        os.makedirs(self.config['paths']['log_dir'], exist_ok=True)

    def log_event(self, message):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_dir = self.config['paths']['log_dir']
        os.makedirs(log_dir, exist_ok=True)
        log_file = os.path.join(log_dir, "automation.log")
        with open(log_file, 'a', encoding='utf-8') as f:
            f.write(f"[{timestamp}] {message}\n")
        print(f"🚀 [Orchestrator] {message}")

    def run_forever(self):
        self.log_event("Jaesoo 'Empathy Maestro' Orchestrator Started...")
        
        processed_files = set()
        supported_extensions = ('.txt', '.pdf', '.docx', '.doc')
        
        try:
            while True:
                # 1. Look for News Documents (TXT, PDF, DOCX)
                all_files = os.listdir(self.input_dir)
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
                        # The audio now carries the emotional weight extracted by the engine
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
                                # Write report too
                        elif metadata.get('visual_prompts'):
                            # Fallback: Old format without text overlays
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
                                # Write report too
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
                        
                        # Phase 4: Full Production Report (30-45s Optimized)
                        report_path = os.path.join(self.output_dir, f"{file_id}_production_plan.txt")
                        with open(report_path, 'w', encoding='utf-8') as rf:
                            rf.write(f"=== Jaesoo Shorts Production Plan (30-45s) ===\n")
                            rf.write(f"Target Duration: 35-40 seconds\n")
                            rf.write(f"Producer: 나노바나나Pro (Gemini Enhanced)\n" if metadata.get('visual_prompts') else "Producer: Jaesoo Local Engine\n")
                            rf.write(f"Emotion: {metadata['emotion_key']} ({metadata['profile_desc']})\n\n")
                            rf.write(f"--- THUMBNAIL STRATEGY ---\n")
                            rf.write(f"Recommended Title: {metadata['thumbnail_title']}\n")
                            rf.write(f"Style: Modern Eye-Catching / Neon / High-Contrast\n\n")
                            rf.write(f"--- SCRIPT ---\n")
                            rf.write(metadata['vocal_script'])
                            rf.write("\n\n--- ASSETS ---\n")
                            rf.write(f"Audio: {file_id}_vocal.wav\n")
                            if metadata.get('visual_prompts'):
                                rf.write(f"Visuals: {file_id}_images folder (6 scenes)\n")
                                rf.write(f"Bundle: {file_id}_bundle.zip\n")
                            else:
                                rf.write(f"Cover: {file_id}_cover.jpg\n")
                            rf.write(f"Thumbnail Layout: {file_id}_thumbnail.jpg\n")

                        self.log_event(f"🎼 [Masterpiece Ready] {file_id}: Multi-media assets realized.")
                        processed_files.add(file_name)
                        
                    except Exception as e:
                        self.log_event(f"❌ Resonance Error in {file_name}: {str(e)}")
                
                # 2. Support for Direct Image Stylization
                image_files = set(f for f in os.listdir(self.input_dir) if f.lower().endswith(('.png', '.jpg', '.jpeg')))
                for img in image_files - processed_files:
                    # Previous logic for direct stylization
                    input_path = os.path.join(self.input_dir, img)
                    output_path = os.path.join(self.output_dir, f"stylized_{img}")
                    self.style_transformer.transform_style(input_path, output_path)
                    processed_files.add(img)

                time.sleep(self.config['automation']['polling_interval_seconds'])
                
        except KeyboardInterrupt:
            self.log_event("Orchestrator stopped by user.")

if __name__ == "__main__":
    orchestrator = JaesooOrchestrator()
    orchestrator.run_forever()

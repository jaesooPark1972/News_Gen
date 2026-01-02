import os
import sys
import threading
import queue
import time
from datetime import datetime
from pathlib import Path
from PIL import Image
import customtkinter as ctk
from main import JaesooOrchestrator
from core.text_overlay import TextOverlayEngine

# Setup Theme
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")  # We'll use custom colors mostly

class JaesooGPUApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Window Config
        self.title("JAESOO : VIRAL RESONANCE PRO")
        self.geometry("1100x750")
        
        # Color Palette - Antigravity Premium
        self.neon_teal = "#24f3ff"
        self.neon_pink = "#ff3b99"
        self.deep_bg = "#0f111a"
        self.glass_bg = "#1a1c29"

        # Initialize Orchestrator
        self.orchestrator = JaesooOrchestrator()
        self.overlay_engine = TextOverlayEngine()
        
        # UI State
        self.log_queue = queue.Queue()
        self.is_generating = False

        self._build_sidebar()
        self._build_main_view()
        self._build_console()
        
        # Start queue checker
        self.after(100, self.process_logs)

    def _build_sidebar(self):
        # Sidebar Container
        self.sidebar = ctk.CTkFrame(self, width=280, corner_radius=0, fg_color=self.glass_bg)
        self.sidebar.pack(side="left", fill="y", padx=0, pady=0)

        # Title / Brand
        self.logo_label = ctk.CTkLabel(
            self.sidebar, 
            text="JAESOO\nRESONANCE", 
            font=ctk.CTkFont(size=24, weight="bold", family="Orbitron"),
            text_color=self.neon_teal
        )
        self.logo_label.pack(pady=(30, 10))
        
        self.sub_label = ctk.CTkLabel(
            self.sidebar, 
            text="Viral Shorts Automation", 
            font=ctk.CTkFont(size=12),
            text_color="gray"
        )
        self.sub_label.pack(pady=(0, 30))

        # Mode Selection
        self.mode_var = ctk.StringVar(value="news")
        ctk.CTkLabel(self.sidebar, text="Generation Mode", font=ctk.CTkFont(size=14, weight="bold")).pack(anchor="w", padx=20)
        
        modes = [("News Briefing", "news"), ("Viral Shorts", "viral"), ("Emotional Story", "story"), ("Cyberpunk Info", "cyber")]
        for text, val in modes:
            rb = ctk.CTkRadioButton(
                self.sidebar, text=text, variable=self.mode_var, value=val,
                fg_color=self.neon_teal, hover_color=self.neon_pink
            )
            rb.pack(anchor="w", padx=30, pady=5)

        # API Key
        ctk.CTkLabel(self.sidebar, text="Gemini API Key (Optional)", font=ctk.CTkFont(size=14, weight="bold")).pack(anchor="w", padx=20, pady=(20, 5))
        self.api_entry = ctk.CTkEntry(self.sidebar, placeholder_text="Enter API key to override...", show="*", width=220)
        self.api_entry.pack(padx=20, pady=5)

        # Generate Button
        self.gen_button = ctk.CTkButton(
            self.sidebar, 
            text="GENERATE MASTERPIECE", 
            command=self.start_generation,
            font=ctk.CTkFont(size=14, weight="bold"),
            fg_color="#1e3a8a",
            hover_color=self.neon_teal,
            height=45
        )
        self.gen_button.pack(side="bottom", fill="x", padx=20, pady=20)

    def _build_main_view(self):
        # Main Container
        self.main_content = ctk.CTkFrame(self, fg_color="transparent")
        self.main_content.pack(side="top", fill="both", expand=True, padx=20, pady=20)

        # Input Section
        self.input_frame = ctk.CTkFrame(self.main_content, fg_color=self.glass_bg)
        self.input_frame.pack(fill="x", pady=(0, 20))
        
        ctk.CTkLabel(self.input_frame, text="Article / Script Input", font=ctk.CTkFont(size=16, weight="bold")).pack(anchor="w", padx=15, pady=10)
        self.text_input = ctk.CTkTextbox(self.input_frame, height=200, font=ctk.CTkFont(size=13))
        self.text_input.pack(fill="x", padx=15, pady=(0, 15))

        # Result Section (Top: Metadata, Bottom: Images)
        self.result_frame = ctk.CTkFrame(self.main_content, fg_color="transparent")
        self.result_frame.pack(fill="both", expand=True)

        # Result Metadata
        self.meta_frame = ctk.CTkFrame(self.result_frame, fg_color=self.glass_bg, width=400)
        self.meta_frame.pack(side="left", fill="both", expand=True, padx=(0, 10))
        
        self.title_label = ctk.CTkLabel(self.meta_frame, text="Ready to Amplify...", font=ctk.CTkFont(size=18, weight="bold"), text_color=self.neon_teal)
        self.title_label.pack(pady=10, padx=15, anchor="w")
        
        self.script_display = ctk.CTkTextbox(self.meta_frame, font=ctk.CTkFont(size=12), fg_color="#0a0a0f")
        self.script_display.pack(fill="both", expand=True, padx=15, pady=(0, 15))

        # Image Preview
        self.image_frame = ctk.CTkScrollableFrame(self.result_frame, fg_color=self.glass_bg, width=350, label_text="Visual Scenes")
        self.image_frame.pack(side="right", fill="both")
        self.image_labels = []

    def _build_console(self):
        # Console Log at bottom
        self.console = ctk.CTkTextbox(self, height=120, fg_color="#050505", text_color="#00ff41", font=ctk.CTkFont(family="Consolas", size=11))
        self.console.pack(side="bottom", fill="x", padx=20, pady=(0, 20))
        self.log("🚀 System initialized and connected to GPU resonance.")

    def log(self, message):
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.log_queue.put(f"[{timestamp}] {message}\n")

    def process_logs(self):
        try:
            while True:
                msg = self.log_queue.get_nowait()
                self.console.insert("end", msg)
                self.console.see("end")
        except queue.Empty:
            pass
        self.after(100, self.process_logs)

    def start_generation(self):
        if self.is_generating:
            return
        
        article_text = self.text_input.get("1.0", "end-1c").strip()
        if not article_text:
            self.log("⚠️ Please enter some text to process.")
            return

        self.is_generating = True
        self.gen_button.configure(state="disabled", text="PROCESSING...")
        self.title_label.configure(text="Resonating with AI...")
        
        # Run in thread
        thread = threading.Thread(target=self.generation_task, args=(article_text,))
        thread.daemon = True
        thread.start()

    def generation_task(self, article):
        try:
            # 1. Setup Orchestrator
            api_key = self.api_entry.get().strip()
            if api_key:
                os.environ['GEMINI_API_KEY'] = api_key
                self.orchestrator = JaesooOrchestrator()
                self.log("🔑 API Key updated for this session.")

            mode = self.mode_var.get()
            file_id = f"gpu_{datetime.now().strftime('%m%d_%H%M%S')}"
            self.log(f"💎 Initializing {mode.upper()} mode for {file_id}")

            # 2. Empathy Analysis
            self.log("🧠 Phase 1: Deep News Analysis...")
            metadata = self.orchestrator.news_analyzer.analyze_with_empathy(article, mode=mode)
            
            self.after(0, lambda m=metadata: self.update_metadata(m))

            # 3. Vocal Generation
            self.log("🎙️ Phase 2: Calibrating Vocal Frequencies...")
            vocal_path = os.path.join(self.orchestrator.output_dir, f"{file_id}_vocal.wav")
            self.orchestrator.voice_engine.generate_wav(metadata['vocal_script'], vocal_path)
            self.log("✅ Vocal masterpiece rendered.")

            # 4. Visual Generation
            if metadata.get('visual_scenes'):
                self.log(f"🎨 Phase 3: Generating {len(metadata['visual_scenes'])} Visual Scenes...")
                img_dir = os.path.join(self.orchestrator.output_dir, f"{file_id}_images")
                os.makedirs(img_dir, exist_ok=True)
                
                for i, scene in enumerate(metadata['visual_scenes'], 1):
                    self.log(f"🖌️ Painting scene {i} of {len(metadata['visual_scenes'])}...")
                    img_path = os.path.join(img_dir, f"scene_{i}.jpg")
                    
                    prompt = scene.get('prompt', 'A beautiful cinematic news background')
                    text = scene.get('text', '')
                    pos = scene.get('position', 'top')
                    
                    # Generate base image
                    self.orchestrator.style_transformer.transform_style(prompt, img_path)
                    
                    # Add Overlay
                    if text:
                        self.overlay_engine.add_text_overlay(img_path, text, position=pos)
                    
                    # Update Preview
                    self.after(0, lambda p=img_path: self.add_image_preview(p))

            self.log(f"✨ [Success] Production Complete: {file_id}")
            # Open output folder
            try:
                os.startfile(os.path.abspath(self.orchestrator.output_dir))
            except: pass

        except Exception as e:
            self.log(f"❌ Error: {str(e)}")
            import traceback
            traceback.print_exc()
        finally:
            self.is_generating = False
            self.after(0, lambda: self.gen_button.configure(state="normal", text="GENERATE MASTERPIECE"))

    def update_metadata(self, metadata):
        self.title_label.configure(text=metadata.get('thumbnail_title', 'Untitled Piece'))
        self.script_display.delete("1.0", "end")
        self.script_display.insert("1.0", f"[Emotion: {metadata.get('emotion_key', 'Unknown')}]\n\n{metadata.get('vocal_script', '')}")

    def add_image_preview(self, img_path):
        try:
            img = Image.open(img_path)
            # Resize for preview
            img.thumbnail((300, 300))
            ctk_img = ctk.CTkImage(light_image=img, dark_image=img, size=(300, 168)) # 16:9 ratio approx
            
            label = ctk.CTkLabel(self.image_frame, image=ctk_img, text="")
            label.pack(pady=10)
            self.image_labels.append(label)
        except Exception as e:
            self.log(f"⚠️ Preview failed: {str(e)}")

if __name__ == "__main__":
    app = JaesooGPUApp()
    app.mainloop()

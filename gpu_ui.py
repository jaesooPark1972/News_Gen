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

# 테마 설정 (Theme Setup)
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")  # 커스텀 컬러를 주로 사용하므로 기본 테마는 blue 설정

class JaesooGPUApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # 윈도우 기본 설정 (Window Config)
        self.title("JAESOO : VIRAL RESONANCE PRO")
        self.geometry("1400x900") # 레이아웃 확보를 위해 창 크기 확대
        
        # 윈도우 아이콘 설정 (Window Icon - Title bar)
        try:
            icon_path = os.path.join(os.path.dirname(__file__), "assets/logo.png")
            if os.path.exists(icon_path):
                # Windows에서는 .ico가 권장되나, Tkinter의 iconphoto를 통해 PNG 사용 가능
                img = Image.open(icon_path)
                photo = ctk.CTkImage(light_image=img, dark_image=img)
                self.after(200, lambda: self.iconphoto(False, photo._light_image))
        except Exception as e:
            print(f"⚠️ 아이콘 로드 실패: {e}")

        # 컬러 팔레트 설정 (Premium Palette)
        self.neon_teal = "#24f3ff"
        self.neon_pink = "#ff3b99"
        self.deep_bg = "#0f111a"
        self.glass_bg = "#1a1c29"

        # 핵심 엔진 초기화 (Core Engine Initialization)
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

        # 타이틀 및 브랜드 로고 (Title / Brand Logo)
        try:
            logo_img = Image.open(os.path.join(os.path.dirname(__file__), "assets/logo.png"))
            # 로고 크기 조정 (사이드바 너비에 맞춰 최적화)
            ctk_logo = ctk.CTkImage(light_image=logo_img, dark_image=logo_img, size=(220, 220))
            self.logo_label = ctk.CTkLabel(self.sidebar, image=ctk_logo, text="")
            self.logo_label.pack(pady=(30, 0))
        except Exception as e:
            # 이미지 로드 실패 시 텍스트로 폴백
            self.logo_label = ctk.CTkLabel(
                self.sidebar, 
                text="JAESOO\nRESONANCE", 
                font=ctk.CTkFont(size=24, weight="bold"),
                text_color=self.neon_teal
            )
            self.logo_label.pack(pady=(30, 10))
        
        self.sub_label = ctk.CTkLabel(
            self.sidebar, 
            text="AI 바이럴 쇼츠 자동화 (Viral Automation)", 
            font=ctk.CTkFont(size=12),
            text_color="gray"
        )
        self.sub_label.pack(pady=(0, 30))

        # 모드 선택 (Mode Selection)
        self.mode_var = ctk.StringVar(value="news")
        ctk.CTkLabel(self.sidebar, text="생성 모드 (Mode)", font=ctk.CTkFont(size=14, weight="bold")).pack(anchor="w", padx=20)
        
        modes = [
            ("뉴스 브리핑 (News Briefing)", "news"), 
            ("바이럴 쇼츠 (Viral Shorts)", "viral"), 
            ("감성 스토리 (Emotional Story)", "story"), 
            ("사이버펑크 정보 (Cyberpunk)", "cyber")
        ]
        for text, val in modes:
            rb = ctk.CTkRadioButton(
                self.sidebar, text=text, variable=self.mode_var, value=val,
                fg_color=self.neon_teal, hover_color=self.neon_pink
            )
            rb.pack(anchor="w", padx=30, pady=5)

        # API Key
        ctk.CTkLabel(self.sidebar, text="Gemini API Key (선택사항)", font=ctk.CTkFont(size=14, weight="bold")).pack(anchor="w", padx=20, pady=(20, 5))
        self.api_entry = ctk.CTkEntry(self.sidebar, placeholder_text="API 키를 입력하세요...", show="*", width=220)
        self.api_entry.pack(padx=20, pady=5)

        # Generate Button
        self.gen_button = ctk.CTkButton(
            self.sidebar, 
            text="마스터피스 생성 (GENERATE)", 
            command=self.start_generation,
            font=ctk.CTkFont(size=14, weight="bold"),
            fg_color="#1e3a8a",
            hover_color=self.neon_teal,
            height=45
        )
        self.gen_button.pack(side="bottom", fill="x", padx=20, pady=20)

    def _build_main_view(self):
        """중앙 메인 작업 영역 구축 (Main Content Area)"""
        self.main_content = ctk.CTkFrame(self, fg_color="transparent")
        self.main_content.pack(side="top", fill="both", expand=True, padx=20, pady=20)

        # 상단 입력 섹션 (Top: Input Area - 뉴스나 기사 붙여넣기)
        self.input_frame = ctk.CTkFrame(self.main_content, fg_color=self.glass_bg)
        self.input_frame.pack(fill="x", pady=(0, 20))
        
        ctk.CTkLabel(self.input_frame, text="기사 / 스크립트 입력 (Input)", font=ctk.CTkFont(size=16, weight="bold")).pack(anchor="w", padx=15, pady=10)
        self.text_input = ctk.CTkTextbox(self.input_frame, height=180, font=ctk.CTkFont(size=13))
        self.text_input.pack(fill="x", padx=15, pady=(0, 15))

        # 하단 결과 섹션 (Bottom: Results Area - 메타데이터와 이미지 미리보기)
        # 비율 조정: 텍스트 정보 창을 더 넓게 설정 (7:3 비율 지향)
        self.result_frame = ctk.CTkFrame(self.main_content, fg_color="transparent")
        self.result_frame.pack(fill="both", expand=True)

        # 결과 메타데이터 창 (Left: Metadata & Script Display)
        self.meta_frame = ctk.CTkFrame(self.result_frame, fg_color=self.glass_bg)
        self.meta_frame.pack(side="left", fill="both", expand=True, padx=(0, 10))
        
        self.title_label = ctk.CTkLabel(self.meta_frame, text="생성 준비 완료 (Ready to Amplify...)", font=ctk.CTkFont(size=18, weight="bold"), text_color=self.neon_teal)
        self.title_label.pack(pady=10, padx=15, anchor="w")
        
        # 감정 분석 및 생성된 스크립트 표시
        self.script_display = ctk.CTkTextbox(self.meta_frame, font=ctk.CTkFont(size=14, family="Malgun Gothic"), fg_color="#0a0a0f")
        self.script_display.pack(fill="both", expand=True, padx=15, pady=(0, 15))

        # 이미지 미리보기 창 (Right: Visual Scene Previews)
        # 세로 비율이 긴 쇼츠 이미지 특성을 고려하여 너비 조정
        self.image_frame = ctk.CTkScrollableFrame(self.result_frame, fg_color=self.glass_bg, width=420, label_text="생성된 장면 (Visual Scenes)")
        self.image_frame.pack(side="right", fill="both")
        self.image_labels = []

    def _build_console(self):
        # 콘솔 로그 (Console Log)
        self.console = ctk.CTkTextbox(self, height=120, fg_color="#050505", text_color="#00ff41", font=ctk.CTkFont(family="Consolas", size=11))
        self.console.pack(side="bottom", fill="x", padx=20, pady=(0, 20))
        self.log("🚀 시스템 초기화 및 GPU 연결 완료 (System Ready)")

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
        """생성된 이미지를 우측 리스트에 추가 (Showcase image in preview list)"""
        try:
            img = Image.open(img_path)
            # 미리보기 비율 최적화: 쇼츠 9:16 비율 강조를 위해 높이 증가
            # 실제 이미지는 9:16이므로 미리보기에서도 이를 명확히 보여줌
            preview_width = 320
            preview_height = int(preview_width * (16/9))
            
            ctk_img = ctk.CTkImage(light_image=img, dark_image=img, size=(preview_width, preview_height))
            
            label = ctk.CTkLabel(self.image_frame, image=ctk_img, text="")
            label.pack(pady=15, padx=10)
            self.image_labels.append(label)
            
            # 아래로 자동 스크롤
            self.image_frame._parent_canvas.yview_moveto(1.0)
        except Exception as e:
            self.log(f"⚠️ 미리보기 로드 실패 (Preview failed): {str(e)}")

if __name__ == "__main__":
    app = JaesooGPUApp()
    app.mainloop()

import os
import sys
import threading
import queue
import time
from datetime import datetime
from pathlib import Path
from PIL import Image, ImageTk
import customtkinter as ctk
from main import JaesooOrchestrator
from core.text_overlay import TextOverlayEngine

# 테마 설정 (Theme Setup)
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")  # 커스텀 컬러를 주로 사용하므로 기본 테마는 blue 설정

class JaesooGPUApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # 작업 표시줄 아이콘 강제 적용 (Force Taskbar Icon)
        try:
            import ctypes
            myappid = 'jaesoo.resonance.pro.1.0'
            ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(myappid)
        except:
            pass

        # 윈도우 기본 설정 (Window Config)
        self.title("JAESOO : VIRAL RESONANCE PRO")
        self.geometry("1400x900") # 레이아웃 확보를 위해 창 크기 확대
        
        # 윈도우 아이콘 설정 (Window Icon - Title bar)
        try:
            icon_path = os.path.join(os.path.dirname(__file__), "assets/logo.png")
            if os.path.exists(icon_path):
                # Windows에서는 .ico가 권장되나, Tkinter의 iconphoto를 통해 PNG 사용 가능
                img = Image.open(icon_path)
                self.icon_photo = ImageTk.PhotoImage(img)
                self.after(200, lambda: self.iconphoto(False, self.icon_photo))
        except Exception as e:
            print(f"⚠️ 아이콘 로드 실패: {e}")

        # 프리미엄 글래스모피어즘 컬러 팔레트 (Premium Glassmorphism Palette)
        self.neon_teal = "#24f3ff"   # 사이버 테알
        self.neon_pink = "#ff3b99"   # 프리미엄 핑크
        self.deep_bg = "#02040a"     # 심해 블랙 (Luxury Deep Background)
        self.glass_bg = "#0f172a"    # 글래스 베이스 색상
        self.glass_border = "#1e293b" # 미세한 유리 경계선
        self.accent_blue = "#38bdf8" # 강조 액센트
        
        self.configure(fg_color=self.deep_bg)

        # 핵심 엔진 초기화 (Core Engine Initialization)
        self.orchestrator = JaesooOrchestrator()
        self.overlay_engine = TextOverlayEngine()
        
        # UI State
        self.log_queue = queue.Queue()
        self.is_generating = False
        self.image_labels = []
        self.image_count = 0

        self._build_sidebar()
        self._build_main_view()
        self._build_console()
        
        # Start queue checker
        self.after(100, self.process_logs)

    def _build_sidebar(self):
        # 사이드바 (Sidebar with Neon Glow)
        self.sidebar = ctk.CTkFrame(
            self, 
            width=280, 
            corner_radius=0, 
            fg_color=self.glass_bg,
            border_width=1,
            border_color=self.neon_teal # 사이드바도 네온 테두리 적용
        )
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
            ("감성 스토리 (Emotional Story)", "story")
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
        self.gen_button.pack(side="bottom", fill="x", padx=20, pady=(10, 20))

        # 생성된 자산 목록 섹션 (Generated Assets Section with Neon accent)
        ctk.CTkLabel(self.sidebar, text="생성된 자산 (Generated Assets)", font=ctk.CTkFont(size=14, weight="bold"), text_color=self.neon_teal).pack(anchor="w", padx=20, pady=(20, 5))
        self.asset_frame = ctk.CTkScrollableFrame(
            self.sidebar, 
            height=250, 
            fg_color="#0a0a0f", 
            label_text="",
            border_width=1,
            border_color=self.neon_teal # 자산 리스트 테두리
        )
        self.asset_frame.pack(fill="both", expand=True, padx=15, pady=(0, 10))
        
        self.refresh_assets()

    def _build_main_view(self):
        """중앙 메인 작업 영역 구축 (Main Content Area)"""
        self.main_content = ctk.CTkFrame(self, fg_color="transparent")
        self.main_content.pack(side="top", fill="both", expand=True, padx=20, pady=20)

        # 상단 입력 섹션 (Top: High-Visibility Input Area)
        # 네온 테두리와 깊이감 있는 배경으로 시인성 극대화
        self.input_frame = ctk.CTkFrame(
            self.main_content, 
            fg_color=self.glass_bg,
            border_width=2,
            border_color=self.neon_teal # 강조를 위해 네온 테알 적용
        )
        self.input_frame.pack(fill="x", pady=(0, 20))
        
        # 아이콘과 함께 강조된 라벨
        self.input_label = ctk.CTkLabel(
            self.input_frame, 
            text="✨ 마스터피스의 원석을 입력하세요 (Input Article/Script)", 
            font=ctk.CTkFont(size=16, weight="bold"),
            text_color=self.neon_teal
        )
        self.input_label.pack(anchor="w", padx=15, pady=10)
        
        self.text_input = ctk.CTkTextbox(
            self.input_frame, 
            height=200, 
            font=ctk.CTkFont(size=14),
            fg_color="#050508", # 더 어두운 배경으로 텍스트 집중도 향상
            border_width=1,
            border_color="#2a2d3e",
            activate_scrollbars=True
        )
        self.text_input.pack(fill="x", padx=15, pady=(0, 15))
        
        # 입력 힌트 (Placeholder hint)
        self.text_input.insert("1.0", "여기에 기사 내용이나 동화 이야기를 붙여넣으세요...")
        self.text_input.bind("<FocusIn>", lambda e: self._clear_placeholder(e))

        # 하단 결과 섹션 (Bottom: Results Area - 메타데이터와 이미지 미리보기)
        # 비율 조정: 텍스트 정보 창을 더 넓게 설정 (7:3 비율 지향)
        self.result_frame = ctk.CTkFrame(self.main_content, fg_color="transparent")
        self.result_frame.pack(fill="both", expand=True)

        # 결과 메타데이터 창 (Left: Metadata & Script Display with Neon effect)
        self.meta_frame = ctk.CTkFrame(
            self.result_frame, 
            fg_color=self.glass_bg,
            border_width=1,
            border_color=self.neon_teal # 결과창도 네온 테두리
        )
        self.meta_frame.pack(side="left", fill="both", expand=True, padx=(0, 10))
        
        self.title_label = ctk.CTkLabel(self.meta_frame, text="생성 준비 완료 (Ready to Amplify...)", font=ctk.CTkFont(size=18, weight="bold"), text_color=self.neon_teal)
        self.title_label.pack(pady=10, padx=15, anchor="w")
        
        # 감정 분석 및 생성된 스크립트 표시
        self.script_display = ctk.CTkTextbox(
            self.meta_frame, 
            font=ctk.CTkFont(size=14, family="Malgun Gothic"), 
            fg_color="#0a0a0f",
            border_width=1,
            border_color="#2a2d3e"
        )
        self.script_display.pack(fill="both", expand=True, padx=15, pady=(0, 15))

        # 이미지 미리보기 창 (Right: Visual Scene Previews with Neon border)
        self.image_frame = ctk.CTkScrollableFrame(
            self.result_frame, 
            fg_color=self.glass_bg, 
            width=480, 
            label_text="생성된 장면 (Visual Scenes)",
            border_width=1,
            border_color=self.neon_teal # 이미지 창 네온 테두리
        )
        self.image_frame.pack(side="right", fill="both")
        
        # 그리드 초기화 (Grid layout setup)
        self.image_frame.grid_columnconfigure(0, weight=1)
        self.image_frame.grid_columnconfigure(1, weight=1)

    def _build_console(self):
        # 콘솔 로그 (Console Log with Neon accent)
        self.console = ctk.CTkTextbox(
            self, 
            height=120, 
            fg_color="#000000", 
            text_color="#00ff41", 
            font=ctk.CTkFont(family="Consolas", size=11),
            border_width=1,
            border_color=self.neon_teal # 콘솔도 네온 테두리 추가
        )
        self.console.pack(side="bottom", fill="x", padx=20, pady=(0, 20))
        self.log("🚀 시스템 초기화 및 GPU 연결 완료 (System Ready)")

    def _clear_placeholder(self, event):
        """입력란 클릭 시 힌트 텍스트 제거 (Clear hint on focus)"""
        current_text = self.text_input.get("1.0", "end-1c")
        if "여기에 기사 내용이나 동화 이야기를 붙여넣으세요..." in current_text:
            self.text_input.delete("1.0", "end")

    def log(self, message):
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.log_queue.put(f"[{timestamp}] {message}\n")

    def refresh_assets(self):
        """출력 폴더를 스캔하여 자산 목록 업데이트 (Refresh the list of generated assets)"""
        # 기존 자산 목록 초기화
        for widget in self.asset_frame.winfo_children():
            widget.destroy()
        
        # 기존 이미지 미리보기 그리드 초기화
        for label in self.image_labels:
            label.destroy()
        self.image_labels = []
        self.image_count = 0

        out_dir = self.orchestrator.output_dir
        if not os.path.exists(out_dir):
            return

        # 최신 파일 순으로 정렬 (Sort by latest)
        items = []
        for entry in os.scandir(out_dir):
            if entry.is_file() and entry.name.endswith(".wav"):
                items.append((entry.name, "audio", entry.path, entry.stat().st_mtime))
            elif entry.is_dir() and not entry.name.startswith("."):
                items.append((entry.name, "folder", entry.path, entry.stat().st_mtime))
        
        items.sort(key=lambda x: x[3], reverse=True)

        for name, kind, path, _ in items:
            color = self.neon_teal if kind == "audio" else "#ffcc00"
            icon = "🎵 " if kind == "audio" else "📁 "
            
            btn = ctk.CTkButton(
                self.asset_frame,
                text=f"{icon}{name}",
                font=ctk.CTkFont(size=11),
                fg_color="transparent",
                text_color=color,
                anchor="w",
                hover_color="#2a2d3e",
                command=lambda p=path: self.open_asset(p)
            )
            btn.pack(fill="x", pady=2)

    def open_asset(self, path):
        """자산 열기 또는 오디오 재생 (Open folder or play audio)"""
        try:
            os.startfile(path)
            self.log(f"📂 자산 열기 (Opening): {os.path.basename(path)}")
        except Exception as e:
            self.log(f"⚠️ 열기 실패: {str(e)}")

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
            # 자산 목록 새로고침
            self.after(0, self.refresh_assets)
            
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
        """생성된 이미지를 우측 2열 그리드에 추가 (Add image to 2-column grid)"""
        try:
            img = Image.open(img_path)
            # 그리드 배치를 위해 너비 조정 (한 줄에 2장씩 보여줌)
            preview_width = 200
            preview_height = int(preview_width * (16/9))
            
            ctk_img = ctk.CTkImage(light_image=img, dark_image=img, size=(preview_width, preview_height))
            
            # 그리드 위치 계산 (0,0 / 0,1 / 1,0 / 1,1 ...)
            row = self.image_count // 2
            col = self.image_count % 2
            
            label = ctk.CTkLabel(self.image_frame, image=ctk_img, text=f"Scene {self.image_count + 1}", compound="top", font=ctk.CTkFont(size=10))
            label.grid(row=row, column=col, padx=5, pady=10, sticky="nsew")
            
            self.image_labels.append(label)
            self.image_count += 1
            
            # 아래로 자동 스크롤
            self.image_frame._parent_canvas.yview_moveto(1.0)
        except Exception as e:
            self.log(f"⚠️ 미리보기 로드 실패 (Preview failed): {str(e)}")

if __name__ == "__main__":
    app = JaesooGPUApp()
    app.mainloop()

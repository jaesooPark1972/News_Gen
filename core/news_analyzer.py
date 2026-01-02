import json
import os
import re
import PyPDF2
from docx import Document
from google import genai
from google.genai import types

class JaesooNewsAnalyzer:
    """
    Jaesoo Empathy Engine (v2.5): Multi-format parsing and Emotional Resonance mapping.
    Includes 'Nanobanana Pro' (Gemini 2.5/3.0) Premium API Integration.
    """
    
    def __init__(self, premium_config=None):
        self.premium_config = premium_config or {"enabled": False}
        if self.premium_config.get("enabled"):
            self.client = genai.Client(api_key=self.premium_config.get("api_key"))
        
        # 30-45s script targeting
        self.max_shorts_length = 400 
        self.emotion_profiles = {
            "EMPATHY": "따뜻하고 공감을 자아내는 파스텔 톤, 부드러운 빛",
            "URGENCY": "네온 포인트, 강렬한 대비, 현대적인 비비드 컬러",
            "HOPE": "밝고 희망찬 골든 아워 조명, 화사한 화이트 톤",
            "INFORMATIVE": "미니멀리즘, 깔끔한 스튜디오 배경, 신뢰감 있는 블루 톤"
        }

    def load_content(self, file_path: str) -> str:
        """Reads content from various file formats (.txt, .pdf, .docx)."""
        ext = os.path.splitext(file_path)[1].lower()
        print(f"🧬 [Loader] Detecting resonance pattern for {ext} format...")
        
        if ext == '.txt':
            with open(file_path, 'r', encoding='utf-8') as f:
                return f.read()
        elif ext == '.pdf':
            text = ""
            with open(file_path, 'rb') as f:
                reader = PyPDF2.PdfReader(f)
                for page in reader.pages:
                    text += page.extract_text()
            return text
        elif ext in ['.doc', '.docx']:
            doc = Document(file_path)
            return "\n".join([para.text for para in doc.paragraphs])
        return ""

    def analyze_with_empathy(self, raw_text: str, mode: str = 'news'):
        """
        Analyzes content using local engine or premium API.
        
        Args:
            raw_text: Input content (news article or fairy tale)
            mode: 'news' or 'fairytale'
        """
        if self.premium_config.get("enabled"):
            return self._analyze_via_nanobanana_pro(raw_text, mode=mode)
            
        print("🧬 [Empathy Engine] Extracting the heart of the news (Local Mode)...")
        
        clean_text = self._clean_text(raw_text)
        
        # 1. Emotional Profiling (Simplified Logic)
        # In a real scenario, this would use sentiment analysis
        emotion = "EMPATHY"
        if any(kw in clean_text for kw in ["속보", "주의", "경고"]):
            emotion = "URGENCY"
        elif any(kw in clean_text for kw in ["발견", "성공", "기부"]):
            emotion = "HOPE"

        profile = self.emotion_profiles[emotion]
        
        # 2. Structured Script Generation (30-45s targeted)
        script = f"[오프닝] {clean_text[:50]}...\n\n"
        script += f"[본론] {clean_text[50:self.max_shorts_length-50]}\n\n"
        script += f"[클로징] 오늘 소식 어떻게 생각하시나요? 댓글로 남겨주세요!"

        # 3. Modern Thumbnail Title & Visual Strategy (Provocative & Psychological)
        visual_prompt = (
            f"A cute Korean news anchor character, {profile}, "
            f"elegant Korean modern style, 9:16 aspect ratio, portrait, masterpiece quality."
        )
        # Apply Psychological Trigger to local mode as well
        thumbnail_title = f"충격! {clean_text[:10]}... 당장 확인하세요" 
        thumbnail_prompt = (
            f"A provocative YouTube thumbnail design, center-focused cute Korean girl looking shocked, "
            f"{profile}, trendy aesthetic, bold clean red-tinted typography, "
            f"9:16 aspect ratio, portrait, vibrant neon accents, high contrast, 8K resolution, attention-grabbing."
        )

        return {
            "vocal_script": script,
            "visual_prompt": visual_prompt,
            "thumbnail_title": thumbnail_title,
            "thumbnail_prompt": thumbnail_prompt,
            "emotion_key": emotion,
            "profile_desc": profile
        }

    def _analyze_via_nanobanana_pro(self, raw_text: str, mode: str = 'news'):
        """
        Premium Tier: Calls Nanobanana Pro (Gemini) for hyper-realistic analysis.
        Generates structured shorts script and 6 sequential visual prompts.
        
        Args:
            raw_text: Input content
            mode: 'news' or 'fairytale'
        """
        print(f"💎 [Premium] Activating Nanobanana Pro ({self.premium_config.get('model_version')})...")
        print(f"📚 [Mode] {mode.upper()} Shorts Generation")
        
        # Mode-dependent prompts
        if mode == 'fairytale':
            # Fairy Tale Mode
            script_prompt = f"""
            다음 동화를 바탕으로 3-5분 분량의 미드폼 쇼츠 대본을 작성해주세요.
            
            동화 내용:
            {raw_text}
            
            대본 전략:
            - 제목: 동화의 핵심 교훈이나 재미있는 포인트를 강조
            - 스토리: 기존 내용과 중복되지 않게, 실제 동화 내용을 요약하여 제공
            - 길이: 3-5분 분량 (기존보다 길게)
            - **중요**: 동화의 원산지 국가를 파악하여 "origin_country" 필드에 명시 (예: "한국", "일본", "독일", "프랑스", "영국" 등)
            - 반드시 JSON 형식으로만 응답:
            {{
              "title": "동화 제목 (예: 빨간 모자와 늑대의 진짜 이야기)",
              "hook": "후킹 멘트 (흥미를 끄는 첫 마디)",
              "body": "동화의 실제 내용을 요약한 본문 (3-5분 분량)",
              "closing": "마침 멘트와 교훈",
              "origin_country": "동화의 원산지 국가 (예: 한국, 일본, 독일, 프랑스, 영국, 러시아, 중국 등)"
            }}
            """
        else:
            # News Mode (기존)
            script_prompt = f"""
            다음 뉴스 기사를 바탕으로 시청자의 뇌를 자극하는 30-45초 분량의 쇼츠 대본을 작성해주세요.
            
            원본 기사:
            {raw_text}
            
            대본 전략 (심리학 적용):
            - 제목: '손실 회피', '호기심 간극', '충격적 사실' 등 심리적 트리거를 사용하여 클릭을 유도할 것
            - 후킹: 첫 3초 안에 시청자의 불안이나 욕망을 건드리는 강력한 멘트
            - 본문: 짧고 명확하게 핵심만 전달 (공감을 주는 화법)
            - 반드시 JSON 형식으로만 응답:
            {{
              "title": "자극적이고 심리학적인 제목 (예: 당장 멈추세요! 몰랐던 공복 커피의 실체)",
              "hook": "후킹 멘트 (시청자의 주의를 끄는 강력한 첫 마디)",
              "body": "본문 내용",
              "closing": "마침 멘트"
            }}
            """
        
        response = self.client.models.generate_content(
            model="gemini-2.5-flash",
            contents=script_prompt
        )
        
        script_data = self._parse_gemini_json(response.text)
        full_script = f"{script_data['title']}. {script_data['hook']} {script_data['body']} {script_data['closing']}"

        # Get origin country for costume selection (fairy tale mode only)
        origin_country = script_data.get('origin_country', '한국')
        
        # Country-specific costume mapping
        costume_map = {
            '한국': 'traditional Korean hanbok',
            '일본': 'traditional Japanese kimono',
            '중국': 'traditional Chinese hanfu',
            '독일': 'traditional German dirndl and lederhosen',
            '프랑스': 'traditional French provincial dress',
            '영국': 'traditional English medieval clothing',
            '러시아': 'traditional Russian sarafan',
            '이탈리아': 'traditional Italian Renaissance clothing',
            '스페인': 'traditional Spanish flamenco dress',
            '인도': 'traditional Indian sari',
        }
        
        # Get appropriate costume, default to generic traditional clothing
        costume_style = costume_map.get(origin_country, 'traditional cultural clothing')
        
        print(f"🌍 [Country] {origin_country} → Costume: {costume_style}")

        # 캐릭터 일관성(Consistent Character)을 위한 고정 외형 정의
        # 나이, 헤어스타일, 분위기를 고정하여 FaceID 효과 시뮬레이션
        character_base = "A specific cute Korean character with large expressive eyes, small nose, consistent facial features, light brown short bob hairstyle with bangs"
        # 모든 장면에 동일하게 적용될 시드 번호 (0~1000000)
        consistency_seed = 422424 

        # 2. Sequential Image Prompts (6 Scenarios) with Speech Bubbles
        visual_prompt_req = f"""
        다음 대본에 맞는 6개의 이미지 프롬프트와 각 이미지에 들어갈 짧은 한글 텍스트를 작성해주세요.
        대본: {full_script}
        원산지 국가: {origin_country}
        
        중요 지침:
        - 이미지 프롬프트: 영어로 작성, 귀여운 애니메이션 스타일
        - **캐릭터 의상**: 반드시 {costume_style}을 착용 (국가에 맞는 전통 의상 필수!)
        - 이미지 크기: 9:16 종횡비 (Vertical/Shorts format)
        - **말풍선 위치**: 반드시 **좌측 상단 또는 우측 상단 코너**에 배치 (캐릭터 얼굴을 가리지 않도록!)
        - **말풍선 안은 비워두세요 (NO TEXT INSIDE)** - 빈 말풍선만 그려주세요
        - 말풍선은 중간 크기로 (너무 크지 않게, 캐릭터를 가리지 않게)
        - 한글 텍스트: 각 씬의 핵심 메시지를 2-6글자로 요약 (예: "충격!", "진실은?", "대박")
        
        이미지 프롬프트 예시:
        "Cute character wearing {costume_style}, medium-sized colorful EMPTY speech bubble at TOP LEFT CORNER (no text inside, blank bubble), character face clearly visible in center, 9:16 vertical format, vibrant colors, anime style"
        
        JSON 형식으로 응답:
        {{
            "scenes": [
                {{
                    "prompt": "English image prompt: {character_base}, consistently wearing {costume_style}, seed: {consistency_seed}, EMPTY speech bubble at {{position}} (no text), anime style, 9:16 vertical",
                    "text": "한글 텍스트",
                    "color": "말풍선 색상",
                    "position": "top-left" or "top-right"
                }},
                ...
            ]
        }}
        """
        
        v_response = self.client.models.generate_content(
            model="gemini-2.5-flash",
            contents=visual_prompt_req
        )
        
        scenes_data = self._parse_gemini_json(v_response.text)

        return {
            "vocal_script": full_script,
            "script_structured": script_data,
            "visual_scenes": scenes_data['scenes'],  # List of {prompt, text, color}
            "thumbnail_title": script_data['title'],
            "thumbnail_prompt": f"High-end modern thumbnail for: {script_data['title']}, K-aesthetic, 9:16 aspect ratio.",
            "emotion_key": "VIRAL_CHRONICLE",
            "profile_desc": "JAESOO : VIRAL RESONANCE PRO"
        }

    def _parse_gemini_json(self, text):
        text = text.strip()
        if text.startswith("```json"):
            text = text[7:]
        if text.endswith("```"):
            text = text[:-3]
        return json.loads(text.strip())

    def _clean_text(self, text: str):
        text = re.sub(r'http\S+', '', text)
        text = re.sub(r'[^\w\s가-힣?.!]', '', text) # Keep Korean characters
        return text.strip()

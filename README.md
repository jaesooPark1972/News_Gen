
# 🧬 JAESOO : VIRAL RESONANCE PRO

**"AI 원석을 인간의 걸작으로 변환한다"**

Google Gemini 2.5 Flash + Nano Banana Pro 기반의 프리미엄 뉴스 쇼츠 자동 생성 시스템

---

## 📋 목차

- [개요](#개요)
- [주요 기능](#주요-기능)
- [시스템 요구사항](#시스템-요구사항)
- [설치 방법](#설치-방법)
- [사용 방법](#사용-방법)
- [API 키 설정](#api-키-설정)
- [생성된 파일 구조](#생성된-파일-구조)
- [기술 스택](#기술-스택)
- [트러블슈팅](#트러블슈팅)

---

## 🎯 개요

**"AI 원석을 인간의 걸작으로 변환한다."**

---

### ⚡ 하이브리드 가속 아키텍처 (Hybrid Acceleration)

본 시스템은 최첨단 **하이브리드 방식**으로 설계되어, 로컬 PC의 부담을 줄이면서도 압도적인 퀄리티를 보장합니다.

- **지능형 클라우드 고속 연산 (Cloud AI)**:
  - **텍스트 분석**: 구글 Gemini AI가 복잡한 기사 분석 및 감성 대본 생성을 담당합니다.
  - **이미지 생성**: 강력한 Cloud GPU 자원을 사용하여 고해상도 9:16 이미지를 초고속으로 렌더링합니다.
- **로컬 프리미엄 렌더링 (Local Processing)**:
  - **GPU UI**: 사용자 PC의 그래픽 자원을 활용하여 쾌적하고 부드러운 전용 인터페이스를 구동합니다.
  - **실시간 합성**: 생성된 이미지 위에 한글 오버레이, 말풍선 등을 얹는 최종 후처리를 로컬에서 수행합니다.
- **장점**: 고가의 그래픽카드가 없어도 인터넷 연결만 있다면 전문가급 쇼츠 영상을 무한히 제작할 수 있습니다.

## 🎯 프로젝트 개요

뉴스 기사 또는 동화를 **바이럴 쇼츠 영상**으로 자동 변환하는 AI 시스템입니다.

### 주요 기능

#### 📰 모드 1: 뉴스 쇼츠

- **길이**: 30-45초 짧은 영상
- **전략**: 심리학 기반 바이럴 전략
- **특징**: 충격적인 제목, 강력한 후킹, 빠른 전달
- **대상**: 뉴스, 이슈, 정보성 콘텐츠

#### 📚 모드 2: 동화 쇼츠

- **길이**: 3-5분 미드폼 영상
- **전략**: 스토리텔링 중심
- **특징**: 동화 내용 요약, 교훈 전달, 일관된 캐릭터
- **대상**: 전래동화, 외국동화, 교육 콘텐츠

### 핵심 기술

1. **텍스트 분석** (Gemini 2.5 Flash)
   - 모드별 맞춤 대본 생성
   - 심리학 기반 바이럴 전략 (뉴스 모드)
   - 스토리텔링 최적화 (동화 모드)

2. **음성 합성** (Nanobanana Pro TTS)
   - 고품질 한국어 음성
   - 자연스러운 억양과 감정 표현

3. **이미지 생성** (Nano Banana Pro - Gemini 3 Pro Image)
   - 9:16 세로 포맷 (쇼츠 최적화)
   - 말풍선 포함 애니메이션 스타일
   - 6개 씬 자동 생성
   - 9:16 세로 비율 (쇼츠 최적화)
   - 6개 씬 자동 생성
   - 실패 시 Gemini 2.5 Flash Image로 자동 폴백

    - 말풍선 내 정확한 한글 배치

4. **하이브리드 아키텍처 (Hybrid Architecture)**
   - **Cloud AI**: 고성능 Gemini AI 엔진이 텍스트 분석 및 이미지 생성 전용 연산 수행
   - **Local GPU/CPU**: 로컬 자원을 활용한 실시간 프리미엄 UI 렌더링 및 이미지 합성 처리
   - **Efficiency**: 저사양 PC에서도 클라우드 가속을 통해 고품질 마스터피스 생산 가능

### 4. 🖥️ 프리미엄 GPU 데스크탑 인터페이스

- **CustomTkinter** 기반의 고성능 GUI
- **Neon Teal & Pink** 프리미엄 다크 모드 테마 적용
- 실시간 콘솔 로그 및 생성 모니터링
- 최적화된 GPU 리소스 관리

---

## 💻 시스템 요구사항

- **OS**: Windows 10/11
- **Python**: 3.10 이상
- **RAM**: 최소 4GB (권장 8GB)
- **디스크**: 최소 1GB 여유 공간
- **인터넷**: Google Gemini API 접근 필요

---

## 🚀 설치 방법

### 1. 저장소 클론 또는 다운로드

```bash
git clone <repository-url>
cd news_generation
```

### 2. 가상환경 생성 및 활성화

```bash
python -m venv .venv
.venv\Scripts\activate
```

### 3. 필수 패키지 설치

```bash
pip install -r requirements.txt
```

### 4. 환경 변수 설정

`.env` 파일을 생성하고 Google Gemini API 키를 입력하세요:

```env
GEMINI_API_KEY=your_api_key_here
```

---

## 🎮 사용 방법

### 방법 1: 간편 실행 (권장)

```bash
.\start.bat
```

자동으로:

1. 의존성 확인
2. GPU 데스크탑 UI 실행

### 방법 2: 수동 실행

```bash
.venv\Scripts\python.exe gpu_ui.py
```

### 웹 인터페이스 사용법

1. **기사 입력**: 왼쪽 패널에 뉴스 기사 붙여넣기
2. **API 키 (선택)**: 개인 API 키 사용 시 입력
3. **생성 시작**: "Execute Synthesis" 버튼 클릭
4. **결과 확인**: 우측 모니터에서 실시간 진행 상황 확인
5. **파일 다운로드**: 생성 완료 후 `output_assets` 폴더 자동 오픈

---

## 🔑 API 키 설정

### Google Gemini API 키 발급

1. [Google AI Studio](https://aistudio.google.com) 접속
2. "Get API Key" 클릭
3. 새 API 키 생성
4. 복사한 키를 `.env` 파일에 저장

### API 키 우선순위

시스템은 다음 순서로 API 키를 찾습니다:

1. **웹 UI 입력** (최우선)
2. **`.env` 파일** (GEMINI_API_KEY)
3. **`config.json`** (폴백)

### API 키 검증

```bash
.venv\Scripts\python.exe verify_api.py
```

이 스크립트는:

- API 키 유효성 확인
- 사용 가능한 모델 목록 출력
- Gemini 2.5 Flash 테스트
- 이미지 생성 모델 확인

---

## 📁 생성된 파일 구조

```
output_assets/
├── web_0102_115612_vocal.wav              # 음성 파일
├── web_0102_115612_images/                # 이미지 폴더
│   ├── scene_1.jpg                        # 씬 1
│   ├── scene_2.jpg                        # 씬 2
│   ├── scene_3.jpg                        # 씬 3
│   ├── scene_4.jpg                        # 씬 4
│   ├── scene_5.jpg                        # 씬 5
│   └── scene_6.jpg                        # 씬 6
└── web_0102_115612_production_plan.txt    # 제작 계획서
```

### 파일 설명

- **`*_vocal.wav`**: 한국어 음성 나레이션 (고품질 WAV)
- **`*_images/scene_*.jpg`**: 9:16 비율 이미지 (6개 씬)
- **`*_production_plan.txt`**: 대본, 감정 키, 썸네일 전략 포함

---

## 🛠️ 기술 스택

### AI & ML

- **Google Gemini 2.5 Flash**: 텍스트 분석 및 대본 생성
- **Nano Banana Pro (Gemini 3 Pro Image)**: 고품질 이미지 생성
- **Nano Banana (Gemini 2.5 Flash Image)**: 폴백 이미지 생성
- **Nanobanana Pro TTS**: 한국어 음성 합성

### Backend & Desktop UI

- **CustomTkinter**: 프리미엄 데스크탑 GUI 프레임워크
- **Pillow**: 고성능 이미지 처리 및 텍스트 오버레이
- **Python 3.10+**: 코어 언어

### Libraries

- `google-genai`: Google Gemini API SDK
- `python-dotenv`: 환경 변수 관리
- `Pillow`: 이미지 처리
- `PyPDF2`, `python-docx`: 문서 파싱

---

## 🔧 트러블슈팅

### 1. 이미지 생성 실패 (404 NOT_FOUND)

**증상:**

```
404 NOT_FOUND. models/gemini-3-pro-image-preview is not found
```

**해결:**

- API 키가 이미지 생성 권한을 가지고 있는지 확인
- Google AI Studio에서 API 키 설정 확인
- 시스템이 자동으로 Nano Banana (2.5 Flash Image)로 폴백 시도

### 2. 서버가 자동 종료됨

**원인:** 60초 동안 브라우저 활동이 없음

**해결:**

- 브라우저를 열어두세요
- 자동 생성 중에는 브라우저를 닫지 마세요

### 3. Python 캐시 문제

**증상:** 코드 수정 후에도 이전 동작 반복

**해결:**

```bash
Remove-Item -Recurse -Force core\__pycache__
```

### 4. 패키지 설치 오류

**해결:**

```bash
.venv\Scripts\python.exe -m pip install --upgrade pip
pip install -r requirements.txt --force-reinstall
```

### 5. 포트 충돌 (8000번 포트 사용 중)

**해결:**

```bash
# 다른 포트 사용
uvicorn web_app:app --port 8001
```

---

## 📊 성능 최적화

### 권장 설정

- **동시 생성 제한**: 한 번에 하나의 기사만 처리
- **이미지 품질**: Nano Banana Pro 사용 시 약 800KB/이미지
- **생성 시간**:
  - 분석: ~5초
  - 음성: ~10초
  - 이미지 (6장): ~30-60초

---

## 🔐 보안 주의사항

1. **API 키 보호**
   - `.env` 파일을 `.gitignore`에 추가
   - API 키를 코드에 하드코딩하지 마세요
   - 공개 저장소에 업로드하지 마세요

2. **사용량 모니터링**
   - Google AI Studio에서 API 사용량 확인
   - 무료 티어 한도 주의

---

## 📝 라이선스

이 프로젝트는 개인 및 교육 목적으로 사용 가능합니다.

---

## 🙏 크레딧

- **Google Gemini API**: AI 분석 및 이미지 생성
- **Pretendard Font**: 프리미엄 한글 폰트
- **FastAPI**: 웹 프레임워크

---

## 📞 지원

문제가 발생하면:

1. [트러블슈팅](#트러블슈팅) 섹션 확인
2. `verify_api.py`로 API 키 테스트
3. 로그 파일 확인 (`logs/automation.log`)

---

**Made with ❤️ by Jaesoo**

*"Masterpiece crafted by Jaesoo"*

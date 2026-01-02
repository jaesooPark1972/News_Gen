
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

4. **한글 텍스트 오버레이**
   - Malgun Gothic Bold 폰트 (Windows 시스템 폰트)
   - 벡터 렌더링으로 깔끔한 표현
   - 말풍선 내 정확한 한글 배치

### 4. 🖥️ 프리미엄 웹 인터페이스

- **Pretendard Bold** 폰트 적용
- 한글 메뉴 및 설명
- 실시간 생성 모니터링
- 자동 셧다운 (60초 무활동 시)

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
2. 웹 서버 시작
3. 브라우저 자동 오픈 (`http://localhost:8000`)

### 방법 2: 수동 실행

```bash
.venv\Scripts\python.exe web_app.py
```

그리고 브라우저에서 `http://localhost:8000` 접속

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

### Backend

- **FastAPI**: 웹 서버 프레임워크
- **Uvicorn**: ASGI 서버
- **Python 3.10+**: 코어 언어

### Frontend

- **HTML5 + CSS3**: 웹 인터페이스
- **JavaScript (Vanilla)**: 클라이언트 로직
- **Pretendard Font**: 프리미엄 한글 폰트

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

# 📖 JAESOO : VIRAL RESONANCE PRO - 완전 사용 설명서

**"AI 원석을 인간의 걸작으로 변환한다."**

---

## ⚡ 하이브리드 가속 아키텍처 (Hybrid Acceleration)

본 시스템은 클라우드의 지능과 로컬의 성능을 결합한 최적의 하이브리드 구조로 설계되었습니다.

1. **Cloud AI Engine (지능형 고속 생성)**:
    * **텍스트 분석**: 구글 Gemini AI가 기사 분석 및 대본 작성을 담당합니다.
    * **이미지 생성 (Nano Banana Pro)**: 강력한 클라우드 GPU 자원을 사용하여 고품질 9:16 쇼츠 이미지를 즉각 생성합니다.
2. **Local PC Rendering (로컬 하이브리드 처리)**:
    * **GPU UI 구동**: 사용자 PC의 GPU 자원을 활용하여 부드러운 전용 데스크탑 인터페이스를 제공합니다.
    * **실시간 레이어 합성**: 생성된 이미지 위에 한글 말풍선과 텍스트 오버레이를 얹는 작업은 로컬 PC에서 실시간으로 처리됩니다.

**💡 장점**: 고성능 그래픽카드가 없는 환경에서도 인터넷 연결만 있다면 최고 품질의 쇼츠 영상을 무한히 제작할 수 있습니다.

---

## 📑 목차

1. [시스템 개요](#시스템-개요)
2. [UI 용어 설명](#ui-용어-설명)
3. [설치 및 실행](#설치-및-실행)
4. [기본 사용법](#기본-사용법)
5. [고급 기능](#고급-기능)
6. [모드별 상세 가이드](#모드별-상세-가이드)
7. [문제 해결](#문제-해결)
8. [FAQ](#faq)

---

## 🎨 UI 용어 설명

### 메인 화면 구성

```
┌─────────────────────────────────────────┐
│  JAESOO                                 │  ← 로고/타이틀
│  VIRAL RESONANCE PRO                    │
├─────────────────────────────────────────┤
│  Neural Synthesis Studio                │  ← 서브타이틀
│  Nanobanana Pro Online                  │  ← 상태 표시
├─────────────────────────────────────────┤
│  ◆ Content Ingestion                    │  ← 입력 섹션 제목
│                                         │
│  [📰 뉴스 쇼츠] [📚 동화 쇼츠]          │  ← 모드 선택 버튼
│                                         │
│  ☑ 🎙️ 음성만 재생성                    │  ← 재생성 옵션
│  ☑ 🎨 이미지만 재생성                   │
│                                         │
│  ┌───────────────────────────────────┐ │
│  │ 여기에 내용을 입력하세요...        │ │  ← 텍스트 입력 영역
│  │                                   │ │
│  └───────────────────────────────────┘ │
│                                         │
│  [API Key Override]  [Execute Synthesis]│  ← 실행 버튼
│                      [🛑 Force Stop]    │  ← 강제 중지 버튼
├─────────────────────────────────────────┤
│  LIVE MONITOR                           │  ← 실시간 로그
│  > Initializing...                      │
│  > Mode: News Shorts                    │
└─────────────────────────────────────────┘
```

### 주요 UI 요소 설명

#### 1. **상단 헤더**

**JAESOO**

* 시스템 이름
* 클릭 시 페이지 새로고침

**VIRAL RESONANCE PRO**

* 제품 버전명
* "바이럴 공명 프로" 의미

**Nanobanana Pro Online**

* AI 엔진 상태 표시
* 🔵 파란색: 정상 작동
* 🔴 빨간색: 오프라인/오류

#### 2. **Content Ingestion (콘텐츠 입력)**

**의미**:

* "콘텐츠를 시스템에 주입한다"
* 원본 텍스트를 AI가 처리할 수 있도록 입력하는 단계

**구성 요소**:

* 모드 선택 버튼
* 재생성 옵션 체크박스
* 텍스트 입력 영역
* 실행 버튼

#### 3. **모드 선택 버튼**

**📰 뉴스 쇼츠**

* **뉴스**: News (뉴스, 이슈, 정보)
* **쇼츠**: Shorts (짧은 영상, 30-45초)
* 클릭 시 파란색으로 활성화

**📚 동화 쇼츠**

* **동화**: Fairy Tale (전래동화, 외국동화)
* **쇼츠**: Shorts (미드폼 영상, 3-5분)
* 클릭 시 파란색으로 활성화

#### 4. **재생성 옵션**

**🎙️ 음성만 재생성**

* **Regenerate Voice Only**
* 체크: 음성만 다시 생성
* 미체크: 음성 + 이미지 모두 생성

**🎨 이미지만 재생성**

* **Regenerate Images Only**
* 체크: 이미지만 다시 생성
* 미체크: 음성 + 이미지 모두 생성

**주의**: 두 옵션을 동시에 체크하면 안 됩니다!

#### 5. **텍스트 입력 영역**

**Placeholder (플레이스홀더)**:

* 뉴스 모드: "Enter article source here..."
* 동화 모드: "Enter fairy tale story here..."

**기능**:

* 여러 줄 입력 가능
* 복사/붙여넣기 지원
* 최대 길이 제한 없음

#### 6. **API Key Override (API 키 오버라이드)**

**의미**:

* **Override**: 기존 설정을 무시하고 새로운 값 사용
* 환경 변수 대신 임시로 API 키 사용

**사용법**:

* 비밀번호 입력 필드 (●●●●로 표시)
* 선택사항 (Optional)
* 입력하지 않으면 환경 변수 사용

#### 7. **Execute Synthesis (합성 실행)**

**의미**:

* **Execute**: 실행하다
* **Synthesis**: 합성, 종합
* "AI가 여러 요소를 합성하여 최종 결과물 생성"

**클릭 시**:

* 로딩 화면 표시
* 실시간 로그 시작
* Force Stop 버튼 활성화

#### 8. **🛑 Force Stop (강제 중지)**

**의미**:

* **Force**: 강제로
* **Stop**: 중지
* 생성 중인 작업을 즉시 중단

**표시 조건**:

* 생성 중일 때만 표시
* 대기 중일 때는 숨김

**클릭 시**:

* 즉시 작업 중단
* 부분 완성 파일 유지
* 버튼 자동 숨김

#### 9. **LIVE MONITOR (실시간 모니터)**

**의미**:

* **Live**: 실시간
* **Monitor**: 감시, 모니터링
* 현재 진행 상황을 실시간으로 표시

**로그 유형**:

**일반 로그** (흰색):

```
> Initializing Resonance Engine...
```

**정보 로그** (파란색):

```
> Mode: 📰 News Shorts
> Performing Semantic Extraction...
```

**성공 로그** (초록색):

```
> Vocal Synthesis: COMPLETE.
> Visual Rendering (6 Scenes): COMPLETE.
```

**경고 로그** (주황색):

```
⚠️ [Font] Download failed
```

**오류 로그** (빨간색):

```
❌ [Error] Invalid API key
```

### 전문 용어 해설

#### **Neural Synthesis (신경 합성)**

* **Neural**: 신경망, AI
* **Synthesis**: 합성
* AI가 여러 요소를 결합하여 새로운 콘텐츠 생성

#### **Resonance (공명)**

* **의미**: 울림, 반향
* **맥락**: 바이럴 콘텐츠가 사람들 사이에서 "울려 퍼진다"
* 감정적 공감과 확산을 의미

#### **Semantic Extraction (의미 추출)**

* **Semantic**: 의미론적
* **Extraction**: 추출
* 텍스트에서 핵심 의미와 감정을 추출하는 과정

#### **Vocal Synthesis (음성 합성)**

* **Vocal**: 음성
* **Synthesis**: 합성
* AI가 텍스트를 음성으로 변환 (TTS)

#### **Visual Rendering (시각 렌더링)**

* **Visual**: 시각적
* **Rendering**: 렌더링, 그리기
* AI가 이미지를 생성하는 과정

#### **Nanobanana Pro**

* Google Gemini의 내부 코드명
* **Nano**: 작고 빠른
* **Banana**: 프로젝트 코드명
* **Pro**: 프로페셔널 버전

#### **9:16 Aspect Ratio (종횡비)**

* **Aspect Ratio**: 가로:세로 비율
* **9:16**: 세로가 가로보다 긴 비율
* YouTube Shorts, TikTok, Instagram Reels 표준

#### **Speech Bubble (말풍선)**

* 만화나 애니메이션에서 대사를 표시하는 풍선 모양
* 이미지에 텍스트를 시각적으로 표현

#### **Overlay (오버레이)**

* **의미**: 위에 덮어씌우다
* 이미지 위에 텍스트나 그래픽을 추가하는 기술

#### **Corner Placement (코너 배치)**

* **Corner**: 모서리, 구석
* **Placement**: 배치
* 말풍선을 좌측/우측 상단 모서리에 배치

### 상태 표시 아이콘

| 아이콘 | 의미 | 설명 |
|--------|------|------|
| 💎 | Premium | 프리미엄 기능 사용 중 |
| 🎙️ | Voice | 음성 관련 |
| 🎨 | Visual | 이미지 관련 |
| 🌍 | Country | 국가 정보 |
| ✅ | Success | 성공 |
| ⚠️ | Warning | 경고 |
| ❌ | Error | 오류 |
| 📥 | Download | 다운로드 |
| 🛑 | Stop | 중지 |
| ⏭️ | Skip | 건너뛰기 |

### 진행 단계 표시

```
1. 💎 [Mode] FAIRYTALE Shorts Generation
   → 모드 선택 완료

2. 💎 [Premium] Activating Nanobanana Pro...
   → AI 엔진 초기화

3. 📚 [Mode] FAIRYTALE Shorts Generation
   → 대본 생성 시작

4. 💎 [Premium] Activating Nanobanana Pro TTS...
   → 음성 합성 시작

5. 🎼 [Premium Vocal] Masterpiece WAV saved...
   → 음성 파일 저장 완료

6. 🌍 [Country] 한국 → Costume: traditional Korean hanbok
   → 국가 감지 및 의상 선택

7. 💎 [Premium] Activating Nano Banana Pro Engine...
   → 이미지 생성 엔진 시작

8. 🎨 [Visual Sync] Generating with Nano Banana Pro...
   → 이미지 생성 중

9. 🎼 [Masterpiece] Nano Banana Pro 9:16 Image saved...
   → 이미지 저장 완료

10. ✅ [Font] Loaded: malgunbd.ttf
    → 폰트 로드 성공

11. ✅ [Overlay] Single-line text added...
    → 텍스트 오버레이 완료
```

## 🎯 시스템 개요

### 무엇을 할 수 있나요?

JAESOO는 **텍스트 콘텐츠를 바이럴 쇼츠 영상**으로 자동 변환하는 AI 시스템입니다.

#### 지원하는 콘텐츠 유형

1. **📰 뉴스 쇼츠** (30-45초)
   * 뉴스 기사
   * 이슈/사건
   * 정보성 콘텐츠

2. **📚 동화 쇼츠** (3-5분)
   * 전래동화
   * 외국동화
   * 교육 콘텐츠

### 핵심 기능

* ✅ **AI 대본 생성**: 심리학 기반 바이럴 전략
* ✅ **음성 합성**: 자연스러운 한국어 TTS
* ✅ **이미지 생성**: 9:16 세로 포맷, 6개 씬
* ✅ **한글 오버레이**: 말풍선에 깔끔한 한글 텍스트
* ✅ **국가별 의상**: 동화 원산지에 맞는 전통 의상
* ✅ **선택적 재생성**: 음성/이미지만 다시 생성 가능

---

## 🚀 설치 및 실행

### 1단계: 필수 요구사항

#### 시스템 요구사항

* **OS**: Windows 10/11
* **Python**: 3.10 이상
* **RAM**: 최소 8GB (권장 16GB)
* **저장공간**: 최소 5GB

#### API 키 준비

Google Gemini API 키가 필요합니다.

1. [Google AI Studio](https://aistudio.google.com/app/apikey) 접속
2. "Create API Key" 클릭
3. API 키 복사

### 2단계: 환경 설정

#### API 키 설정

**방법 1: 환경 변수 (권장)**

```bash
# PowerShell
$env:GEMINI_API_KEY = "your-api-key-here"

# 또는 시스템 환경 변수에 영구 등록
setx GEMINI_API_KEY "your-api-key-here"
```

**방법 2: 웹 UI에서 입력**

* 실행 후 "Optional: User API Key Override" 필드에 입력

### 3단계: 실행

```bash
# 프로젝트 폴더로 이동
cd d:\Apps_Dev\news_generation

# 서버 시작
.\start.bat
```

#### 실행 성공 확인

```
==================================================================================
  🧬 JAESOO : VIRAL RESONANCE PRO (Shorts Factory)
  "Masterpiece crafted by Jaesoo"
==================================================================================

🏗️ [Phase 1] Checking dependencies...
🚀 [Launch] Starting Jaesoo Web Server...
🌍 Access at: http://localhost:8000
INFO:     Uvicorn running on http://0.0.0.0:8000
```

### 4단계: 브라우저 접속

1. 웹 브라우저 열기 (Chrome, Edge 권장)
2. 주소창에 입력: `http://localhost:8000`
3. JAESOO 웹 인터페이스 표시 확인

---

## 📱 기본 사용법

### Step 1: 모드 선택

화면 상단의 모드 선택 버튼 클릭:

* **📰 뉴스 쇼츠**: 짧고 자극적인 30-45초 영상
* **📚 동화 쇼츠**: 스토리텔링 중심 3-5분 영상

### Step 2: 콘텐츠 입력

#### 뉴스 모드 예시

```
제목: 충격! 인공지능이 인간의 일자리를 대체한다

본문: 최근 연구에 따르면 향후 10년 내에 AI가 전체 일자리의 
30%를 대체할 것으로 예상됩니다. 특히 반복적인 업무를 수행하는 
직종이 가장 큰 영향을 받을 것으로 보입니다...
```

#### 동화 모드 예시

```
제목: 빨간 모자

내용: 옛날 옛적에 빨간 모자를 쓴 소녀가 살았습니다. 
어느 날 할머니께 음식을 가져다 드리기 위해 숲을 지나가던 중 
늑대를 만나게 되는데...
```

### Step 3: 재생성 옵션 (선택사항)

**처음 생성하는 경우**: 체크박스를 비워두세요.

**재생성하는 경우**:

* ☑️ **🎙️ 음성만 재생성**: 이미지는 그대로, 음성만 다시 생성
* ☑️ **🎨 이미지만 재생성**: 음성은 그대로, 이미지만 다시 생성

### Step 4: 생성 시작

1. **"Execute Synthesis"** 버튼 클릭
2. 로딩 화면 표시
3. 실시간 로그 확인:

   ```
   > Initializing Resonance Engine...
   > Mode: 📰 News Shorts
   > Performing Semantic Extraction...
   > Vocal Synthesis: COMPLETE.
   > Visual Rendering (6 Scenes): COMPLETE.
   ```

### Step 5: 생성 중 제어

#### 강제 중지

* **🛑 Force Stop** 버튼 클릭
* 즉시 생성 중단
* 부분 완성된 파일은 유지됨

#### 예상 소요 시간

* **뉴스 쇼츠**: 약 2-3분
* **동화 쇼츠**: 약 3-5분

### Step 6: 결과 확인

#### 자동 폴더 열기

생성 완료 시 자동으로 `output_assets` 폴더가 열립니다.

#### 생성된 파일

```
output_assets/
├── web_0102_131251_vocal.wav    # 음성 파일
└── web_0102_131251_images/      # 이미지 폴더
    ├── scene_1.jpg              # 씬 1 (한글 오버레이 포함)
    ├── scene_2.jpg              # 씬 2
    ├── scene_3.jpg              # 씬 3
    ├── scene_4.jpg              # 씬 4
    ├── scene_5.jpg              # 씬 5
    └── scene_6.jpg              # 씬 6
```

---

## 🎓 고급 기능

### 1. 선택적 재생성

#### 사용 시나리오

**음성만 재생성**:

* 이미지는 마음에 드는데 음성이 어색할 때
* 다른 톤의 음성을 원할 때

**이미지만 재생성**:

* 음성은 완벽한데 이미지가 마음에 안 들 때
* 다른 스타일의 이미지를 원할 때

#### 사용 방법

1. 동일한 텍스트 입력
2. 원하는 옵션 체크
3. "Execute Synthesis" 클릭
4. 선택한 부분만 재생성됨

### 2. API 키 오버라이드

#### 언제 사용하나요?

* 여러 API 키를 번갈아 사용할 때
* 환경 변수 설정 없이 임시로 사용할 때

#### 사용 방법

1. "Optional: User API Key Override" 필드에 API 키 입력
2. 생성 시작
3. 해당 세션에만 적용됨

### 3. 국가별 의상 자동 선택

#### 지원 국가 (동화 모드)

| 국가 | 전통 의상 |
|------|----------|
| 🇰🇷 한국 | 한복 (Hanbok) |
| 🇯🇵 일본 | 기모노 (Kimono) |
| 🇨🇳 중국 | 한푸 (Hanfu) |
| 🇩🇪 독일 | 디른들 (Dirndl) |
| 🇫🇷 프랑스 | 전통 의상 |
| 🇬🇧 영국 | 중세 의상 |
| 🇷🇺 러시아 | 사라판 (Sarafan) |
| 🇮🇹 이탈리아 | 르네상스 의상 |
| 🇪🇸 스페인 | 플라멩코 드레스 |
| 🇮🇳 인도 | 사리 (Sari) |

#### 작동 방식

1. AI가 동화 내용에서 원산지 국가 파악
2. 자동으로 해당 국가 전통 의상 선택
3. 이미지 생성 시 의상 반영

#### 예시

```
입력: "신데렐라 이야기..."
→ AI 판단: 프랑스 동화
→ 의상: 프랑스 전통 의상
```

### 4. 말풍선 코너 배치

#### 왜 코너에 배치하나요?

* ✅ 캐릭터 얼굴을 가리지 않음
* ✅ 9:16 세로 화면 최적화
* ✅ 전문적인 레이아웃

#### 자동 위치 선택

AI가 각 씬마다 최적의 위치 선택:

* **좌측 상단** (`top-left`): 캐릭터가 오른쪽에 있을 때
* **우측 상단** (`top-right`): 캐릭터가 왼쪽에 있을 때

---

## 📚 모드별 상세 가이드

### 📰 뉴스 쇼츠 모드

#### 특징

* **길이**: 30-45초
* **전략**: 심리학 기반 바이럴 트리거
* **구조**: 제목 → 후킹 → 본문 → 클로징

#### 최적의 입력 형식

```
[제목]
충격적이거나 호기심을 자극하는 제목

[본문]
핵심 내용 3-5문장
- 사실 기반
- 구체적인 수치/데이터
- 명확한 결론
```

#### 생성되는 대본 구조

1. **제목** (5초): 시선을 끄는 자극적인 문구
2. **후킹** (10초): 호기심 유발
3. **본문** (20초): 핵심 정보 전달
4. **클로징** (5초): 마무리 멘트

#### 이미지 스타일

* 귀여운 애니메이션
* 한국인 캐릭터
* 감정 표현이 풍부한 표정
* 뉴스 관련 배경

#### 활용 예시

* 🔥 트렌드 이슈
* 💡 생활 팁
* 📊 통계/데이터
* ⚡ 속보 뉴스

### 📚 동화 쇼츠 모드

#### 특징

* **길이**: 3-5분
* **전략**: 스토리텔링 중심
* **구조**: 도입 → 전개 → 절정 → 결말

#### 최적의 입력 형식

```
[동화 제목]
예: 빨간 모자, 신데렐라, 흥부와 놀부

[내용]
동화의 전체 줄거리 또는 요약
- 시작 부분
- 중요한 사건들
- 결말
- 교훈 (선택사항)
```

#### 생성되는 대본 구조

1. **제목** (10초): 동화 소개
2. **후킹** (20초): 흥미로운 시작
3. **본문** (2-3분): 스토리 전개
4. **클로징** (20초): 교훈과 마무리

#### 이미지 스타일

* 동화책 일러스트 스타일
* 국가별 전통 의상
* 일관된 캐릭터 디자인
* 동화 분위기 배경

#### 활용 예시

* 📖 전래동화 (흥부와 놀부, 콩쥐팥쥐)
* 🌍 외국동화 (신데렐라, 백설공주)
* 🎓 교육 콘텐츠
* 👶 어린이 콘텐츠

---

## 🛠️ 문제 해결

### 자주 발생하는 문제

#### 1. 서버가 시작되지 않음

**증상**:

```
ModuleNotFoundError: No module named 'fastapi'
```

**해결**:

```bash
# 가상환경 활성화 확인
.\.venv\Scripts\activate

# 패키지 재설치
pip install -r requirements.txt
```

#### 2. API 키 오류

**증상**:

```
❌ [Error] Invalid API key
```

**해결**:

1. API 키 확인
2. 환경 변수 재설정:

   ```bash
   setx GEMINI_API_KEY "your-correct-api-key"
   ```

3. PowerShell 재시작
4. 서버 재시작

#### 3. 이미지 생성 실패

**증상**:

```
⚠️ [Visual] Failed to generate image
```

**해결**:

1. API 할당량 확인
2. 프롬프트 단순화
3. 재시도

#### 4. 한글 폰트 오류

**증상**:

```
⚠️ [Font] Download failed
⚠️ [Font] Will use Windows system font (Malgun Gothic) as fallback
```

**해결**:

* 자동으로 Windows 시스템 폰트(맑은 고딕)로 대체됨
* 정상 작동하므로 무시 가능

#### 5. 브라우저 자동 종료

**증상**:

```
🛑 [Auto-Shutdown] No active browser detected. Closing Jaesoo...
```

**해결**:

* 생성 중에는 **브라우저를 닫지 마세요**
* 브라우저를 다시 열고 `http://localhost:8000` 접속
* 서버 재시작

### 로그 해석

#### 정상 로그

```
💎 [Mode] FAIRYTALE Shorts Generation
💎 [Premium] Activating Nanobanana Pro (v1.0-pro)...
📚 [Mode] FAIRYTALE Shorts Generation
💎 [Premium] Activating Nanobanana Pro TTS (Voice: Kore)...
🎼 [Premium Vocal] Masterpiece WAV saved at output_assets\...
🌍 [Country] 한국 → Costume: traditional Korean hanbok
💎 [Premium] Activating Nano Banana Pro Engine...
🎨 [Visual Sync] Generating with Nano Banana Pro...
🎼 [Masterpiece] Nano Banana Pro 9:16 Image saved...
✅ [Font] Loaded: malgunbd.ttf (size: 192px)
✅ [Overlay] Single-line text added: '설녀 등장'
```

#### 오류 로그

```
❌ [Error] name 'current_orchestrator' is not defined
→ 서버 재시작 필요

❌ [Overlay] Failed to add text: [Errno 2] No such file or directory
→ 파일 경로 확인

Traceback (most recent call last):
→ 상세 오류 정보, 개발자에게 문의
```

---

## ❓ FAQ

### Q1: 생성된 콘텐츠의 저작권은 누구에게 있나요?

**A**: 생성된 콘텐츠는 사용자에게 있습니다. 단, Google Gemini API 이용 약관을 준수해야 합니다.

### Q2: 한 번에 여러 개를 생성할 수 있나요?

**A**: 현재는 한 번에 하나씩만 생성 가능합니다. 여러 개를 생성하려면 순차적으로 진행하세요.

### Q3: 생성된 파일은 어디에 저장되나요?

**A**: `output_assets` 폴더에 저장됩니다. 파일명은 `web_MMDD_HHMMSS` 형식입니다.

### Q4: 이미지 스타일을 변경할 수 있나요?

**A**: 현재는 고정된 애니메이션 스타일입니다. 향후 업데이트에서 스타일 선택 기능이 추가될 예정입니다.

### Q5: 음성의 성별을 선택할 수 있나요?

**A**: 현재는 기본 음성(Kore)만 지원합니다. 향후 업데이트에서 음성 선택 기능이 추가될 예정입니다.

### Q6: 영어 콘텐츠도 지원하나요?

**A**: 현재는 한국어만 지원합니다. 영어는 향후 업데이트 예정입니다.

### Q7: 생성 시간을 단축할 수 있나요?

**A**: 이미지 생성이 가장 오래 걸립니다. API 성능에 따라 달라지며, 사용자가 제어할 수 없습니다.

### Q8: 말풍선 위치를 수동으로 지정할 수 있나요?

**A**: 현재는 AI가 자동으로 최적 위치를 선택합니다. 수동 선택 기능은 향후 추가 예정입니다.

### Q9: 6개 씬이 아닌 다른 개수로 생성할 수 있나요?

**A**: 현재는 6개 고정입니다. 향후 업데이트에서 씬 개수 선택 기능이 추가될 예정입니다.

### Q10: 서버를 외부에서 접속할 수 있나요?

**A**: 기본 설정은 로컬(`localhost`)만 가능합니다. 외부 접속은 보안상 권장하지 않습니다.

---

## 📞 지원 및 문의

### 기술 지원

* **이슈 리포트**: GitHub Issues
* **이메일**: <support@jaesoo.ai> (예시)

### 업데이트 정보

* **버전**: v1.0.0
* **최종 업데이트**: 2026-01-02

---

## 🎉 마무리

JAESOO : VIRAL RESONANCE PRO를 사용해 주셔서 감사합니다!

**"AI 원석을 인간의 걸작으로 변환한다."**

즐거운 콘텐츠 제작 되세요! 🚀✨

# 📦 JAESOO : VIRAL RESONANCE PRO - 배포 가이드

## 🎯 압축 파일 생성 방법

### 1단계: 필요한 파일 확인

다음 파일과 폴더를 포함해야 합니다:

```
JAESOO_VIRAL_RESONANCE_PRO/
├── setup.bat                 # 자동 설치 스크립트
├── start.bat                 # 실행 스크립트
├── requirements.txt          # Python 패키지 목록
├── web_app.py               # 메인 애플리케이션
├── MANUAL.md                # 사용자 매뉴얼
├── README.md                # 프로젝트 설명
├── core/                    # 핵심 모듈
│   ├── __init__.py
│   ├── news_analyzer.py
│   ├── style_engine.py
│   ├── text_overlay.py
│   └── orchestrator.py
└── static/                  # 웹 UI
    └── index.html
```

### 2단계: 제외할 파일

다음 파일/폴더는 **제외**하세요:

```
❌ .venv/                    # 가상환경 (사용자가 직접 생성)
❌ output_assets/            # 생성된 파일 (사용자가 직접 생성)
❌ __pycache__/              # Python 캐시
❌ *.pyc                     # 컴파일된 Python 파일
❌ .git/                     # Git 저장소
❌ .env                      # 환경 변수 파일
```

### 3단계: 압축 파일 생성

#### Windows 기본 압축

1. 필요한 파일들을 선택
2. 마우스 우클릭 → "압축(Zip)" 선택
3. 파일명: `JAESOO_VIRAL_RESONANCE_PRO_v1.0.zip`

#### 7-Zip 사용 (권장)

```bash
7z a -tzip JAESOO_VIRAL_RESONANCE_PRO_v1.0.zip ^
  setup.bat start.bat requirements.txt web_app.py ^
  MANUAL.md README.md core/ static/
```

## 📋 사용자 설치 가이드 (압축 파일에 포함할 내용)

### INSTALL.txt 파일 생성

```txt
==================================================================================
  JAESOO : VIRAL RESONANCE PRO - 설치 가이드
  "압축 해제 후 바로 사용 가능"
==================================================================================

✅ 필수 요구사항
- Windows 10/11
- Python 3.10 이상 (https://www.python.org/downloads/)
- Google Gemini API 키 (https://aistudio.google.com/app/apikey)

📦 설치 방법 (3단계)

1️⃣ 압축 해제
   - 원하는 폴더에 압축 해제
   - 예: C:\JAESOO 또는 D:\Apps\JAESOO

2️⃣ 자동 설치 실행
   - setup.bat 더블클릭
   - 자동으로 모든 패키지 설치 (2-3분 소요)

3️⃣ 실행
   - start.bat 더블클릭
   - 브라우저에서 http://localhost:8000 접속

⚠️ 주의사항
- Python 설치 시 "Add Python to PATH" 체크 필수!
- API 키는 환경 변수 또는 웹 UI에서 입력

📖 자세한 사용법은 MANUAL.md 참조
==================================================================================
```

## 🚀 배포 체크리스트

### 배포 전 확인사항

- [ ] 모든 기능 테스트 완료
- [ ] 에러 없이 실행 확인
- [ ] MANUAL.md 최신 버전 확인
- [ ] README.md 업데이트
- [ ] setup.bat 테스트
- [ ] start.bat 테스트
- [ ] requirements.txt 확인
- [ ] 불필요한 파일 제거
- [ ] 버전 번호 확인

### 테스트 절차

1. **새 폴더에서 테스트**

   ```bash
   # 압축 파일을 새 폴더에 해제
   # setup.bat 실행
   # start.bat 실행
   # 모든 기능 테스트
   ```

2. **다른 PC에서 테스트**
   - 깨끗한 환경에서 설치 테스트
   - Python만 설치된 상태에서 확인

## 📝 버전 관리

### 버전 번호 규칙

- v1.0.0: 초기 릴리스
- v1.1.0: 기능 추가
- v1.0.1: 버그 수정

### 릴리스 노트 작성

각 버전마다 CHANGELOG.md 업데이트:

```markdown
# v1.0.0 (2026-01-02)

## ✨ 새로운 기능
- 듀얼 모드 (뉴스/동화)
- 국가별 의상 자동 선택
- 선택적 재생성
- 예상 시간 표시

## 🐛 버그 수정
- 파일 확장자 불일치 해결
- 텍스트 오버레이 오류 수정

## 📚 문서
- 완전한 사용자 매뉴얼
- UI 용어 설명
```

## 🌐 배포 채널

### GitHub Release

1. 태그 생성: `v1.0.0`
2. 릴리스 노트 작성
3. 압축 파일 업로드

### 직접 배포

- Google Drive
- Dropbox
- OneDrive

## 💡 사용자 지원

### FAQ 문서 준비

- 자주 묻는 질문
- 문제 해결 가이드
- 연락처 정보

### 업데이트 안내

- 새 버전 출시 시 공지
- 변경사항 안내
- 마이그레이션 가이드

---

**배포 준비 완료!** 🎉

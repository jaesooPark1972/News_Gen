# 📦 JAESOO : VIRAL RESONANCE PRO - EXE 빌드 가이드

## 🎯 개요

이 가이드는 JAESOO를 **독립 실행형 EXE 파일**과 **Windows 설치 프로그램**으로 빌드하는 방법을 설명합니다.

---

## 📋 필수 요구사항

### 1. 소프트웨어

- ✅ Python 3.10 이상
- ✅ PyInstaller (자동 설치됨)
- ✅ Inno Setup 6.x ([다운로드](https://jrsoftware.org/isdl.php))

### 2. 프로젝트 파일

- ✅ 모든 소스 코드
- ✅ `JAESOO.spec` (PyInstaller 설정)
- ✅ `installer.iss` (Inno Setup 스크립트)

---

## 🔨 1단계: EXE 파일 빌드

### 방법 1: 자동 빌드 (권장)

```bash
# build_exe.bat 실행
.\build_exe.bat
```

**진행 과정**:

1. 가상환경 활성화
2. PyInstaller 설치
3. 이전 빌드 정리
4. EXE 빌드 (5-10분 소요)
5. 추가 파일 복사

**결과물**: `dist\JAESOO.exe`

### 방법 2: 수동 빌드

```bash
# 1. 가상환경 활성화
.\.venv\Scripts\activate

# 2. PyInstaller 설치
pip install pyinstaller

# 3. 빌드
pyinstaller JAESOO.spec --clean

# 4. 추가 파일 복사
copy README.md dist\
copy MANUAL.md dist\
copy INSTALL.txt dist\
```

### 빌드 옵션 설명

**`JAESOO.spec` 주요 설정**:

```python
# 콘솔 창 표시 여부
console=True  # True: 로그 확인 가능, False: 콘솔 숨김

# UPX 압축 (파일 크기 감소)
upx=True  # True: 압축, False: 압축 안 함

# 아이콘
icon='assets/icon.ico'  # EXE 아이콘 파일
```

---

## 🎁 2단계: Windows 설치 프로그램 빌드

### 준비사항

1. **Inno Setup 설치**
   - [다운로드](https://jrsoftware.org/isdl.php)
   - 기본 설정으로 설치

2. **EXE 빌드 완료**
   - `dist\JAESOO.exe` 존재 확인

### 빌드 방법

#### 방법 1: GUI 사용

1. Inno Setup Compiler 실행
2. `File` → `Open` → `installer.iss` 선택
3. `Build` → `Compile` 클릭
4. 완료 대기 (1-2분)

#### 방법 2: 커맨드라인

```bash
# Inno Setup 컴파일러 경로 (기본 설치 경로)
"C:\Program Files (x86)\Inno Setup 6\ISCC.exe" installer.iss
```

### 결과물

```
installer_output\
└── JAESOO_Setup_v1.0.0.exe  # 최종 설치 프로그램
```

---

## 🎨 커스터마이징

### 아이콘 변경

1. **EXE 아이콘**
   - `assets\icon.ico` 파일 교체
   - 크기: 256x256 권장

2. **설치 프로그램 이미지**
   - `assets\installer_banner.bmp` (164x314)
   - `assets\installer_icon.bmp` (55x55)

### 버전 정보

**`installer.iss` 수정**:

```pascal
#define MyAppVersion "1.0.0"  ; 버전 번호 변경
```

### 기본 설치 경로

**학원용 (D: 드라이브 기본)**:

```pascal
DefaultDirName={sd}\JAESOO  ; {sd} = 시스템 드라이브 (보통 C:)
```

**특정 드라이브 강제**:

```pascal
DefaultDirName=D:\JAESOO  ; D: 드라이브 고정
```

**사용자 선택**:

```pascal
DisableDirPage=no  ; 경로 선택 페이지 표시
```

---

## ✅ 테스트

### EXE 테스트

```bash
# dist 폴더로 이동
cd dist

# 실행
JAESOO.exe
```

**확인사항**:

- ✅ 프로그램 정상 실행
- ✅ 웹 UI 접속 가능
- ✅ 모든 기능 작동
- ✅ 에러 없음

### 설치 프로그램 테스트

1. **가상 머신 또는 테스트 PC에서**:
   - 설치 프로그램 실행
   - 설치 과정 확인
   - 프로그램 실행 확인
   - 제거 테스트

2. **확인사항**:
   - ✅ 드라이브 선택 가능
   - ✅ Python 설치 확인 작동
   - ✅ API 키 입력 페이지 표시
   - ✅ 바로가기 생성
   - ✅ 제거 정상 작동

---

## 🐛 문제 해결

### PyInstaller 빌드 실패

**증상**: `ModuleNotFoundError`

**해결**:

```python
# JAESOO.spec의 hiddenimports에 추가
hiddenimports=[
    'missing_module_name',
]
```

### EXE 실행 시 오류

**증상**: "Failed to execute script"

**해결**:

1. 콘솔 모드로 빌드:

   ```python
   console=True  # JAESOO.spec
   ```

2. 에러 메시지 확인
3. 누락된 파일 확인

### 설치 프로그램 빌드 실패

**증상**: Inno Setup 컴파일 오류

**해결**:

1. `installer.iss` 경로 확인
2. 필수 파일 존재 확인:
   - `dist\JAESOO.exe`
   - `LICENSE.txt`
   - `INSTALL.txt`

---

## 📊 파일 크기 최적화

### UPX 압축 사용

```python
# JAESOO.spec
upx=True
upx_exclude=[]
```

**효과**: 약 30-50% 크기 감소

### 불필요한 모듈 제외

```python
# JAESOO.spec
excludes=[
    'tkinter',
    'matplotlib',
    'numpy',  # 사용하지 않는 경우
]
```

---

## 📦 최종 배포 패키지

### 구성

```
JAESOO_Release_v1.0.0/
├── JAESOO_Setup_v1.0.0.exe  # 설치 프로그램
├── README.txt               # 간단한 설명
└── MANUAL.pdf              # 사용자 매뉴얼 (선택)
```

### 체크리스트

- [ ] EXE 빌드 완료
- [ ] 설치 프로그램 빌드 완료
- [ ] 테스트 PC에서 검증
- [ ] 문서 최신화
- [ ] 버전 번호 확인
- [ ] 라이선스 파일 포함
- [ ] 바이러스 검사 완료

---

## 🎉 완료

이제 전문적인 Windows 설치 프로그램이 준비되었습니다!

**배포 방법**:

- GitHub Releases
- 웹사이트 다운로드
- USB/CD 배포
- 학원/기업 내부 배포

**JAESOO : VIRAL RESONANCE PRO - 프로페셔널 배포 완성!** 🚀

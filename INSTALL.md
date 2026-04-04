# 설치 및 실행 가이드

## 시스템 요구사항

- Python 3.6 이상
- macOS, Windows, Linux

## 설치 방법

### 1. 저장소 클론

```bash
git clone https://github.com/KANGSIK-SEO/inthebus.git
cd inthebus
```

### 2. 프로젝트 확인

```bash
ls -la
```

파일 구조:
- `main.py` - 메인 게임 파일
- `quiz.py` - Quiz 클래스
- `quiz_game.py` - QuizGame 클래스
- `config.py` - 설정 상수
- `utils.py` - 유틸리티 함수
- `state.json` - 게임 상태 저장 파일
- `README.md` - 프로젝트 문서

### 3. 게임 실행

```bash
python main.py
```

## 게임 플레이

1. 메뉴에서 "1"을 입력하여 게임 시작
2. 각 질문에 대해 1-4 사이의 번호 입력
3. 게임 완료 후 점수 확인
4. 점수는 자동으로 state.json에 저장됨

## 트러블슈팅

### Python 3이 설치되지 않은 경우

macOS (Homebrew):
```bash
brew install python@3
```

Windows:
https://www.python.org/downloads/ 에서 Python 3 다운로드

### 게임이 실행되지 않는 경우

1. Python 버전 확인:
```bash
python --version
```

2. 파일 권한 확인:
```bash
chmod +x main.py
```

## 추가 정보

- 더 많은 정보는 README.md 파일 참조
- 문제 해결: GitHub Issues 참조

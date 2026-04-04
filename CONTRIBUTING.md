# 프로젝트 기여 가이드

이 프로젝트에 기여하고 싶다면 이 가이드를 참고하세요.

## 코드 스타일

- PEP 8 준수
- 함수와 클래스에 docstring 추가
- 변수명은 명확하고 의미 있는 이름 사용

## 새로운 퀴즈 추가

1. `state.json` 파일을 열기
2. `quizzes` 배열에 새로운 퀴즈 객체 추가:

```json
{
  "question": "질문 내용",
  "choices": ["선택지1", "선택지2", "선택지3", "선택지4"],
  "answer": 0
}
```

3. 변경사항 테스트:
```bash
python main.py
```

## Git 워크플로우

1. 새 브랜치 생성:
```bash
git checkout -b feature/새로운-기능
```

2. 변경사항 커밋:
```bash
git commit -m "feat: 새로운 기능 설명"
```

3. 푸시:
```bash
git push origin feature/새로운-기능
```

4. Pull Request 생성

## 버그 리포트

- GitHub Issues에서 새로운 이슈 생성
- 상세한 설명과 재현 단계 포함

## 라이선스

이 프로젝트는 MIT 라이선스 하에 있습니다.

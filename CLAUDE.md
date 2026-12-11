# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 이 폴더는 무엇인가요

`vibe-coding` 연습 폴더 안에 있는 `alert` 프로젝트예요. `uv init`으로 막 만든 상태라서, 지금은 `main.py`에 인사말을 출력하는 `main()` 함수만 있어요. `README.md`는 비어 있어요.

상위 폴더(`vibe-coding`)와 달리 이 폴더는 **uv로 관리하는 프로젝트**예요. 의존성은 `pyproject.toml`과 `uv.lock`에 기록되고, 가상환경은 `.venv/`에 있어요.

## 실행 방법

```powershell
uv run main.py          # 프로그램 실행 (.venv를 자동으로 사용해요)
uv add <패키지이름>      # 새 패키지 추가 (pyproject.toml과 uv.lock이 함께 바뀌어요)
uv sync                 # uv.lock 기준으로 .venv를 다시 맞추기
```

`pip install`로 직접 설치하지 말고 `uv add`를 써요. 그래야 `pyproject.toml`과 `uv.lock`이 같이 바뀌어요.

빌드, 린트, 테스트 설정은 아직 없어요.

## 의존성

- 파이썬 3.15 이상 (`.python-version`, `requires-python`)
- `requests`: HTTP 요청을 보낼 때 사용
- `python-dotenv`: `.env` 파일에서 설정값(토큰, 주소 등)을 읽을 때 사용

`.env` 파일에는 `OPENWEATHER_API_KEY`가 들어 있어요. `.env`는 `.gitignore`에 들어 있어서 Git이 무시해요.

## 코드 작성 규칙

상위 폴더의 `CLAUDE.md` 규칙을 그대로 따라요: 쉬운 한국어 주석과 docstring, 짧은 함수, `if __name__ == "__main__":` 아래에서 `main()` 실행.

## 작업 규칙

- 사용자는 코딩 초보자예요. 설명은 쉬운 한국어로 해요.
- 코드에는 한국어 주석을 달아요.
- 파이썬 실행은 `uv run`을, 패키지 설치는 `uv add`를 사용해요.
- API 키 같은 비밀 정보는 절대 코드에 직접 쓰지 말고, `.env` 파일에서 읽어 와요(`python-dotenv` 사용).
- `.env` 파일의 내용은 읽거나 출력하지 않아요. 키는 사용자가 직접 넣어요.
- 커밋 메시지는 한국어로 써요.

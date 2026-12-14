# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 이 폴더는 무엇인가요

`vibe-coding` 연습 폴더 안에 있는 `alert` 프로젝트예요. 인터넷의 REST API를 불러서 날씨, 환율, 공휴일 정보를 받아 오는 연습을 해요. 상위 폴더처럼 파일 하나하나가 따로 실행되는 작은 프로그램이에요. `README.md`는 비어 있어요.

상위 폴더(`vibe-coding`)와 달리 이 폴더는 **uv로 관리하는 프로젝트**예요. 의존성은 `pyproject.toml`과 `uv.lock`에 기록되고, 가상환경은 `.venv/`에 있어요.

## 실행 방법

```powershell
uv run main.py          # 아침 알리미: 날씨·환율·다음 공휴일을 한 화면에 (날씨만 키 필요)
uv run weather.py       # 서울 현재 날씨 (API 키 필요)
uv run exchange.py      # 달러·유로·엔 환율
uv run holidays.py      # 2026년 한국 공휴일
uv run main_url.py      # 위 API 주소를 모두 보여 주고 하나씩 불러 보기
uv add <패키지이름>      # 새 패키지 추가 (pyproject.toml과 uv.lock이 함께 바뀌어요)
uv sync                 # uv.lock 기준으로 .venv를 다시 맞추기
```

`pip install`로 직접 설치하지 말고 `uv add`를 써요. 그래야 `pyproject.toml`과 `uv.lock`이 같이 바뀌어요.

빌드, 린트, 테스트 설정은 아직 없어요. 이 폴더의 파일들은 `input()`을 쓰지 않아서 그냥 실행해도 돼요. 대신 인터넷 연결이 필요해요.

## 파일별 메모

API를 부르는 파일은 모두 같은 모양이에요: 주소를 상수로 두고 → `requests.get(..., timeout=10)` → `raise_for_status()` → `.json()` → 출력 함수.

| 파일 | 사용하는 API | 키 |
|---|---|---|
| `weather.py` | OpenWeather `https://api.openweathermap.org/data/2.5/weather` (서울 위도·경도, `units=metric`, `lang=kr`) | `OPENWEATHER_API_KEY` |
| `exchange.py` | Frankfurter `https://api.frankfurter.dev/v2/rate/{통화}/KRW` | 필요 없음 |
| `holidays.py` | Nager.Date `https://date.nager.at/api/v3/PublicHolidays/{연도}/KR` | 필요 없음 |
| `main_url.py` | 위 세 API를 한곳에 모아서 호출 | 날씨만 필요 |

- `weather.py`: 도시 이름 검색 대신 좌표(위도·경도)를 써요. 키가 없거나 401 에러가 나면 안내 문구를 보여 줘요.
- `exchange.py`: 엔화는 100엔 기준으로 보여 줘요(`CURRENCIES`의 세 번째 값). 날짜는 `format_date`로 `2026년 12월 11일` 모양으로 바꿔요.
- `main_url.py`: `make_url`로 파라미터가 붙은 완성된 URL을 만들어 보여 줘요. 화면과 에러 메시지에서 API 키는 `hide_key`로 `***`로 가려요. 키가 없으면 날씨만 건너뛰어요. 새 API를 추가하려면 `get_api_list`에 항목을, `summarize`에 결과 요약을 추가해요.
- `holidays.py`: 직접 실행하면 서버가 보낸 JSON 원문도 보여 줘요(`show_raw=True`). `get_next_holiday`는 오늘을 포함해 가장 가까운 공휴일을 찾고, 올해에 남은 게 없으면 내년에서 찾아요.
- `main.py`: 아침 알리미예요. `weather.py`, `exchange.py`, `holidays.py`의 함수를 import해서 써요. 구역마다 `show_section`이 에러를 잡아서 하나가 실패해도 나머지는 나와요. 에러 글에는 API 키가 들어 있을 수 있어서 `describe_error`의 안내 문구만 보여 줘요. 마지막 [알림] 구역은 위에서 받은 날씨·환율(`found` 딕셔너리)을 다시 써요. 달러 환율이 `TARGET_USD_RATE`(없으면 1,350원) 이하이거나 날씨 설명에 "비"·"눈"이 있으면 알려 줘요.

## 의존성

- 파이썬 3.15 이상 (`.python-version`, `requires-python`)
- `requests`: HTTP 요청을 보낼 때 사용
- `python-dotenv`: `.env` 파일에서 설정값(토큰, 주소 등)을 읽을 때 사용

`.env` 파일에는 `OPENWEATHER_API_KEY`와 (선택) `TARGET_USD_RATE`를 넣어요. 어떤 값을 넣는지는 `.env.example`에 적혀 있어요. `.env`는 `.gitignore`에 들어 있어서 Git이 무시해요.

## 코드 작성 규칙

상위 폴더의 `CLAUDE.md` 규칙을 그대로 따라요: 쉬운 한국어 주석과 docstring, 짧은 함수, `if __name__ == "__main__":` 아래에서 `main()` 실행.

## 작업 규칙

- 사용자는 코딩 초보자예요. 설명은 쉬운 한국어로 해요.
- 코드에는 한국어 주석을 달아요.
- 파이썬 실행은 `uv run`을, 패키지 설치는 `uv add`를 사용해요.
- API 키 같은 비밀 정보는 절대 코드에 직접 쓰지 말고, `.env` 파일에서 읽어 와요(`python-dotenv` 사용). 화면에 URL이나 에러를 출력할 때도 키가 보이지 않게 가려요.
- `.env` 파일의 내용은 읽거나 출력하지 않아요. 키는 사용자가 직접 넣어요.
- 커밋 메시지는 한국어로 써요.

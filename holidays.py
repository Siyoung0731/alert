"""2026년 한국 공휴일을 인터넷에서 받아 와서 출력하는 프로그램이에요."""

from datetime import date

import requests

# 공휴일 정보를 알려 주는 주소의 앞부분이에요 (뒤에 연도와 나라 코드를 붙여요)
BASE_URL = "https://date.nager.at/api/v3/PublicHolidays"


def get_holidays(year=2026, show_raw=False):
    """인터넷에서 그 해의 한국(KR) 공휴일 목록을 받아 와요."""
    response = requests.get(f"{BASE_URL}/{year}/KR", timeout=10)
    # 요청이 실패하면 (예: 404, 500) 여기서 에러를 알려 줘요
    response.raise_for_status()
    # 바꾸기 전의 JSON 글자를 먼저 그대로 보여 줘요
    if show_raw:
        show_raw_json(response.text)
    # 받아 온 JSON 글자를 파이썬 리스트로 바꿔요
    return response.json()


def find_next_holiday(holidays, today):
    """오늘(포함) 이후의 공휴일 중 가장 가까운 것을 찾아요. 없으면 None이에요."""
    # 날짜가 "2026-12-25" 모양이라서 글자 순서대로 정렬하면 날짜 순서가 돼요
    for holiday in sorted(holidays, key=lambda item: item["date"]):
        if date.fromisoformat(holiday["date"]) >= today:
            return holiday
    return None


def get_next_holiday(today):
    """다음 공휴일을 받아 와요. 올해에 남은 게 없으면 내년에서 찾아요."""
    holiday = find_next_holiday(get_holidays(today.year), today)
    if holiday is None:
        holiday = find_next_holiday(get_holidays(today.year + 1), today)
    return holiday


def show_holidays(holidays):
    """공휴일의 날짜와 한국어 이름을 한 줄씩 출력해요."""
    print("2026년 한국 공휴일")
    print("-" * 25)
    for holiday in holidays:
        # date는 날짜, localName은 한국어 이름이에요
        print(holiday["date"], holiday["localName"])
    print("-" * 25)
    print(f"모두 {len(holidays)}개예요.")


def show_raw_json(text):
    """서버에서 응답한 JSON 문자열을 그대로 출력해요."""
    print("서버가 보낸 JSON 문자열")
    print("-" * 25)
    print(text)
    print("-" * 25)


def main():
    # 직접 실행할 때는 서버가 보낸 JSON 원문도 같이 보여 줘요
    holidays = get_holidays(show_raw=True)
    show_holidays(holidays)


if __name__ == "__main__":
    main()

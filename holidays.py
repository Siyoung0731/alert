"""2026년 한국 공휴일을 인터넷에서 받아 와서 출력하는 프로그램이에요."""

import requests

# 공휴일 정보를 알려 주는 주소예요 (2026년, 한국 = KR)
URL = "https://date.nager.at/api/v3/PublicHolidays/2026/KR"


def get_holidays():
    """인터넷에서 공휴일 목록을 받아 와요."""
    response = requests.get(URL, timeout=10)
    # 요청이 실패하면 (예: 404, 500) 여기서 에러를 알려 줘요
    response.raise_for_status()
    # 받아 온 JSON 글자를 파이썬 리스트로 바꿔요
    return response.json()


def show_holidays(holidays):
    """공휴일의 날짜와 한국어 이름을 한 줄씩 출력해요."""
    print("2026년 한국 공휴일")
    print("-" * 25)
    for holiday in holidays:
        # date는 날짜, localName은 한국어 이름이에요
        print(holiday["date"], holiday["localName"])
    print("-" * 25)
    print(f"모두 {len(holidays)}개예요.")


def main():
    holidays = get_holidays()
    show_holidays(holidays)


if __name__ == "__main__":
    main()

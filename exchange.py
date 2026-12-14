"""미국 달러, 유로, 일본 엔이 각각 몇 원인지 인터넷에서 받아 와서 출력하는 프로그램이에요.

환율 정보는 Frankfurter(https://frankfurter.dev)에서 받아 와요. API 키가 없어도 돼요.
"""

import requests

# 환율을 알려 주는 주소의 앞부분이에요 (v2가 지금 쓰는 버전이에요)
BASE_URL = "https://api.frankfurter.dev/v2/rate"

# 가져올 통화 목록이에요: (통화 코드, 한국어 이름, 몇 단위 기준으로 보여 줄지)
# 엔화는 우리나라에서 보통 100엔 기준으로 말하니까 100으로 했어요
CURRENCIES = [
    ("USD", "미국 달러", 1),
    ("EUR", "유로", 1),
    ("JPY", "일본 엔", 100),
]


def get_rate(code):
    """1 외화가 몇 원인지 받아 와요. 예: USD → 1달러가 몇 원인지."""
    # 예: https://api.frankfurter.dev/v2/rate/USD/KRW
    url = f"{BASE_URL}/{code}/KRW"
    response = requests.get(url, timeout=10)
    # 요청이 실패하면 (예: 404, 500) 여기서 에러를 알려 줘요
    response.raise_for_status()
    # 받아 온 JSON을 파이썬 딕셔너리로 바꿔요
    # 모양: {"date": "2026-12-11", "base": "USD", "quote": "KRW", "rate": 1400.5}
    return response.json()


def format_date(date_text):
    """'2026-12-11' 같은 글자를 '2026년 12월 11일'로 바꿔요."""
    year, month, day = date_text.split("-")
    # int()로 바꾸면 '05' 같은 앞의 0이 없어져서 '5월'이 돼요
    return f"{int(year)}년 {int(month)}월 {int(day)}일"


def show_rates():
    """통화마다 환율을 받아 와서 한 줄씩 출력해요."""
    print("오늘의 환율 (원화 기준)")
    print("-" * 35)
    show_rate_lines()
    print("-" * 35)
    print("출처: Frankfurter (https://frankfurter.dev)")


def show_rate_lines(found=None):
    """제목 없이 환율 줄만 출력해요. (main.py에서도 써요)

    found에 딕셔너리를 넣으면, 받아 온 환율을 거기에도 적어 둬요.
    예: found["USD"] = 1400.5
    """
    for code, name, unit in CURRENCIES:
        data = get_rate(code)
        if found is not None:
            found[code] = data["rate"]
        # 1엔 환율에 100을 곱하면 100엔 환율이 돼요
        won = data["rate"] * unit
        date = format_date(data["date"])
        # :,.2f 는 천 단위 쉼표를 넣고 소수점 둘째 자리까지 보여 줘요
        print(f"{unit} {code} ({name}) = {won:,.2f}원  [{date} 기준]")


def main():
    show_rates()


if __name__ == "__main__":
    main()

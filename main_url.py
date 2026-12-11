"""이 프로젝트에서 쓰는 REST API 주소(URL)를 모아서 보여 주고, 하나씩 불러 보는 프로그램이에요.

- 날씨: OpenWeather (API 키 필요)
- 환율: Frankfurter (API 키 필요 없음)
- 공휴일: Nager.Date (API 키 필요 없음)
"""

import os

import requests
from dotenv import load_dotenv

# 서울의 위도와 경도예요
SEOUL_LAT = 37.5665
SEOUL_LON = 126.9780


def get_api_key():
    """.env 파일에서 OpenWeather API 키를 읽어 와요. 없으면 빈 글자를 돌려줘요."""
    load_dotenv()
    return os.getenv("OPENWEATHER_API_KEY", "")


def make_url(base_url, params=None):
    """주소와 물음표 뒤에 붙는 값(params)을 합쳐서 완성된 URL을 만들어요.

    예: make_url("https://a.com/x", {"lat": 1}) → "https://a.com/x?lat=1"
    """
    request = requests.Request("GET", base_url, params=params)
    return request.prepare().url


def get_api_list(api_key):
    """호출할 API 목록을 만들어요. 항목마다 (이름, 완성된 URL)이에요."""
    weather_url = make_url(
        "https://api.openweathermap.org/data/2.5/weather",
        {
            "lat": SEOUL_LAT,
            "lon": SEOUL_LON,
            "appid": api_key,
            "units": "metric",  # 온도를 섭씨로 받아요
            "lang": "kr",  # 설명을 한국어로 받아요
        },
    )
    return [
        ("서울 날씨", weather_url),
        ("달러 환율", "https://api.frankfurter.dev/v2/rate/USD/KRW"),
        ("유로 환율", "https://api.frankfurter.dev/v2/rate/EUR/KRW"),
        ("엔화 환율", "https://api.frankfurter.dev/v2/rate/JPY/KRW"),
        ("2026년 공휴일", "https://date.nager.at/api/v3/PublicHolidays/2026/KR"),
    ]


def hide_key(url, api_key):
    """화면에 URL을 보여 줄 때 API 키 부분을 '***'로 가려요. (비밀 정보 보호)"""
    if api_key:
        return url.replace(api_key, "***")
    return url


def summarize(name, data):
    """받아 온 JSON에서 중요한 부분만 짧은 글로 만들어요."""
    if name == "서울 날씨":
        description = data["weather"][0]["description"]
        temp = data["main"]["temp"]
        return f"{description}, {temp}°C"
    if name == "2026년 공휴일":
        # 공휴일은 리스트로 오니까 개수를 세요
        return f"공휴일 {len(data)}개"
    # 나머지는 환율이에요
    return f"{data['rate']:,.2f}원 ({data['date']} 기준)"


def call_api(name, url, api_key):
    """URL 하나를 불러 보고 결과를 출력해요."""
    print(f"[{name}]")
    print(f"  URL : {hide_key(url, api_key)}")

    # 날씨는 키가 없으면 부를 수 없어서 건너뛰어요
    if name == "서울 날씨" and not api_key:
        print("  결과: 건너뜀 (.env에 OPENWEATHER_API_KEY가 없어요)")
        return

    try:
        response = requests.get(url, timeout=10)
        # 요청이 실패하면 (예: 401, 404, 500) 여기서 에러가 나요
        response.raise_for_status()
        data = response.json()
        print(f"  결과: {summarize(name, data)}")
    except requests.RequestException as error:
        # 에러 글에 키가 들어 있을 수 있어서 가려서 보여 줘요
        print(f"  결과: 실패 - {hide_key(str(error), api_key)}")


def main():
    api_key = get_api_key()
    print("REST API 호출 목록")
    print("=" * 40)
    for name, url in get_api_list(api_key):
        call_api(name, url, api_key)
        print()


if __name__ == "__main__":
    main()

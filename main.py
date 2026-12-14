"""날씨, 환율, 다음 공휴일을 한 화면에 보여 주는 아침 알리미예요."""

import os
from datetime import date

import requests
from dotenv import load_dotenv

# 다른 파일에 만들어 둔 함수를 가져와서 다시 써요
from exchange import format_date, show_rate_lines
from holidays import get_next_holiday
from weather import get_api_key, get_weather, show_weather_lines

# .env에 TARGET_USD_RATE가 없을 때 쓰는 기준 환율(원)이에요
DEFAULT_TARGET_USD_RATE = 1350


def show_weather_section(found):
    """[날씨] 구역의 내용을 출력해요.

    날씨 설명은 [알림]에서 다시 쓰려고 found에 적어 둬요.
    """
    api_key = get_api_key()
    if not api_key:
        print(".env 파일에 OPENWEATHER_API_KEY가 없어요.")
        return
    data = get_weather(api_key)
    show_weather_lines(data)
    found["weather"] = data["weather"][0]["description"]


def show_holiday_section(today):
    """[다음 공휴일] 구역의 내용을 출력해요."""
    holiday = get_next_holiday(today)
    if holiday is None:
        print("다음 공휴일 정보가 아직 없어요.")
        return

    holiday_date = date.fromisoformat(holiday["date"])
    # 날짜끼리 빼면 며칠 차이인지 알 수 있어요
    days_left = (holiday_date - today).days

    print(f"{holiday['localName']} - {format_date(holiday['date'])}")
    if days_left == 0:
        print("바로 오늘이에요!")
    else:
        print(f"{days_left}일 남았어요.")


def get_target_usd_rate():
    """.env에서 기준 환율을 읽어 와요. 없으면 1,350원이에요."""
    load_dotenv()
    text = os.getenv("TARGET_USD_RATE", "").strip()
    if not text:
        return DEFAULT_TARGET_USD_RATE

    try:
        # "1,350"처럼 쉼표를 넣어도 읽을 수 있게 쉼표를 지워요
        return float(text.replace(",", ""))
    except ValueError:
        print("TARGET_USD_RATE가 숫자가 아니라서 기본값을 써요.")
        return DEFAULT_TARGET_USD_RATE


def show_alert_section(found):
    """[알림] 구역의 내용을 출력해요."""
    target = get_target_usd_rate()
    alerts = []

    if "USD" in found and found["USD"] <= target:
        # :,g 는 천 단위 쉼표를 넣고, 필요 없는 .0은 빼 줘요
        alerts.append(
            f"달러 환율이 {target:,g}원 이하입니다. 환전하기 좋은 때입니다!"
        )

    description = found.get("weather", "")
    if "비" in description or "눈" in description:
        alerts.append("우산을 챙기세요!")

    for alert in alerts:
        print(alert)

    # 정보를 못 받았으면 '알림 없음'과 헷갈리지 않게 따로 알려 줘요
    if "USD" not in found:
        print("환율을 확인하지 못해서 환전 알림은 건너뛰었어요.")
    if "weather" not in found:
        print("날씨를 확인하지 못해서 우산 알림은 건너뛰었어요.")

    if not alerts and "USD" in found and "weather" in found:
        print("오늘은 알림이 없어요.")


def describe_error(error):
    """에러를 쉬운 말로 바꿔요.

    에러 글을 그대로 출력하면 API 키가 보일 수 있어서, 안내 문구만 돌려줘요.
    """
    if isinstance(error, requests.Timeout):
        return "서버의 응답이 너무 늦어요."
    if isinstance(error, requests.ConnectionError):
        return "인터넷 연결을 확인해 주세요."
    if isinstance(error, requests.HTTPError):
        return f"서버가 요청을 거절했어요. (상태 코드 {error.response.status_code})"
    return "받은 정보를 읽을 수 없어요."


def show_section(title, show_content):
    """구역 제목을 보여 주고 내용을 출력해요.

    여기서 에러를 잡기 때문에, 한 구역이 실패해도 다음 구역은 계속 나와요.
    """
    print()
    print(f"[{title}]")
    try:
        show_content()
    except (requests.RequestException, KeyError, IndexError, TypeError, ValueError) as error:
        print(f"정보를 가져오지 못했어요. {describe_error(error)}")


def main():
    today = date.today()
    print(f"=== 아침 알리미 ({format_date(today.isoformat())}) ===")

    # 받아 온 날씨와 환율을 적어 두는 곳이에요. [알림]에서 써요
    found = {}

    # lambda는 값을 넣어서 나중에 실행할 수 있게 감싸 줘요
    show_section("날씨", lambda: show_weather_section(found))
    show_section("환율", lambda: show_rate_lines(found))
    show_section("다음 공휴일", lambda: show_holiday_section(today))
    # 알림은 위에서 받은 정보를 쓰니까 맨 마지막에 보여 줘요
    show_section("알림", lambda: show_alert_section(found))


if __name__ == "__main__":
    main()

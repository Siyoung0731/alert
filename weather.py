"""서울의 현재 날씨를 OpenWeather에서 받아 와서 출력하는 프로그램이에요."""

import os

import requests
from dotenv import load_dotenv

# 현재 날씨를 알려 주는 주소예요
URL = "https://api.openweathermap.org/data/2.5/weather"

# 서울의 위도와 경도예요
# (도시 이름으로 찾는 방법은 더 이상 관리되지 않아서, 좌표를 써요)
SEOUL_LAT = 37.5665
SEOUL_LON = 126.9780


def get_api_key():
    """.env 파일에서 API 키를 읽어 와요. 없으면 None을 돌려줘요."""
    load_dotenv()
    return os.getenv("OPENWEATHER_API_KEY")


def get_weather(api_key):
    """인터넷에서 서울의 현재 날씨를 받아 와요."""
    params = {
        "lat": SEOUL_LAT,
        "lon": SEOUL_LON,
        "appid": api_key,
        "units": "metric",  # 온도를 섭씨로 받아요
        "lang": "kr",  # 날씨 설명을 한국어로 받아요
    }
    response = requests.get(URL, params=params, timeout=10)
    # 요청이 실패하면 (예: 401 잘못된 키) 여기서 에러를 알려 줘요
    response.raise_for_status()
    # 받아 온 JSON 글자를 파이썬 딕셔너리로 바꿔요
    return response.json()


def show_weather(data):
    """제목과 함께 날씨를 출력해요."""
    print("서울의 현재 날씨")
    print("-" * 25)
    show_weather_lines(data)


def show_weather_lines(data):
    """날씨 설명, 기온, 체감 온도, 습도를 출력해요. (main.py에서도 써요)"""
    description = data["weather"][0]["description"]
    temp = data["main"]["temp"]
    feels_like = data["main"]["feels_like"]
    humidity = data["main"]["humidity"]

    print(f"날씨: {description}")
    print(f"기온: {temp}°C")
    print(f"체감 온도: {feels_like}°C")
    print(f"습도: {humidity}%")


def main():
    api_key = get_api_key()
    # 키가 없으면 안내 문구를 보여 주고 끝내요
    if not api_key:
        print("API 키가 없어요.")
        print(".env 파일에 OPENWEATHER_API_KEY=내키 형태로 넣어 주세요.")
        return

    try:
        data = get_weather(api_key)
    except requests.HTTPError as error:
        # 401이면 키가 틀렸거나 아직 활성화되지 않은 거예요
        if error.response.status_code == 401:
            print("API 키가 올바르지 않아요.")
            print("키를 다시 확인하거나, 새 키라면 활성화될 때까지 기다려 주세요.")
        else:
            # 에러 글에는 API 키가 든 주소가 있어서, 상태 코드만 보여 줘요
            print(
                f"날씨를 받아 오지 못했어요. (상태 코드 {error.response.status_code})"
            )
        return
    except requests.RequestException:
        # 인터넷이 끊긴 경우예요. 에러 글에 키가 있을 수 있어서 출력하지 않아요
        print("날씨를 받아 오지 못했어요. 인터넷 연결을 확인해 주세요.")
        return

    show_weather(data)


if __name__ == "__main__":
    main()

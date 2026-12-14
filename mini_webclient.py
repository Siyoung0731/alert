"""아주 간단한 웹 클라이언트 예제예요.

http://localhost:8000 에 GET 요청을 보내고, 서버의 응답을 그대로 출력해요.
mini_webserver.py를 먼저 실행해 두어야 해요.
"""

import requests

# 요청을 보낼 서버 주소 (mini_webserver.py의 HOST, PORT와 같아야 해요)
URL = "http://localhost:8000"


def main():
    """서버에 GET 요청을 보내고 응답 내용을 그대로 출력해요."""
    try:
        # timeout=10은 10초 동안 대답이 없으면 그만 기다린다는 뜻이에요.
        response = requests.get(URL, timeout=10)
    except requests.exceptions.ConnectionError:
        # 서버가 꺼져 있으면 연결할 수 없어요.
        print("서버에 연결할 수 없어요. mini_webserver.py를 먼저 실행해 주세요.")
        return

    # 서버가 에러 상태 코드(404, 500 등)를 보내면 여기서 알려 줘요.
    response.raise_for_status()

    # response.text에는 서버가 보낸 본문 글자가 들어 있어요.
    print(response.text)


if __name__ == "__main__":
    main()

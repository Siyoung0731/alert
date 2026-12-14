"""아주 작은 웹 서버 예제예요.

브라우저에서 http://localhost:8000 에 접속하면
서버가 GET 요청을 받아서 간단한 문구로 대답해요.
파이썬에 기본으로 들어 있는 http.server 모듈만 사용해요.
"""

from http.server import BaseHTTPRequestHandler, HTTPServer

# 서버를 열 주소와 포트 번호
HOST = "localhost"
PORT = 8000

# 응답으로 보낼 문구
MESSAGE = "안녕하세요! 미니 웹 서버가 잘 동작하고 있어요."


class MiniHandler(BaseHTTPRequestHandler):
    """들어온 요청을 처리하는 클래스예요."""

    def do_GET(self):
        """GET 요청이 오면 자동으로 이 함수가 실행돼요."""
        # 보낼 문구를 바이트(bytes)로 바꿔요. 한글이 깨지지 않게 utf-8을 써요.
        body = MESSAGE.encode("utf-8")

        # 1) 상태 코드: 200은 "성공"이라는 뜻이에요.
        self.send_response(200)
        # 2) 헤더: 어떤 내용을 얼마나 보내는지 알려 줘요.
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        # 3) 본문: 실제 문구를 보내요.
        self.wfile.write(body)


def main():
    """서버를 만들고 계속 실행해요. Ctrl+C를 누르면 멈춰요."""
    server = HTTPServer((HOST, PORT), MiniHandler)
    print(f"서버 시작: http://{HOST}:{PORT}  (멈추려면 Ctrl+C)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n서버를 멈출게요.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()

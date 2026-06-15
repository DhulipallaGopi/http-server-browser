import socket
import threading

from http_parser import parse_http_request
from response import build_response
from static_handler import get_static_file

HOST = "127.0.0.1"
PORT = 9000


def handle_client(client_socket, client_address):
    try:
        print(f"[THREAD] Handling {client_address}")

        request = client_socket.recv(1024).decode()

        if not request:
            client_socket.close()
            return

        print("\n[RAW REQUEST]")
        print(request)

        # Parse request
        parsed_request = parse_http_request(request)
        path = parsed_request["path"]

        # Get file
        content, content_type = get_static_file(path)

        # Build response
        if content is None:
            response = build_response(404, "text/plain", "404 Page Not Found")
        else:
            response = build_response(200, content_type, content)

        client_socket.send(response.encode())

    except Exception as e:
        print(f"[ERROR] {e}")

    finally:
        client_socket.close()
        print(f"[CLOSED] {client_address}")


def start_server():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    server_socket.bind((HOST, PORT))
    server_socket.listen(5)

    print(f"[STARTED] Server running at http://{HOST}:{PORT}")

    while True:
        client_socket, client_address = server_socket.accept()

        # 🔥 CREATE NEW THREAD FOR EACH CLIENT
        thread = threading.Thread(
            target=handle_client,
            args=(client_socket, client_address)
        )

        thread.start()


if __name__ == "__main__":
    start_server()
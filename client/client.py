import socket

HOST = "127.0.0.1"
PORT = 9000


def send_request(path="/"):
    # create socket
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # connect to server
    client_socket.connect((HOST, PORT))

    # HTTP request
    request = f"GET {path} HTTP/1.1\r\nHost: {HOST}:{PORT}\r\n\r\n"

    client_socket.send(request.encode())

    # receive response
    response = client_socket.recv(1024).decode()

    print("\n===== SERVER RESPONSE =====\n")
    print(response)

    client_socket.close()


if __name__ == "__main__":
    while True:
        path = input("Enter path (/, /about, exit): ")

        if path == "exit":
            break

        send_request(path)
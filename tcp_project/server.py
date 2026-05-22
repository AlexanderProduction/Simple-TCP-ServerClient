import socket

HOST = "127.0.0.1"
PORT = 5000


def start_server() -> None:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
        server_socket.bind((HOST, PORT))
        server_socket.listen(5)

        print(f"[SERVER] Running on {HOST}:{PORT}")

        while True:
            client_socket, address = server_socket.accept()

            with client_socket:
                print(f"[CONNECT] {address}")

                while True:
                    data = client_socket.recv(1024)

                    if not data:
                        print(f"[DISCONNECT] {address}")
                        break

                    message = data.decode("utf-8")
                    print(f"[RECV] {address}: {message}")

                    response = f"Echo: {message}"
                    client_socket.sendall(response.encode("utf-8"))


if __name__ == "__main__":
    start_server()

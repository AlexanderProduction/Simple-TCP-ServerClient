import socket

HOST = "127.0.0.1"
PORT = 5000


def start_client() -> None:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
        client_socket.connect((HOST, PORT))
        print(f"[CLIENT] Connected to {HOST}:{PORT}")

        while True:
            message = input("Enter message (or 'exit'): ")

            if message.lower() == "exit":
                print("[CLIENT] Closing connection")
                break

            client_socket.sendall(message.encode("utf-8"))

            data = client_socket.recv(1024)
            print("[SERVER RESPONSE]", data.decode("utf-8"))


if __name__ == "__main__":
    start_client()

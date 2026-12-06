
import socket
import os
import struct

HOST = "0.0.0.0"
PORT = 5001
BUFFER_SIZE = 4096


def receive_exact(sock, size):
    data = b""

    while len(data) < size:
        chunk = sock.recv(size - len(data))

        if not chunk:
            raise ConnectionError("Connection lost")

        data += chunk

    return data


def start_server():
    os.makedirs("received_files", exist_ok=True)

    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen(1)

    print(f"Waiting for connection on port {PORT}...")

    conn, address = server.accept()

    try:
        print(f"Connected to {address}")

        name_length = struct.unpack(
            "!H", receive_exact(conn, 2)
        )[0]

        filename = receive_exact(
            conn, name_length
        ).decode("utf-8")

        filename = os.path.basename(filename)

        file_size = struct.unpack(
            "!Q", receive_exact(conn, 8)
        )[0]

        filepath = os.path.join(
            "received_files", filename
        )

        received = 0

        with open(filepath, "wb") as file:
            while received < file_size:
                chunk = conn.recv(
                    min(BUFFER_SIZE, file_size - received)
                )

                if not chunk:
                    raise ConnectionError("Transfer interrupted")

                file.write(chunk)
                received += len(chunk)

        print(f"File received: {filepath}")
        print(f"Size: {received} bytes")

    finally:
        conn.close()
        server.close()


if __name__ == "__main__":
    start_server()


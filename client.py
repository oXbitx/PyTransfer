
import socket
import os
import struct

SERVER_IP = "0.0.0.0"
PORT = 5001
BUFFER_SIZE = 4096

FILE_PATH = "example.pdf"


def send_file():
    if not os.path.isfile(FILE_PATH):
        print("File does not exist!")
        return

    filename = os.path.basename(FILE_PATH).encode("utf-8")
    file_size = os.path.getsize(FILE_PATH)

    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        client.connect((SERVER_IP, PORT))

        # Send filename length
        client.sendall(struct.pack("!H", len(filename)))

        # Send filename
        client.sendall(filename)

        # Send file size
        client.sendall(struct.pack("!Q", file_size))

        # Send file content
        with open(FILE_PATH, "rb") as file:
            while True:
                data = file.read(BUFFER_SIZE)

                if not data:
                    break

                client.sendall(data)

        print("File sent successfully!")

    finally:
        client.close()


if __name__ == "__main__":
    send_file()


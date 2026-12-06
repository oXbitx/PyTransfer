# Python File Transfer

A simple client-server file transfer application built with **Python 3** and **TCP sockets**.

This project allows two computers connected to the same network to transfer files directly between them.

## Project Structure

```text
file_transfer/
├── client.py
├── server.py
└── received_files/
```

## How It Works

The application uses a client-server architecture:

- **Server:** Runs on the receiving computer and waits for incoming connections.
- **Client:** Runs on the sending computer and sends a file to the server.

### Transfer Process

1. The server starts listening on port `5001`.
2. The client connects to the server using its IP address.
3. The client sends the filename.
4. The client sends the file size.
5. The client transfers the file data.
6. The server receives and saves the file inside `received_files/`.

## Requirements

- Python 3
- Two computers connected to the same network (for the basic setup).
- Network access to TCP port `5001`.

No external Python libraries are required.

## Usage

### 1. Clone the repository

```bash
git clone <repository-url>
cd file_transfer
```

### 2. Start the server

On the computer that will receive the file:

```bash
python3 server.py
```

The server will display:

```text
Waiting for connection on port 5001...
```

### 3. Configure the client

On the sending computer, edit `client.py`:

```python
SERVER_IP = "192.168.1.15"
PORT = 5001
FILE_PATH = "example.pdf"
```

Replace:

- `SERVER_IP` with the receiving computer's local IP address.
- `FILE_PATH` with the path to the file you want to transfer.

To find the receiving computer's IP address on Linux:

```bash
hostname -I
```

### 4. Send the file

Run the client:

```bash
python3 client.py
```

The received file will be saved inside:

```text
received_files/
```

## Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Main programming language |
| Socket | Network communication |
| TCP | Reliable data transmission |
| OS | File and directory management |
| Struct | Packing and unpacking binary data |

## What I Learned

Through this project, I practiced:

- Understanding client-server architecture.
- Working with TCP sockets.
- Establishing connections between computers.
- Sending and receiving data over a network.
- Reading and writing binary files.
- Handling file sizes and filenames.
- Understanding how data is transmitted through a network.

## Limitations

- Designed for trusted local networks.
- No authentication or encryption.
- Supports one client connection per server execution.
- Existing files with the same name may be overwritten.
- No graphical interface.

## Future Improvements

- Support multiple simultaneous clients.
- Add file transfer progress.
- Implement authentication.
- Add encryption.
- Allow transferring multiple files.
- Build a command-line interface for selecting files.

---

**Author:** 0xbit

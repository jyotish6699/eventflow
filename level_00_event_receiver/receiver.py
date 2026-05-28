import socket

from  event_parser import parse_event

HOST = "127.0.0.1"
PORT = 5000

def start_receiver():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    client.connect((HOST, PORT))

    print("[CONNECTED TO COMMSTACK]\n")

    while True:
        data = client.recv(1024)

        if not data:
            print("[CONNECTED CLOSED]")
            break

        raw_event = data.decode().strip()

        print("[RAW EVENT]")
        print(raw_event)

        parse_event(raw_event)

if __name__ == "__main__":
    start_receiver()
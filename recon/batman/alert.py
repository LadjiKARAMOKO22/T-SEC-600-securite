#!/usr/bin/env python3

import os
import socket
import time

HOST = "0.0.0.0"
PORT = 3000

def handle_client(conn, addr):
    print(f"[+] Incoming hotline call from {addr}")
    conn.send("🦇 Gotham Hotline: Identify yourself.\n$> ".encode("utf-8"))

    data = conn.recv(1024).strip().decode()

    if data == "G0th4mN33dsTh3B4t!":
        conn.send(b'Authorized signal. What is the emergency?\n$> ')
        alert_text = conn.recv(1024).strip().decode()
        os.system("bash -c 'echo %s > /opt/hotline/logs/report.txt'" % alert_text)
        conn.send(b"Alert received. Mobilizing Knightfall Protocol.\n")
        time.sleep(1)
        conn.send(b"Batmobile deployed.\n")
    else:
        conn.send(b"Unauthorized signal. Transmission terminated.\n")

    conn.close()

def main():
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.bind((HOST, PORT))
    s.listen(5)
    print(f"[+] Hotline active on {HOST}:{PORT}")

    while True:
        try:
            conn, addr = s.accept()
            handle_client(conn, addr)
        except:
            pass

if __name__ == "__main__":
    main()

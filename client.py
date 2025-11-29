#!/usr/bin/env python3
import socket, sys, time

if len(sys.argv) < 3:
    print("Usage: client.py <receiver-host> <INSTRUCTION...>")
    sys.exit(1)

host = sys.argv[1]
inst = " ".join(sys.argv[2:])
PORT = 9999
s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s.sendto(inst.encode(), (host, PORT))
print(f"Sent: {inst} -> {host}:{PORT}")

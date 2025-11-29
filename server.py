import socket, threading, sys, time

HOST = "0.0.0.0"
PORT = 9999
STORE = {}

def handle_line(line, addr):
    line = line.strip()
    print(f"[{time.strftime('%H:%M:%S')}] Received from {addr}: {line}")
    parts = line.split()
    if not parts:
        return
    cmd = parts[0].upper()
    try:
        if cmd == "ADD" and len(parts) == 2:
            v = int(parts[1]); res = 5 + v   # example: base 5 + arg
            print(f"EXECUTE: ADD {v} -> {res}")
        elif cmd == "MULT" and len(parts) == 2:
            v = int(parts[1]); res = 5 * v
            print(f"EXECUTE: MULT {v} -> {res}")
        elif cmd == "STORE" and len(parts) >= 3:
            key = parts[1]; val = " ".join(parts[2:])
            STORE[key] = val
            print(f"EXECUTE: STORE {key} = {val}")
        elif cmd == "READ" and len(parts) == 2:
            key = parts[1]
            val = STORE.get(key, "<nil>")
            print(f"EXECUTE: READ {key} -> {val}")
        else:
            print("UNKNOWN/INVALID INSTRUCTION")
    except Exception as e:
        print("ERROR executing instruction:", e)

def udp_server():
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.bind((HOST, PORT))
    print(f"Executor listening on UDP {HOST}:{PORT}")
    while True:
        data, addr = sock.recvfrom(4096)
        if not data:
            continue
        line = data.decode(errors="ignore")
        threading.Thread(target=handle_line, args=(line, addr)).start()

if __name__ == "__main__":
    udp_server()

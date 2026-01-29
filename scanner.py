import socket
import threading

def scan_port(target, port):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(2)
        s.connect((target, port))
        try:
            banner = s.recv(1024).decode().strip()
            print(f"[+] Port {port} is OPEN | Banner: {banner}")
        except:
            print(f"[+] Port {port} is OPEN | No banner")
        s.close()
    except:
        pass

def main():
    target = input("Enter target IP or domain: ")
    print(f"\nScanning target: {target}\n")

    threads = []

    for port in range(1, 1025):
        t = threading.Thread(target=scan_port, args=(target, port))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

if __name__ == "__main__":
    main()



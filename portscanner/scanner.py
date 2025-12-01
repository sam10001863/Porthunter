import socket
from concurrent.futures import ThreadPoolExecutor

class PortScanner:
    def __init__(self, target, ports, threads=300):
        self.target = target
        self.ports = ports
        self.threads = threads

    def banner_grab(self, port):
        try:
            sock = socket.socket()
            sock.settimeout(1)
            sock.connect((self.target, port))
            try:
                banner = sock.recv(1024).decode().strip()
                return banner if banner else "No banner"
            except:
                return "No banner"
        except:
            return None

    def scan(self, port):
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)
        try:
            sock.connect((self.target, port))
            banner = self.banner_grab(port)
            print(f"[OPEN] {port}  -> {banner}")
        except:
            pass
        finally:
            sock.close()

    def start(self):
        print(f"Scanning {self.target} ...")
        with ThreadPoolExecutor(max_workers=self.threads) as executor:
            for port in self.ports:
                executor.submit(self.scan, port)

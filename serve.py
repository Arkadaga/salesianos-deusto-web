"""Sirve el sitio en el primer puerto libre a partir de 8000."""
import http.server, socketserver, socket, sys
from pathlib import Path

os_dir = Path(__file__).parent
import os
os.chdir(os_dir)

def find_free_port(start=8000, end=9000):
    for p in range(start, end):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            try:
                s.bind(("127.0.0.1", p))
                return p
            except OSError:
                continue
    raise RuntimeError("No hay puerto libre en el rango.")

PORT = find_free_port()

class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, fmt, *args):
        sys.stderr.write(f"[{self.address_string()}] {fmt % args}\n")

with socketserver.TCPServer(("127.0.0.1", PORT), Quiet) as httpd:
    print(f"READY http://127.0.0.1:{PORT}/", flush=True)
    print(f"Home: http://127.0.0.1:{PORT}/index.html", flush=True)
    httpd.serve_forever()

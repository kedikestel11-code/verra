"""Verra yerel web sunucusu (/verra uzantisi)."""
from __future__ import annotations

import http.server
import os
import socketserver
import sys
from urllib.parse import urlparse

PORT = int(os.environ.get("PORT", "8080"))
DIRECTORY = os.path.dirname(os.path.abspath(__file__))
INDEX_FILE = os.path.join(DIRECTORY, "index.html")
BLOCKED_EXTENSIONS = (".py", ".md")


class ReusableThreadingTCPServer(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True


class VerraHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)

    def log_message(self, format, *args):  # noqa: A002
        sys.stderr.write(
            "%s - - [%s] %s\n"
            % (self.client_address[0], self.log_date_time_string(), format % args)
        )

    def _serve_index(self, send_body: bool = True):
        with open(INDEX_FILE, "rb") as f:
            body = f.read()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        if send_body:
            self.wfile.write(body)

    def _handle_request(self, send_body: bool):
        path = urlparse(self.path).path

        if path == "/":
            self.send_response(302)
            self.send_header("Location", "/verra")
            self.send_header("Content-Length", "0")
            self.end_headers()
            return

        if path in ("/verra", "/verra/"):
            self._serve_index(send_body=send_body)
            return

        parts = [p for p in path.split("/") if p]
        if any(p.startswith(".") for p in parts) or path.lower().endswith(BLOCKED_EXTENSIONS):
            self.send_error(404, "Bulunamadi")
            return

        if send_body:
            super().do_GET()
        else:
            super().do_HEAD()

    def do_GET(self):
        self._handle_request(send_body=True)

    def do_HEAD(self):
        self._handle_request(send_body=False)


def main():
    with ReusableThreadingTCPServer(("", PORT), VerraHandler) as httpd:
        print("=" * 48)
        print("Verra Web Sunucusu")
        print("=" * 48)
        print(f"Yerel adres: http://localhost:{PORT}/verra")
        print(f"Ag / tablet: http://<cihaz-ip-adresi>:{PORT}/verra")
        print("Durdurmak icin: Ctrl+C")
        print("=" * 48)
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nSunucu durduruldu.")


if __name__ == "__main__":
    main()

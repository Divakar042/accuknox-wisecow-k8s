#!/usr/bin/env python3
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import html
import subprocess

HOST = "0.0.0.0"
PORT = 4499

class WisecowHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        try:
            fortune = subprocess.check_output(["/usr/games/fortune"], text=True, stderr=subprocess.STDOUT).strip()
            cow = subprocess.check_output(["/usr/games/cowsay", fortune], text=True, stderr=subprocess.STDOUT)
            body = (
                "<!doctype html><html><head><meta charset='utf-8'>"
                "<meta name='viewport' content='width=device-width, initial-scale=1'>"
                "<title>Wisecow</title></head><body>"
                "<h1>Wisecow says...</h1><pre>"
                + html.escape(cow)
                + "</pre></body></html>"
            ).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Connection", "close")
            self.end_headers()
            self.wfile.write(body)
        except Exception as exc:
            body = ("Wisecow error: " + str(exc)).encode("utf-8")
            self.send_response(500)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

    def log_message(self, fmt, *args):
        print("%s - %s" % (self.address_string(), fmt % args), flush=True)

if __name__ == "__main__":
    print(f"Wisecow HTTP server listening on {HOST}:{PORT}", flush=True)
    ThreadingHTTPServer((HOST, PORT), WisecowHandler).serve_forever()

"""Serve the robot-bread picture (embedded, text-only repo) as a full page."""
import base64, os
from http.server import BaseHTTPRequestHandler, HTTPServer
from image_data import IMAGE_B64
IMAGE = base64.b64decode(IMAGE_B64)
PAGE = b"""<!doctype html><html><head><meta charset=utf-8>
<title>Friendly Robot Baking Bread</title>
<style>html,body{margin:0;height:100%;background:#fff8ec}
img{display:block;width:100vmin;height:100vmin;object-fit:contain;margin:auto}</style>
</head><body><img src="/robot-bread.jpg" alt="A tiny flour-dusted kitchen robot proudly holding a lopsided sourdough loaf"></body></html>"""
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path.startswith("/robot-bread.jpg"):
            data, kind = IMAGE, "image/jpeg"
        elif self.path in ("/", "/index.html", "/healthz"):
            data, kind = (b"ok" if self.path == "/healthz" else PAGE), "text/html; charset=utf-8"
        else:
            self.send_response(404); self.end_headers(); return
        self.send_response(200)
        self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)
    def log_message(self, *args):
        pass
if __name__ == "__main__":
    HTTPServer(("0.0.0.0", int(os.environ.get("PORT", "8000"))), Handler).serve_forever()

#!/usr/bin/env python3
"""Servidor da loja — serve arquivos estáticos + proxy pro checkout InfinitePay."""

import http.server
import json
import urllib.request
import os

PORT = 8080
CHECKOUT_API = "https://api.infinitepay.io/invoices/public/checkout/links"
ROOT = os.path.dirname(os.path.abspath(__file__))


class LojaHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=ROOT, **kwargs)

    def do_POST(self):
        if self.path == "/api/checkout":
            length = int(self.headers.get("Content-Length", 0))
            body = self.rfile.read(length)

            req = urllib.request.Request(
                CHECKOUT_API,
                data=body,
                headers={"Content-Type": "application/json"},
                method="POST",
            )

            try:
                with urllib.request.urlopen(req) as resp:
                    data = resp.read()
                    self.send_response(200)
                    self.send_header("Content-Type", "application/json")
                    self.end_headers()
                    self.wfile.write(data)
            except urllib.error.HTTPError as e:
                self.send_response(e.code)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                self.wfile.write(e.read())
        else:
            self.send_response(404)
            self.end_headers()


if __name__ == "__main__":
    server = http.server.HTTPServer(("", PORT), LojaHandler)
    print(f"🛒 Loja rodando em http://localhost:{PORT}")
    server.serve_forever()

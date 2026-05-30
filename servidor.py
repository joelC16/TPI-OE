"""
Servidor local simple para el Bot de Soporte IT.
Sirve la pagina web y guarda tickets nuevos en bd/tickets.csv
"""
import csv
import json
import os
from http.server import HTTPServer, SimpleHTTPRequestHandler
from urllib.parse import urlparse

ROOT = os.path.dirname(os.path.abspath(__file__))
TICKETS_PATH = os.path.join(ROOT, "bd", "tickets.csv")
PORT = 8000


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=ROOT, **kwargs)

    def do_POST(self):
        if urlparse(self.path).path != "/api/ticket":
            self.send_error(404)
            return

        length = int(self.headers.get("Content-Length", 0))
        data = json.loads(self.rfile.read(length).decode("utf-8"))

        with open(TICKETS_PATH, "a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow([
                data["id"],
                data["legajo"],
                data["nombre"],
                data["area"],
                data["categoria"],
                data["estado"],
                data["hora"],
            ])

        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.end_headers()
        self.wfile.write(b'{"ok": true}')


if __name__ == "__main__":
    print(f"Servidor en http://localhost:{PORT}")
    print("Abrí esa dirección en el navegador. Ctrl+C para detener.")
    HTTPServer(("", PORT), Handler).serve_forever()

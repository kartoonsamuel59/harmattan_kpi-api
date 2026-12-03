from http.server import BaseHTTPRequestHandler, HTTPServer
import json

KPIS = [
    {"cell": "cell_01", "availability": 99.5},
    {"cell": "cell_02", "availability": 98.7},
]

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/kpi":
            body = json.dumps(KPIS).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(body)
        else:
            self.send_response(404)
            self.end_headers()

print("KPI API listening on port 5000")
HTTPServer(("0.0.0.0", 5000), Handler).serve_forever()

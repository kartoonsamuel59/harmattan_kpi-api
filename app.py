from http.server import BaseHTTPRequestHandler, HTTPServer
import csv
import json

def load_kpis():
    kpis = []
    with open("kpi.csv", newline="") as f:
        for row in csv.DictReader(f):
            kpis.append({
                "cell": row["cell"],
                "availability": float(row["availability"]),
                "drop_rate": float(row["drop_rate"]),
            })
    return kpis

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/kpi":
            body = json.dumps(load_kpis()).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(body)
        else:
            self.send_response(404)
            self.end_headers()

print("KPI API listening on port 5000")
HTTPServer(("0.0.0.0", 5000), Handler).serve_forever()

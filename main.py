from http.server import BaseHTTPRequestHandler, HTTPServer

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/chao":
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"Chao desde ms-chao")
        else:
            self.send_response(404)
            self.end_headers()

if __name__ == "__main__":
    server = HTTPServer(("0.0.0.0", 8001), Handler)
    print("Servidor ms-chao ejecutandose en puerto 8001")
    server.serve_forever()
from http.server import BaseHTTPRequestHandler, HTTPServer


class ChaoHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/livez":
            body = b"ok"
        elif self.path == "/hola":
            body = b"hola pipeline"
        else:
            body = b"chao mundo http"
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    server = HTTPServer(("0.0.0.0", 8001), ChaoHandler)
    print("Servidor ms-chao escuchando en el puerto 8001")
    server.serve_forever()
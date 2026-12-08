from http.server import BaseHTTPRequestHandler, HTTPServer

class SimpleAPI(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.end_headers()
        self.wfile.write(b'{"status": "ok", "message": "Hello from Backend API!"}')

if __name__ == '__main__':
    HTTPServer(('0.0.0.0', 5000), SimpleAPI).serve_forever()

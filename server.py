import json, os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
PAGE = Path(__file__).with_name('index.html').read_bytes()
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        path = self.path.split('?',1)[0]
        if path in ('/', '/index.html'):
            body, content_type, status = PAGE, 'text/html; charset=utf-8', 200
        elif path == '/health':
            body, content_type, status = json.dumps({'status':'ok','version':'0.2','mode':'educational','fds_connected':False}).encode(), 'application/json', 200
        else:
            body, content_type, status = b'Not found', 'text/plain', 404
        self.send_response(status)
        self.send_header('Content-Type', content_type)
        self.send_header('Content-Length', str(len(body)))
        self.send_header('X-Content-Type-Options','nosniff')
        self.send_header('Cache-Control','no-store')
        self.end_headers(); self.wfile.write(body)
if __name__ == '__main__':
    ThreadingHTTPServer(('0.0.0.0', int(os.environ.get('PORT','8080'))), Handler).serve_forever()

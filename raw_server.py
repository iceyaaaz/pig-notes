import json
from http.server import BaseHTTPRequestHandler,HTTPServer

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        print(self.requestline)
        print(self.headers)
        
        # body = json.dumps({'msg':'hello python'}).encode()
        # self.send_response(200)

        if self.path == '/hello':
            status = 200
            data = {'msg': 'hello python'}
        else:
            status = 404
            data = {'error': 'not found'}

        body = json.dumps(data).encode()
        self.send_response(status)
        self.end_headers()
        self.wfile.write(body)

HTTPServer(('127.0.0.1',8000),Handler).serve_forever()

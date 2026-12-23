from http.server import BaseHTTPRequestHandler, HTTPServer
import os

class H(BaseHTTPRequestHandler):
    def do_GET(self):
        body = ("MAXLAYER TEST OK | host=" + str(self.headers.get('Host','')) + " | path=" + self.path).encode()
        self.send_response(200)
        self.send_header('Content-Type','text/plain')
        self.send_header('Content-Length',str(len(body)))
        self.end_headers()
        self.wfile.write(body)
    def log_message(self,*a): pass

HTTPServer(('0.0.0.0', int(os.environ.get('PORT',3000))), H).serve_forever()

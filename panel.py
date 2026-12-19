"""Local, per-session dashboard. Credentials never leave the native settings window."""
import json,secrets,threading,webbrowser
from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer

class Panel:
    def __init__(self,submit):
        self.snapshot={}
        self.token=secrets.token_urlsafe(32)
        page=Path(__file__).with_name('panel.html').read_bytes()
        outer=self
        class Handler(BaseHTTPRequestHandler):
            def log_message(self,*args):pass
            def reply(self,body,mime='application/json'):
                self.send_response(200)
                self.send_header('Content-Type',mime+'; charset=utf-8')
                self.send_header('Cache-Control','no-store')
                self.send_header('Referrer-Policy','no-referrer')
                self.send_header('Content-Security-Policy',"default-src 'none'; connect-src 'self'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; frame-ancestors 'none'; base-uri 'none'")
                self.end_headers()
                self.wfile.write(body)
            def do_GET(self):
                if self.path!='/' or self.headers.get('Host')!=outer.host:return self.send_error(404)
                self.reply(page,'text/html')
            def do_POST(self):
                if self.headers.get('Host')!=outer.host or self.headers.get('Origin')!='http://'+outer.host or not secrets.compare_digest(self.headers.get('X-Zeno','').encode(),outer.token.encode()):return self.send_error(403)
                try:
                    n=int(self.headers.get('Content-Length','0'))
                    if not 0<n<=6000:raise ValueError()
                    op,val=json.loads(self.rfile.read(n))
                    if not isinstance(val,str) or len(val)>800:raise ValueError()
                    if op=='state':return self.reply(json.dumps(outer.snapshot).encode())
                    if op not in ('submit','listen','stop','clear','mode','language','keys','screen'):raise ValueError()
                    submit(op,val)
                    self.reply(b'{}')
                except (TypeError,ValueError):self.send_error(400)
        self.server=ThreadingHTTPServer(('127.0.0.1',0),Handler)
        self.host='127.0.0.1:'+str(self.server.server_port)
        threading.Thread(target=self.server.serve_forever,daemon=True).start()
    def open(self):
        webbrowser.open('http://'+self.host+'/#'+self.token)

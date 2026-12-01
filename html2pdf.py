#!/opt/homebrew/bin/python3

import sys
import subprocess
import http.server
import threading
import os
import shutil

post = sys.argv[1] if len(sys.argv) > 1 else "rsu"

script_dir = os.path.dirname(os.path.abspath(__file__))
public_dir = os.path.join(script_dir, 'public')
# saved in static/pdf so it is versioned and survives `hugo --cleanDestinationDir`;
# also copied to public/pdf so it is available without rebuilding
output_pdf = os.path.join(script_dir, 'static', 'pdf', f'appunti-tecnologia-{post}.pdf')
print_css  = os.path.join(script_dir, 'static', 'css', 'print.css')

os.makedirs(os.path.dirname(output_pdf), exist_ok=True)
os.makedirs(os.path.join(public_dir, 'pdf'), exist_ok=True)

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=public_dir, **kwargs)
    def log_message(self, *args):
        pass

httpd = http.server.HTTPServer(('localhost', 0), Handler)
port = httpd.server_address[1]
threading.Thread(target=httpd.serve_forever, daemon=True).start()

subprocess.run(["prince", f"http://localhost:{port}/post/{post}/", "-s", print_css, "-o", output_pdf])

httpd.shutdown()

if os.path.exists(output_pdf):
    shutil.copy2(output_pdf, os.path.join(public_dir, 'pdf'))

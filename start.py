#!/usr/bin/env python3
"""Start a local read-only file server for the Feldberg app. No external services."""
from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
import webbrowser
import threading
root = Path(__file__).resolve().parent
port = 8765
server=ThreadingHTTPServer(("127.0.0.1",port),partial(SimpleHTTPRequestHandler,directory=str(root)))
url=f"http://127.0.0.1:{port}/"
print("FELDBERG – Die Erlebniswelt: "+url+"\nZum Beenden dieses Fenster schließen oder Strg+C drücken.")
threading.Timer(.6,lambda:webbrowser.open(url)).start()
try:server.serve_forever()
except KeyboardInterrupt:pass
finally:server.server_close()

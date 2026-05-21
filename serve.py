#!/usr/bin/env python3
"""Servidor HTTP local para Arche."""
import http.server
import socketserver
import webbrowser
import os
import sys

PORT = 8080
os.chdir(os.path.dirname(os.path.abspath(__file__)))

class Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass

socketserver.TCPServer.allow_reuse_address = True

print("Arche - http://localhost:" + str(PORT) + "/index.html")
print("Ctrl+C para detener")
webbrowser.open("http://localhost:" + str(PORT) + "/index.html")

try:
    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        httpd.serve_forever()
except KeyboardInterrupt:
    sys.exit(0)
except OSError as e:
    print("Puerto " + str(PORT) + " en uso. Abre el navegador en: http://localhost:" + str(PORT) + "/index.html")
    webbrowser.open("http://localhost:" + str(PORT) + "/index.html")

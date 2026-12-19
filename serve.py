#!/usr/bin/env python3
"""本地预览：python3 serve.py 8231"""
import sys, functools, http.server, socketserver

port = int(sys.argv[1]) if len(sys.argv) > 1 else 8231
Handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=".")
Handler.extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map,
                          ".wasm": "application/wasm", ".js": "text/javascript"}
socketserver.TCPServer.allow_reuse_address = True
print(f"http://127.0.0.1:{port}/")
socketserver.TCPServer(("", port), Handler).serve_forever()

import http.server, socketserver
print("Open index.html in a browser to play. Serving on http://localhost:8000")
socketserver.TCPServer(("", 8000), http.server.SimpleHTTPRequestHandler).serve_forever()

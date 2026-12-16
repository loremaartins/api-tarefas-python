from http.server import BaseHTTPRequestHandler, HTTPServer
import json

tarefas = [
    {"id": 1, "titulo": "Configurar projeto no GitHub pelo celular", "concluida": True},
    {"id": 2, "titulo": "Criar primeira rota da API", "concluida": False}
]

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/tarefas":
            self.send_response(200)
            self.send_header("Content-type", "application/json; charset=utf-8")
            self.end_headers()
            self.wfile.write(json.dumps(tarefas, ensure_ascii=False).encode("utf-8"))
        else:
            self.send_response(404)
            self.end_headers()

if __name__ == "__main__":
    server = HTTPServer(("0.0.0.0", 8000), Handler)
    print("Servidor rodando em http://localhost:8000/tarefas")
    server.serve_forever()

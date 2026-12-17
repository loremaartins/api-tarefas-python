from http.server import BaseHTTPRequestHandler, HTTPServer
import json

tarefas = [
    {"id": 1, "titulo": "Configurar projeto no GitHub pelo celular", "concluida": True},
    {"id": 2, "titulo": "Criar primeira rota da API", "concluida": True}
]

class Handler(BaseHTTPRequestHandler):
    def _enviar_json(self, status, dados):
        self.send_response(status)
        self.send_header("Content-type", "application/json; charset=utf-8")
        self.end_headers()
        self.wfile.write(json.dumps(dados, ensure_ascii=False).encode("utf-8"))

    def do_GET(self):
        if self.path == "/tarefas":
            self._enviar_json(200, tarefas)
        else:
            self._enviar_json(404, {"erro": "Rota nao encontrada"})

    def do_POST(self):
        if self.path == "/tarefas":
            tamanho = int(self.headers.get("Content-Length", 0))
            corpo = self.rfile.read(tamanho).decode("utf-8")
            dados = json.loads(corpo) if corpo else {}
            nova_tarefa = {
                "id": len(tarefas) + 1,
                "titulo": dados.get("titulo", "Tarefa sem titulo"),
                "concluida": False
            }
            tarefas.append(nova_tarefa)
            self._enviar_json(201, nova_tarefa)
        else:
            self._enviar_json(404, {"erro": "Rota nao encontrada"})

if __name__ == "__main__":
    server = HTTPServer(("0.0.0.0", 8000), Handler)
    print("Servidor rodando em http://localhost:8000/tarefas")
    server.serve_forever()

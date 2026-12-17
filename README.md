# API de Tarefas em Python

API REST leve desenvolvida em Python utilizando apenas módulos nativos (`http.server` e `json`), sem dependências externas.

## Funcionalidades
- `GET /tarefas` — Lista todas as tarefas cadastradas.
- `POST /tarefas` — Adiciona uma nova tarefa enviando um JSON `{"titulo": "Minha tarefa"}`.

## Como executar localmente
1. Clone o repositório:
   ```bash
   git clone https://github.com
   cd api-tarefas-python
   ```
2. Inicie o servidor:
   ```bash
   python app.py
   ```
3. Acesse `http://localhost:8000/tarefas` no navegador ou teste via `curl`:
   ```bash
   curl -X POST http://localhost:8000/tarefas -H "Content-Type: application/json" -d '{"titulo": "Estudar back-end"}'
   ```

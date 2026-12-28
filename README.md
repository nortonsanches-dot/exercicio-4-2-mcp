# Exercício 4.2 — MCP server local que consome a API (4.1)

**Aluno:** Norton Ferraz Sanches
**Disciplina:** IDP-TD 2026

---

## O que este projeto faz

Um **MCP server local** que expõe tools para um agente de IA criar e listar
tarefas, implementadas chamando a **API REST do Exercício 4.1**
(`http://localhost:8000`).

```
Agente / LLM ──MCP (stdio)──▶ servidor_mcp.py ──HTTP──▶ API 4.1
```

## Estrutura

- [servidor_mcp.py](servidor_mcp.py) — MCP server com as tools `criar_tarefa` e `listar_tarefas`
- [cliente_teste.py](cliente_teste.py) — sobe o server via stdio, exercita as tools e imprime o envelope JSON
- [requirements.txt](requirements.txt) — dependências (`mcp`, `httpx`)
- [`.autograde-exercise`](.autograde-exercise) — marcador do autograder (conteúdo: `4.2`)

## Tools expostas

| Tool | Assinatura | O que faz |
|---|---|---|
| `criar_tarefa` | `criar_tarefa(titulo: str) -> dict` | `POST /tarefas` na API e devolve a tarefa criada |
| `listar_tarefas` | `listar_tarefas() -> list` | `GET /tarefas` na API e devolve a lista |

## Como rodar

Requer Python 3.10 ou superior e a API do 4.1 no ar.

**Terminal A** — no repositório do 4.1, com o ambiente virtual dele ativo:

```bash
uvicorn app.main:app --port 8000
```

**Terminal B** — neste repositório:

```bash
python -m venv .venv

# Windows (PowerShell)
.venv\Scripts\Activate.ps1

# Linux/macOS
source .venv/bin/activate

pip install -r requirements.txt
python cliente_teste.py
```

O stdout contém somente o envelope JSON. Com a API recém-iniciada:

```json
{"tools": ["criar_tarefa", "listar_tarefas"], "criar_resultado": {"id": 1, "titulo": "tarefa via mcp", "concluida": false}, "listar_resultado": [{"id": 1, "titulo": "tarefa via mcp", "concluida": false}]}
```

Cada execução cria uma nova tarefa na API. Os logs do servidor MCP aparecem no
terminal pelo stderr e não fazem parte do envelope.

## Como validar

Com a API do 4.1 no ar e o ambiente virtual deste projeto ativo:

```bash
autograde validar 4.2
```

## Decisões de implementação

- **`mcp<2`:** na versão 2 do SDK, o `FastMCP` foi renomeado para `MCPServer`.
  Como o exercício pede FastMCP, o projeto usa a série 1.x.
- **Leitura dos resultados:** no SDK 1.x, um `dict` chega em um único bloco de
  texto e uma `list` chega em um bloco por item. O cliente lê todos os blocos,
  para que `listar_resultado` seja sempre uma lista.
- **Mesmo interpretador:** o cliente inicia o servidor com `sys.executable`, o que
  garante o uso das dependências do mesmo ambiente virtual.
- **Erros:** `raise_for_status()` transforma respostas HTTP de erro em erro da
  tool. Nesse caso, o cliente termina com falha e não imprime envelope.

## Reflexão — o que o MCP abstraiu

_Em uma frase: qual detalhe da API REST o MCP tornou irrelevante para quem chama
a tool?_

Com o MCP, o agente não precisa conhecer os detalhes de comunicação com a API,
como endereços, métodos HTTP e formatos de requisição, pois pode realizar suas
tarefas diretamente por meio das ferramentas disponibilizadas.

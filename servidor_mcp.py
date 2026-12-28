"""MCP server local (stdio) que expõe a API de tarefas do exercício 4.1."""

import httpx
from mcp.server.fastmcp import FastMCP

API = "http://localhost:8000"
TIMEOUT = 10

mcp = FastMCP("tarefas-mcp")


@mcp.tool()
def criar_tarefa(titulo: str) -> dict:
    """Cria uma tarefa com o título informado e devolve a tarefa criada."""
    resposta = httpx.post(f"{API}/tarefas", json={"titulo": titulo}, timeout=TIMEOUT)
    resposta.raise_for_status()
    return resposta.json()


@mcp.tool()
def listar_tarefas() -> list:
    """Lista todas as tarefas cadastradas."""
    resposta = httpx.get(f"{API}/tarefas", timeout=TIMEOUT)
    resposta.raise_for_status()
    return resposta.json()


if __name__ == "__main__":
    # No transporte stdio, o stdout pertence ao protocolo: não use print() aqui.
    mcp.run(transport="stdio")

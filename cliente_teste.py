"""Cliente MCP de teste: sobe o servidor via stdio e imprime um envelope JSON."""

import asyncio
import json
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from mcp.types import CallToolResult

SERVIDOR = Path(__file__).resolve().parent / "servidor_mcp.py"


def ler_blocos(resultado: CallToolResult) -> list:
    """Converte cada bloco de texto do resultado em um valor Python.

    No SDK 1.x, o FastMCP devolve um dict em um único bloco e uma lista em um
    bloco por item (nenhum bloco, se a lista estiver vazia).
    """
    textos = [bloco.text for bloco in resultado.content if bloco.type == "text"]
    if resultado.isError:
        raise RuntimeError("\n".join(textos))
    return [json.loads(texto) for texto in textos]


async def main() -> dict:
    # sys.executable garante que o servidor use o mesmo Python do cliente.
    params = StdioServerParameters(command=sys.executable, args=[str(SERVIDOR)])
    async with stdio_client(params) as (leitura, escrita):
        async with ClientSession(leitura, escrita) as sessao:
            await sessao.initialize()

            ferramentas = await sessao.list_tools()
            criar = await sessao.call_tool("criar_tarefa", {"titulo": "tarefa via mcp"})
            listar = await sessao.call_tool("listar_tarefas", {})

            return {
                "tools": [ferramenta.name for ferramenta in ferramentas.tools],
                "criar_resultado": ler_blocos(criar)[0],
                "listar_resultado": ler_blocos(listar),
            }


if __name__ == "__main__":
    print(json.dumps(asyncio.run(main())))

"""Pedidos de uma loja de exemplo, guardados em SQLite. Valores em centavos."""
import sqlite3


def abrir(caminho=":memory:"):
    banco = sqlite3.connect(caminho)
    banco.execute(
        "CREATE TABLE IF NOT EXISTS pedidos ("
        "id INTEGER PRIMARY KEY, cliente TEXT NOT NULL, total INTEGER NOT NULL)"
    )
    return banco


def criar(banco, cliente, total):
    if total <= 0:
        raise ValueError("o total precisa ser maior que zero")
    with banco:
        return banco.execute(
            "INSERT INTO pedidos (cliente, total) VALUES (?, ?)", (cliente, total)
        ).lastrowid


def buscar(banco, pedido_id):
    return banco.execute(
        "SELECT id, cliente, total FROM pedidos WHERE id = ?", (pedido_id,)
    ).fetchone()


def listar_por_cliente(banco, cliente, pagina=1, por_pagina=10):
    """Pedidos de um cliente, do mais antigo ao mais novo. A primeira página é a 1."""
    if pagina < 1 or por_pagina < 1:
        raise ValueError("a página e o tamanho dela começam em 1")
    inicio = (pagina - 1) * por_pagina
    return banco.execute(
        "SELECT id, cliente, total FROM pedidos WHERE cliente = ? "
        "ORDER BY id LIMIT ? OFFSET ?",
        (cliente, por_pagina, inicio),
    ).fetchall()


def ticket_medio(banco, cliente):
    """Valor médio dos pedidos de um cliente, em centavos."""
    quantidade, soma = banco.execute(
        "SELECT COUNT(*), COALESCE(SUM(total), 0) FROM pedidos WHERE cliente = ?",
        (cliente,),
    ).fetchone()
    return soma // quantidade

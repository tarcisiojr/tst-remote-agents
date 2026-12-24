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

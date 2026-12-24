"""Pedidos de uma loja de exemplo, guardados em SQLite. Valores em centavos."""
import sqlite3


def connect(path=":memory:"):
    db = sqlite3.connect(path)
    db.execute(
        "CREATE TABLE IF NOT EXISTS orders ("
        "id INTEGER PRIMARY KEY, customer TEXT NOT NULL, total INTEGER NOT NULL)"
    )
    return db


def create(db, customer, total):
    if total <= 0:
        raise ValueError("o total precisa ser maior que zero")
    with db:
        return db.execute(
            "INSERT INTO orders (customer, total) VALUES (?, ?)", (customer, total)
        ).lastrowid


def find(db, order_id):
    return db.execute(
        "SELECT id, customer, total FROM orders WHERE id = ?", (order_id,)
    ).fetchone()


def list_by_customer(db, customer, page=1, per_page=10):
    """Pedidos de um cliente, do mais antigo ao mais novo. A primeira página é a 1."""
    if page < 1 or per_page < 1:
        raise ValueError("a página e o tamanho dela começam em 1")
    offset = (page - 1) * per_page
    return db.execute(
        "SELECT id, customer, total FROM orders WHERE customer = ? "
        "ORDER BY id LIMIT ? OFFSET ?",
        (customer, per_page, offset),
    ).fetchall()


def average_order(db, customer):
    """Valor médio dos pedidos de um cliente, em centavos. Sem pedidos, é 0."""
    count, amount = db.execute(
        "SELECT COUNT(*), COALESCE(SUM(total), 0) FROM orders WHERE customer = ?",
        (customer,),
    ).fetchone()
    return amount // count if count else 0

import unittest

from loja import pedidos


class TestPedidos(unittest.TestCase):
    def setUp(self):
        self.banco = pedidos.abrir()
        self.addCleanup(self.banco.close)

    def test_cria_e_busca(self):
        pedido = pedidos.criar(self.banco, "Ana", 1500)
        self.assertEqual(pedidos.buscar(self.banco, pedido), (pedido, "Ana", 1500))

    def test_recusa_total_zerado(self):
        with self.assertRaises(ValueError):
            pedidos.criar(self.banco, "Ana", 0)

    def test_lista_por_pagina(self):
        ids = [pedidos.criar(self.banco, "Ana", 100) for _ in range(3)]
        paginas = [pedidos.listar_por_cliente(self.banco, "Ana", n, 2) for n in (1, 2)]
        self.assertEqual([[p[0] for p in pagina] for pagina in paginas], [ids[:2], ids[2:]])

    def test_lista_so_do_cliente(self):
        pedidos.criar(self.banco, "Ana", 100)
        self.assertEqual(pedidos.listar_por_cliente(self.banco, "x' OR '1'='1"), [])

    def test_recusa_pagina_zero(self):
        with self.assertRaises(ValueError):
            pedidos.listar_por_cliente(self.banco, "Ana", 0)


if __name__ == "__main__":
    unittest.main()

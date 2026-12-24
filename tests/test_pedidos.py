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


if __name__ == "__main__":
    unittest.main()

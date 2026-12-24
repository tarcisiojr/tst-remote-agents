import unittest

from loja import pedidos


class TestOrders(unittest.TestCase):
    def setUp(self):
        self.db = pedidos.connect()
        self.addCleanup(self.db.close)

    def test_creates_and_finds(self):
        order = pedidos.create(self.db, "Ana", 1500)
        self.assertEqual(pedidos.find(self.db, order), (order, "Ana", 1500))

    def test_rejects_zero_total(self):
        with self.assertRaises(ValueError):
            pedidos.create(self.db, "Ana", 0)

    def test_lists_by_page(self):
        ids = [pedidos.create(self.db, "Ana", 100) for _ in range(3)]
        pages = [pedidos.list_by_customer(self.db, "Ana", n, 2) for n in (1, 2)]
        self.assertEqual([[p[0] for p in page] for page in pages], [ids[:2], ids[2:]])

    def test_lists_only_the_customer(self):
        pedidos.create(self.db, "Ana", 100)
        self.assertEqual(pedidos.list_by_customer(self.db, "x' OR '1'='1"), [])

    def test_rejects_page_zero(self):
        with self.assertRaises(ValueError):
            pedidos.list_by_customer(self.db, "Ana", 0)

    def test_average_order(self):
        for total in (100, 201):
            pedidos.create(self.db, "Ana", total)
        self.assertEqual(pedidos.average_order(self.db, "Ana"), 150)

    def test_average_without_orders(self):
        self.assertEqual(pedidos.average_order(self.db, "Ana"), 0)


if __name__ == "__main__":
    unittest.main()

import unittest

from demo.orders import Order, total_cents


class TotalCentsTests(unittest.TestCase):
    def test_totals_orders_in_cents(self):
        orders = [Order("A-1", 1299), Order("A-2", 200)]
        self.assertEqual(total_cents(orders), 1499)

    def test_total_for_empty_input(self):
        self.assertEqual(total_cents([]), 0)


if __name__ == "__main__":
    unittest.main()

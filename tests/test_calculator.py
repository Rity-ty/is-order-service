import unittest
from services.calculator import calculate_order_total

class TestCalculator(unittest.TestCase):
    def test_empty_order(self):
        self.assertEqual(calculate_order_total({"items": []}), 0.0)

    def test_negative_price(self):
        order = {"items": [{"name": "x", "price": -100, "qty": 1}]}
        with self.assertRaises(ValueError):
            calculate_order_total(order)

    def test_discount_and_vat_order(self):
        # сумма 6000 → скидка 10% → 5400 → +НДС 20% = 6480
        order = {"items": [{"name": "a", "price": 6000, "qty": 1}]}
        self.assertEqual(calculate_order_total(order, apply_promo=False), 6480.0)

    def test_no_discount(self):
        order = {"items": [{"name": "a", "price": 3000, "qty": 1}]}
        # 3000 + 20% = 3600
        self.assertEqual(calculate_order_total(order, apply_promo=False), 3600.0)

    def test_canceled_not_here(self):
        # фильтрация в exporter, тут просто проверяем расчёт
        order = {"items": [{"name": "a", "price": 1000, "qty": 1}]}
        self.assertEqual(calculate_order_total(order, apply_promo=False), 1200.0)

if __name__ == "__main__":
    unittest.main()
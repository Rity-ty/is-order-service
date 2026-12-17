VAT_RATE = 0.20

def calculate_order_total(order: dict, apply_promo: bool = True) -> float:
    items = order.get("items", [])
    if not items:
        return 0.0

    subtotal = 0.0
    for item in items:
        price = item.get("price", 0)
        qty = item.get("qty", 0)
        if price < 0:
            raise ValueError(f"Отрицательная цена товара: {item.get('name')}")
        subtotal += price * qty

    # Сначала скидка 10%, если > 5000
    if subtotal > 5000:
        subtotal *= 0.90

    # Промокод PROMO2026 (15% от базовой суммы при >= 10000)
    # В hotfix-ветке эту часть не добавляй!
    promo = order.get("promo")
    if apply_promo and promo == "PROMO2026" and subtotal >= 10000:
        subtotal *= 0.85

    # Потом НДС
    total = subtotal * (1 + VAT_RATE)
    return round(total, 2)
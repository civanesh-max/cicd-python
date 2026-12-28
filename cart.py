def cart_total(items, discount_percent=0):
    """Return the total price of a cart after discount."""
    if not 0 <= discount_percent <= 100:
        raise ValueError("Discount must be between 0 and 100")
    subtotal = sum(item["price"] * item["qty"] for item in items)
    return round(subtotal * (1 - discount_percent / 100), 2)
 

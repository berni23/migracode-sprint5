"""
Exercise: Add Type Annotations
===============================
The code below works, but has NO type annotations. Your job:

1. Add type annotations to every function parameter, return type,
   and attribute.
2. Run `uv run mypy classes/08_typing_exercise.py` after each change
   — let mypy guide you through the refactoring.
3. Fix any issues mypy finds along the way.

Run:  uv run python classes/08_typing_exercise.py
Check: uv run mypy classes/08_typing_exercise.py
"""


class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock

    def is_available(self):
        return self.stock > 0

    def apply_discount(self, percentage):
        self.price = self.price * (1 - percentage / 100)

    def __repr__(self):
        return f"Product({self.name!r}, ${self.price:.2f}, stock={self.stock})"


class ShoppingCart:
    def __init__(self):
        self.items = []

    def add(self, product, quantity):
        if quantity > product.stock:
            raise ValueError(f"Not enough stock for {product.name}")
        self.items.append({"product": product, "quantity": quantity})
        product.stock -= quantity

    def total(self):
        result = 0
        for item in self.items:
            result += item["product"].price * item["quantity"]
        return result

    def receipt(self):
        lines = []
        for item in self.items:
            name = item["product"].name
            qty = item["quantity"]
            subtotal = item["product"].price * qty
            lines.append(f"  {name} x{qty} = ${subtotal:.2f}")
        lines.append(f"  TOTAL: ${self.total():.2f}")
        return "\n".join(lines)


def find_cheapest(products):
    cheapest = None
    for p in products:
        if cheapest is None or p.price < cheapest.price:
            cheapest = p
    return cheapest


# --- This code should work before AND after your annotations ---

laptop = Product("Laptop", 999.99, 5)
mouse = Product("Mouse", 29.99, 50)
keyboard = Product("Keyboard", 79.99, 20)

laptop.apply_discount(10)

cart = ShoppingCart()
cart.add(laptop, 1)
cart.add(mouse, 2)

print(cart.receipt())
print()

cheapest = find_cheapest([laptop, mouse, keyboard])
print(f"Cheapest: {cheapest}")


# ---------------------------------------------------------------------------
# HINTS
# ---------------------------------------------------------------------------
# - What type is `items`? Think about what each element contains.
#   Consider using a TypedDict or a dataclass for the cart items.
# - What does `find_cheapest` return when given an empty list?
#   That affects the return type.
# - Run mypy in strict mode for an extra challenge:
#   uv run mypy --strict classes/08_typing_exercise.py

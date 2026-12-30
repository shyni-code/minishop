# MiniShop

A small Python e-commerce example: a shopping cart, tax calculation and an
order summary. It has no runtime dependencies.

## Setup

Requires [uv](https://docs.astral.sh/uv/) and Python 3.12 or later.

```shell
uv sync
```

## Usage

Save this as `example.py` and run it with `uv run python example.py`:

```python
from decimal import Decimal

from minishop import Cart, create_order_summary, format_order_summary

cart = Cart()
cart.add_item("Mug", Decimal("12.50"), 2)
cart.add_item("Pen", Decimal("1.25"), 3)

print(format_order_summary(create_order_summary(cart)))
```

Output:

```text
Order Summary
2 x Mug @ 12.50 = 25.00
3 x Pen @ 1.25 = 3.75
Subtotal: 28.75
Tax (10%): 2.88
Total: 31.63
```

## Rules

- **Tax** is a flat 10% of the subtotal, rounded half-up to the nearest cent.
  The rate is illustrative; it is set by `TAX_RATE` in `src/minishop/orders.py`.
- **Prices** must be `Decimal`, not negative, with at most 2 decimal places.
- **Quantities** must be whole numbers of at least 1.
- **Products** are identified by name. Adding the same one again increases its
  quantity; adding it at a different price is an error.

## Tests

```shell
uv run pytest
```

"""Orders: what a cart costs, and a summary of it."""

from dataclasses import dataclass
from decimal import ROUND_HALF_UP, Decimal

from minishop.cart import Cart, CartItem

# Illustrative flat rate of 10%, applied to the whole subtotal.
# It does not represent the tax rules of any real jurisdiction.
TAX_RATE = Decimal("0.10")

CENT = Decimal("0.01")


@dataclass(frozen=True)
class OrderSummary:
    """A snapshot of an order. Later changes to the cart do not affect it."""

    items: tuple[CartItem, ...]
    subtotal: Decimal
    tax: Decimal
    total: Decimal


def calculate_tax(subtotal: Decimal) -> Decimal:
    """Tax on the subtotal at TAX_RATE, rounded half-up to the nearest cent."""
    return (subtotal * TAX_RATE).quantize(CENT, rounding=ROUND_HALF_UP)


def calculate_total(subtotal: Decimal, tax: Decimal) -> Decimal:
    """The final amount to pay."""
    return subtotal + tax


def create_order_summary(cart: Cart) -> OrderSummary:
    """Price the cart. Raises ValueError if the cart is empty."""
    if not cart.items:
        raise ValueError("cannot create an order from an empty cart")
    subtotal = cart.subtotal()
    tax = calculate_tax(subtotal)
    return OrderSummary(
        items=cart.items,
        subtotal=subtotal,
        tax=tax,
        total=calculate_total(subtotal, tax),
    )


def format_order_summary(summary: OrderSummary) -> str:
    """Render the summary as plain text."""
    lines = ["Order Summary"]
    lines += [
        f"{item.quantity} x {item.name} @ {item.unit_price:.2f} = {item.line_total:.2f}"
        for item in summary.items
    ]
    lines += [
        f"Subtotal: {summary.subtotal:.2f}",
        f"Tax ({TAX_RATE:.0%}): {summary.tax:.2f}",
        f"Total: {summary.total:.2f}",
    ]
    return "\n".join(lines)

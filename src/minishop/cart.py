"""Shopping cart: which products are being bought, and how many."""

from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class CartItem:
    """A product line in the cart. Invalid values are rejected on creation."""

    name: str
    unit_price: Decimal
    quantity: int

    def __post_init__(self) -> None:
        _validate_name(self.name)
        _validate_price(self.unit_price)
        _validate_quantity(self.quantity)

    @property
    def line_total(self) -> Decimal:
        return self.unit_price * self.quantity


class Cart:
    """A collection of items, identified by product name."""

    def __init__(self) -> None:
        self._items: dict[str, CartItem] = {}

    @property
    def items(self) -> tuple[CartItem, ...]:
        """The current items, in the order they were first added."""
        return tuple(self._items.values())

    def add_item(self, name: str, unit_price: Decimal, quantity: int = 1) -> None:
        """Add a product, or increase its quantity if it is already in the cart.

        Raises ValueError if the product is already in the cart at another price.
        """
        new_item = CartItem(name, unit_price, quantity)
        existing = self._items.get(name)
        if existing is not None:
            if existing.unit_price != unit_price:
                raise ValueError(
                    f"{name!r} is already in the cart at {existing.unit_price}"
                )
            new_item = CartItem(name, unit_price, existing.quantity + quantity)
        self._items[name] = new_item

    def remove_item(self, name: str) -> None:
        """Remove a product entirely. Raises KeyError if it is not in the cart."""
        del self._items[name]

    def subtotal(self) -> Decimal:
        """The sum of all line totals, before tax."""
        return sum((item.line_total for item in self.items), Decimal("0.00"))


def _validate_name(name: str) -> None:
    if not isinstance(name, str):
        raise TypeError("name must be a string")
    if not name.strip():
        raise ValueError("name must not be blank")


def _validate_price(price: Decimal) -> None:
    if not isinstance(price, Decimal):
        raise TypeError("unit_price must be a Decimal")
    if not price.is_finite():
        raise ValueError("unit_price must be a finite number")
    if price < 0:
        raise ValueError("unit_price must not be negative")
    if price.as_tuple().exponent < -2:
        raise ValueError("unit_price must have at most 2 decimal places")


def _validate_quantity(quantity: int) -> None:
    # bool is a subclass of int, so it has to be excluded explicitly.
    if not isinstance(quantity, int) or isinstance(quantity, bool):
        raise TypeError("quantity must be an integer")
    if quantity < 1:
        raise ValueError("quantity must be at least 1")

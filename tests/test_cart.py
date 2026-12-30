from decimal import Decimal

import pytest

from minishop.cart import Cart, CartItem

PRICE = Decimal("12.50")


def test_new_cart_is_empty():
    cart = Cart()

    assert cart.items == ()
    assert cart.subtotal() == Decimal("0.00")


def test_add_item_defaults_to_quantity_one():
    cart = Cart()
    cart.add_item("Mug", PRICE)

    assert cart.items == (CartItem("Mug", PRICE, 1),)


def test_adding_same_product_increases_quantity():
    cart = Cart()
    cart.add_item("Mug", PRICE, 2)
    cart.add_item("Mug", PRICE, 3)

    assert cart.items == (CartItem("Mug", PRICE, 5),)


def test_adding_same_product_at_another_price_is_rejected():
    cart = Cart()
    cart.add_item("Mug", PRICE, 2)

    with pytest.raises(ValueError, match="already in the cart"):
        cart.add_item("Mug", Decimal("9.99"))

    assert cart.items == (CartItem("Mug", PRICE, 2),)


def test_remove_item():
    cart = Cart()
    cart.add_item("Mug", PRICE)
    cart.add_item("Pen", Decimal("1.25"))
    cart.remove_item("Mug")

    assert cart.items == (CartItem("Pen", Decimal("1.25"), 1),)


def test_removing_unknown_product_is_rejected():
    with pytest.raises(KeyError):
        Cart().remove_item("Mug")


def test_subtotal_sums_price_times_quantity():
    cart = Cart()
    cart.add_item("Mug", PRICE, 2)
    cart.add_item("Pen", Decimal("1.25"), 3)

    assert cart.subtotal() == Decimal("28.75")


def test_free_product_is_allowed():
    cart = Cart()
    cart.add_item("Sticker", Decimal("0.00"))

    assert cart.subtotal() == Decimal("0.00")


@pytest.mark.parametrize("quantity", [0, -1])
def test_quantity_below_one_is_rejected(quantity):
    cart = Cart()

    with pytest.raises(ValueError, match="quantity"):
        cart.add_item("Mug", PRICE, quantity)

    assert cart.items == ()


@pytest.mark.parametrize("quantity", ["2", Decimal("1.5"), True, None])
def test_non_integer_quantity_is_rejected(quantity):
    with pytest.raises(TypeError, match="quantity"):
        Cart().add_item("Mug", PRICE, quantity)


@pytest.mark.parametrize("price", ["-0.01", "1.999", "NaN", "Infinity"])
def test_invalid_price_is_rejected(price):
    with pytest.raises(ValueError, match="unit_price"):
        Cart().add_item("Mug", Decimal(price))


# The float here is deliberate: it proves that floats cannot enter the cart.
@pytest.mark.parametrize("price", [9.99, 10, "9.99", None])
def test_non_decimal_price_is_rejected(price):
    with pytest.raises(TypeError, match="unit_price"):
        Cart().add_item("Mug", price)


@pytest.mark.parametrize("name", ["", "   "])
def test_blank_name_is_rejected(name):
    with pytest.raises(ValueError, match="name"):
        Cart().add_item(name, PRICE)


def test_non_string_name_is_rejected():
    with pytest.raises(TypeError, match="name"):
        Cart().add_item(None, PRICE)

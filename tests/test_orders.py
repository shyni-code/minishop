from decimal import Decimal

import pytest

from minishop.cart import Cart, CartItem
from minishop.orders import (
    TAX_RATE,
    calculate_tax,
    calculate_total,
    create_order_summary,
    format_order_summary,
)


@pytest.fixture
def cart() -> Cart:
    cart = Cart()
    cart.add_item("Mug", Decimal("12.50"), 2)
    cart.add_item("Pen", Decimal("1.25"), 3)
    return cart


def test_tax_rate_is_ten_percent():
    assert TAX_RATE == Decimal("0.10")


@pytest.mark.parametrize(
    ("subtotal", "expected"),
    [
        ("0.00", "0.00"),
        ("100.00", "10.00"),
        ("0.24", "0.02"),  # 0.024 rounds down
        ("0.25", "0.03"),  # 0.025 rounds up; banker's rounding would give 0.02
    ],
)
def test_calculate_tax_rounds_half_up_to_cents(subtotal, expected):
    assert calculate_tax(Decimal(subtotal)) == Decimal(expected)


def test_calculate_total_adds_tax_to_subtotal():
    assert calculate_total(Decimal("28.75"), Decimal("2.88")) == Decimal("31.63")


def test_create_order_summary(cart):
    summary = create_order_summary(cart)

    assert summary.items == (
        CartItem("Mug", Decimal("12.50"), 2),
        CartItem("Pen", Decimal("1.25"), 3),
    )
    assert summary.subtotal == Decimal("28.75")
    assert summary.tax == Decimal("2.88")
    assert summary.total == Decimal("31.63")


def test_empty_cart_is_rejected():
    with pytest.raises(ValueError, match="empty cart"):
        create_order_summary(Cart())


def test_summary_is_unchanged_when_cart_changes_later(cart):
    summary = create_order_summary(cart)
    cart.add_item("Mug", Decimal("12.50"))
    cart.remove_item("Pen")

    assert summary.items == (
        CartItem("Mug", Decimal("12.50"), 2),
        CartItem("Pen", Decimal("1.25"), 3),
    )
    assert summary.total == Decimal("31.63")


def test_format_order_summary(cart):
    assert format_order_summary(create_order_summary(cart)) == (
        "Order Summary\n"
        "2 x Mug @ 12.50 = 25.00\n"
        "3 x Pen @ 1.25 = 3.75\n"
        "Subtotal: 28.75\n"
        "Tax (10%): 2.88\n"
        "Total: 31.63"
    )

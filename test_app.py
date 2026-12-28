import pytest

from app import app
from cart import cart_total

ITEMS = [{"price": 500, "qty": 2}, {"price": 250, "qty": 1}]


def test_total_without_discount():
    assert cart_total(ITEMS) == 1250


def test_total_with_discount():
    assert cart_total(ITEMS, 10) == 1125


def test_invalid_discount_is_rejected():
    with pytest.raises(ValueError):
        cart_total(ITEMS, 150)


def test_total_api():
    response = app.test_client().post(
        "/total", json={"items": ITEMS, "discount": 10}
    )
    assert response.status_code == 200
    assert response.get_json() == {"total": 1125.0}

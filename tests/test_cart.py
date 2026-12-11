import pytest
from pages.main_page import MainPage
from pages.cart_page import CartPage

PRODUCT_NAME = "14.1-inch Laptop"


@pytest.fixture
def cart_with_laptop(driver):
    #""""Предусловие: товар должен находиться в корзине перед удалением."""
    main_page = MainPage(driver)
    main_page.add_laptop_to_cart()
    main_page.open_cart()
    cart_page = CartPage(driver)
    assert cart_page.is_product_in_cart(PRODUCT_NAME), "Предусловие не выполнено: товар не попал в корзину"
    return cart_page


def test_add_product_to_cart(driver):
    main_page = MainPage(driver)
    cart_page = CartPage(driver)

    main_page.add_laptop_to_cart()
    main_page.open_cart()

    assert cart_page.is_product_in_cart(PRODUCT_NAME), f"Товар '{PRODUCT_NAME}' не отображается в корзине"


def test_remove_product_from_cart(cart_with_laptop):
    cart_with_laptop.remove_product(PRODUCT_NAME)

    assert cart_with_laptop.is_product_removed(PRODUCT_NAME), f"Товар '{PRODUCT_NAME}' не был удален из корзины"
    assert "Your Shopping Cart is empty!" in cart_with_laptop.get_empty_cart_text()
# файл предназначен для проверки наличия товара в магазине, отметки чекбокса Remove и нажатия Update shopping cart:

from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class CartPage(BasePage):
    UPDATE_CART_BUTTON = (By.CSS_SELECTOR, "input[name='updatecart']")
    EMPTY_CART_MESSAGE = (By.CSS_SELECTOR, "div.order-summary-content")

    def _get_product_locator(self, product_name):
        return (By.XPATH, f"//td[@class='product']/a[text()='{product_name}']")

    def _get_remove_checkbox_locator(self, product_name):
        return (
            By.XPATH,
            f"//td[@class='product']/a[text()='{product_name}']/ancestor::tr//input[@name='removefromcart']"
        )

    def is_product_in_cart(self, product_name):
        return self.is_visible(self._get_product_locator(product_name))

    def remove_product(self, product_name):
        self.click(self._get_remove_checkbox_locator(product_name))
        self.click(self.UPDATE_CART_BUTTON)

    def is_product_removed(self, product_name):
        return self.is_not_visible(self._get_product_locator(product_name))

    def get_empty_cart_text(self):
        return self.get_text(self.EMPTY_CART_MESSAGE)
# описаны локаторы для товара «14.1-inch Laptop» на главной странице DemoWebShop и переход в корзину
from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class MainPage(BasePage):
    LAPTOP_ADD_TO_CART_BTN = (
        By.XPATH,
        "//h2[@class='product-title']/a[text()='14.1-inch Laptop']/ancestor::div[@class='details']//input[@value='Add to cart']"
    )
    # закрыть всплывющее сверху уведомление
    SUCCESS_NOTIFICATION = (By.CSS_SELECTOR, "#bar-notification.success")
    CLOSE_NOTIFICATION_BTN = (By.CSS_SELECTOR, "#bar-notification span.close")
    CART_LINK = (By.CSS_SELECTOR, "li#topcartlink a.ico-cart")

    def add_laptop_to_cart(self):
        self.click(self.LAPTOP_ADD_TO_CART_BTN)
        # Ждем появления зеленой плашки
        self.is_visible(self.SUCCESS_NOTIFICATION)
        # Закрываем плашку по крестику и ждем, пока она освободит шапку сайта
        self.click(self.CLOSE_NOTIFICATION_BTN)
        self.is_not_visible(self.SUCCESS_NOTIFICATION)

    def open_cart(self):
        self.click(self.CART_LINK)
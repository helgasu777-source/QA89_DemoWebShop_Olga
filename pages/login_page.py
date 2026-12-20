from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):
    LOGIN_LINK = (By.CSS_SELECTOR, "a.ico-login")
    EMAIL_INPUT = (By.ID, "Email")
    PASSWORD_INPUT = (By.ID, "Password")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "input.login-button")
    LOGOUT_LINK = (By.CSS_SELECTOR, "a.ico-logout")
    ACCOUNT_EMAIL_LINK = (By.CSS_SELECTOR, "div.header-links a.account")
    # новый локатор для теста с ошибкой авторизации
    ERROR_MESSAGE = (By.CSS_SELECTOR, "div.validation-summary-errors")

    def open_login_page(self):
        self.click(self.LOGIN_LINK)

    def login(self, email, password):
        self.open_login_page()
        self.fill(self.EMAIL_INPUT, email)
        self.fill(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BUTTON)

    def is_logout_displayed(self):
        return self.is_visible(self.LOGOUT_LINK)

    def get_logged_in_email(self):
        return self.get_text(self.ACCOUNT_EMAIL_LINK)

    # новый метод для получения текста ошибки при логине существующего пользователя student33@gmail.com

    def get_error_message(self):
        return self.get_text(self.ERROR_MESSAGE)
from selenium.webdriver.common.by import By
from pages.base_page import BasePage

#  форма регистрации
class RegistrationPage(BasePage):
    REGISTER_LINK = (By.CSS_SELECTOR, "a.ico-register")
    GENDER_MALE = (By.ID, "gender-male")
    GENDER_FEMALE = (By.ID, "gender-female")
    FIRST_NAME_INPUT = (By.ID, "FirstName")
    LAST_NAME_INPUT = (By.ID, "LastName")
    EMAIL_INPUT = (By.ID, "Email")
    PASSWORD_INPUT = (By.ID, "Password")
    CONFIRM_PASSWORD_INPUT = (By.ID, "ConfirmPassword")
    REGISTER_BUTTON = (By.ID, "register-button")
    SUCCESS_MESSAGE = (By.CSS_SELECTOR, "div.result")
    CONTINUE_BUTTON = (By.CSS_SELECTOR, "input.register-continue-button")
    LOGOUT_LINK = (By.CSS_SELECTOR, "a.ico-logout")
    ACCOUNT_EMAIL_LINK = (By.CSS_SELECTOR, "div.header-links a.account")

    def open_registration_page(self):
        self.click(self.REGISTER_LINK)

    def register_user(self, first_name, last_name, email, password, gender="female"):
        self.open_registration_page()
        if gender.lower() == "male":
            self.click(self.GENDER_MALE)
        else:
            self.click(self.GENDER_FEMALE)

        self.fill(self.FIRST_NAME_INPUT, first_name)
        self.fill(self.LAST_NAME_INPUT, last_name)
        self.fill(self.EMAIL_INPUT, email)
        self.fill(self.PASSWORD_INPUT, password)
        self.fill(self.CONFIRM_PASSWORD_INPUT, password)
        self.click(self.REGISTER_BUTTON)

    def get_registration_result_text(self):
        return self.get_text(self.SUCCESS_MESSAGE)

    def click_continue(self):
        self.click(self.CONTINUE_BUTTON)

    def is_logout_displayed(self):
        return self.is_visible(self.LOGOUT_LINK)

    def get_logged_in_email(self):
        return self.get_text(self.ACCOUNT_EMAIL_LINK)
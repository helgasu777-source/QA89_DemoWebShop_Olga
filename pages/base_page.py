from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.logger_config import get_logger

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        # Инициализируем логгер с именем текущего класса страницы (например, LoginPage или CartPage)
        self.logger = get_logger(self.__class__.__name__)

    def click(self, locator):
        self.logger.info(f"Клик по элементу: {locator}")
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def fill(self, locator, text):
        self.logger.info(f"Ввод текста '{text}' в поле: {locator}")
        element = self.wait.until(EC.visibility_of_element_located(locator))
        element.clear()
        element.send_keys(text)

    def is_visible(self, locator):
        self.logger.info(f"Проверка видимости элемента: {locator}")
        return self.wait.until(EC.visibility_of_element_located(locator)).is_displayed()

    def is_not_visible(self, locator):
        self.logger.info(f"Ожидание скрытия/исчезновения элемента: {locator}")
        return self.wait.until(EC.invisibility_of_element_located(locator))

    def get_text(self, locator):
        text = self.wait.until(EC.visibility_of_element_located(locator)).text
        self.logger.info(f"Получен текст '{text}' из элемента: {locator}")
        return text

    def get_elements(self, locator):
        self.logger.info(f"Поиск списка элементов: {locator}")
        return self.driver.find_elements(*locator)
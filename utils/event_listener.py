from selenium.webdriver.support.events import AbstractEventListener
from utils.logger_config import get_logger

logger = get_logger("EventListener")

class WebDriverListener(AbstractEventListener):
    def before_navigate_to(self, url, driver):
        logger.info(f"Переход на страницу: {url}")

    def after_navigate_to(self, url, driver):
        logger.info(f"Страница загружена: {url}")

    def before_find(self, by, value, driver):
        logger.info(f"Поиск элемента: ({by}, '{value}')")

    def after_find(self, by, value, driver):
        logger.info(f"Элемент найден: ({by}, '{value}')")

    def before_click(self, element, driver):
        logger.info(f"Клик по элементу: <{element.tag_name}>")

    def after_click(self, element, driver):
        logger.info("Клик выполнен успешно")

    def before_change_value_of(self, element, driver):
        logger.info(f"Ввод/очистка значения в поле <{element.tag_name}>")

    def after_change_value_of(self, element, driver):
        logger.info("Значение в поле изменено")

    def on_exception(self, exception, driver):
        logger.error(f"Исключение WebDriver: {exception}")
import os
from datetime import datetime
import pytest
from selenium import webdriver
from selenium.webdriver.support.events import EventFiringWebDriver
from utils.event_listener import WebDriverListener
from utils.logger_config import get_logger

logger = get_logger("Conftest")


@pytest.fixture(scope="session")
def base_url():
    # Базовый URL сайта создается один раз на всю сессию тестирования.
    return "https://demowebshop.tricentis.com/"


@pytest.fixture(scope="function")
def driver(base_url):

    #ИИ: scope='function': для каждого теста запускается чистый изолированный браузер.Благодаря этому падение одного теста (и сессия авторизации/корзины) не влияет на остальные.

    logger.info("=== Инициализация браузера для нового теста ===")
    raw_driver = webdriver.Chrome()
    raw_driver.maximize_window()
    raw_driver.implicitly_wait(10)

    # ИИ: Оборачиваем драйвер в EventFiringWebDriver с нашим слушателем
    ef_driver = EventFiringWebDriver(raw_driver, WebDriverListener())
    ef_driver.get(base_url)

    yield ef_driver

    logger.info("=== Закрытие браузера после теста ===")
    ef_driver.quit()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    # ИИ: Хук для отслеживания статуса выполнения теста и создания скриншота при падении.
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        driver_fixture = item.funcargs.get("driver")
        if driver_fixture is not None:
            screenshots_dir = os.path.join(os.path.dirname(__file__), "screenshots")
            os.makedirs(screenshots_dir, exist_ok=True)

            timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            screenshot_name = f"{item.name}_{timestamp}.png"
            screenshot_path = os.path.join(screenshots_dir, screenshot_name)

            driver_fixture.save_screenshot(screenshot_path)
            logger.error(f"Тест '{item.name}' FAILED!!! Скриншот сохранен: {screenshot_path}")
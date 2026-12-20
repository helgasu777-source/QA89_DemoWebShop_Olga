
from faker import Faker
from pages.login_page import LoginPage
from pages.login_page import LoginPage
from utils.logger_config import get_logger  # 1. Импорт функции настройки логгера

logger = get_logger(__name__)  # 2. Создание объекта логгера для этого файла
fake = Faker()  # для тестирования логина пользователя student33@gmail.com с неверным паролем

#REGISTERED_EMAIL = "student33@gmail.com" - тест пройдет успешно. Т.к данный пользователь ранее успешно зарегистрирован на сайте
#WRONG_PASSWORD = "WrongPassword123!" - пароль заведомо ложный, суть проверки сохранена

REGISTERED_EMAIL = "student3300log@gmail.com" # емейл заведомо ложный, в системе нет зарегистрированного данного пользователя ожидается, что тест упадет
WRONG_PASSWORD = "WrongPassword123!"

def test_login_with_nonexistent_email(driver):
    logger.info("Запуск теста авторизации с несуществующим email")
    login_page = LoginPage(driver)
    nonexistent_email = fake.unique.email()

    login_page.login(nonexistent_email, WRONG_PASSWORD)

    error_text = login_page.get_error_message()
    assert "Login was unsuccessful." in error_text, "Не отображается общее сообщение об ошибке входа"
    assert "No customer account found" in error_text, f"Ожидалась ошибка о ненайденном аккаунте, получено: {error_text}"

def test_login_with_wrong_password(driver):
    logger.info("Запуск теста авторизации с неверным паролем для student33@gmail.com")
    login_page = LoginPage(driver)

    login_page.login(REGISTERED_EMAIL, WRONG_PASSWORD)

    error_text = login_page.get_error_message()
    assert "Login was unsuccessful." in error_text, "Не отображается общее сообщение об ошибке входа"
    assert "The credentials provided are incorrect" in error_text, f"Ожидалась ошибка о неверном пароле, получено: {error_text}"

def test_positive_login(driver):
    logger.info("Запуск позитивного теста авторизации")
    login_page = LoginPage(driver)
    test_email = "student2@gmail.com"

    login_page.login(test_email, "Q1w2e3r4t5*")

    assert login_page.is_logout_displayed(), "Кнопка Log out не отображается после авторизации"
    assert login_page.get_logged_in_email() == test_email, "В шапке отображается неверный email"




    # заведомо ложный падающий тест для 100% проверки логирования и создания скрина

def test_intentional_failure_for_screenshot(driver):
    logger.info("Запуск ложного теста")
    assert "Несуществующий заголовок страницы" in driver.title, (
        "Ожидаемое падение теста: заголовок страницы не совпадает"
    )
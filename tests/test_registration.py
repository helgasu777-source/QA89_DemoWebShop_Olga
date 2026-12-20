from faker import Faker
from pages.registration_page import RegistrationPage

fake = Faker()

def test_positive_registration(driver):
    reg_page = RegistrationPage(driver)
    email = fake.unique.email()

    reg_page.register_user(
        first_name=fake.first_name(),
        last_name=fake.last_name(),
        email=email,
        password="Password123!"
    )

    # 1. Проверка сообщения об успешной регистрации нового пользователя
    assert "Your registration completed" in reg_page.get_registration_result_text()

    # 2. Нажатие на кнопку Continue
    reg_page.click_continue()

    # 3. Проверка автоматической авторизации: отображение Log out и email в шапке
    assert reg_page.is_logout_displayed(), "Кнопка Log out не отображается после регистрации"
    assert reg_page.get_logged_in_email() == email, "В шапке отображается неверный email пользователя"

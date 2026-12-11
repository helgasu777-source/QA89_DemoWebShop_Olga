from pages.login_page import LoginPage

def test_positive_login(driver):
    login_page = LoginPage(driver)
    test_email = "student2@gmail.com"

    login_page.login(test_email, "Q1w2e3r4t5*")

    assert login_page.is_logout_displayed(), "Кнопка Log out не отображается после авторизации"
    assert login_page.get_logged_in_email() == test_email, "В шапке отображается неверный email"
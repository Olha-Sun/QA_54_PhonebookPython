from faker import Faker

from pages.registration_page import RegistrationPage

fake = Faker()

VALID_EMAIL = "manuel@gmail.com"
VALID_PASSWORD = "Manuel12345$"
INVALID_EMAIL = "manuel5gmail.com"
INVALID_PASSWORD = "Manuel12345"


def test_registration_success(driver):
    registration_page = RegistrationPage(driver)
    registration_page.open_registration_page()
    # Генерируем уникальный email для каждой новой регистрации
    registration_page.fill_email_field(fake.email())
    registration_page.fill_password_field(VALID_PASSWORD)
    registration_page.click_on_registration_button()

    assert registration_page.is_sign_out_displayed()


def test_registration_with_invalid_email(driver):
    registration_page = RegistrationPage(driver)
    registration_page.open_registration_page()
    registration_page.fill_email_field(INVALID_EMAIL)
    registration_page.fill_password_field(VALID_PASSWORD)
    registration_page.click_on_registration_button()

    assert "Wrong email or password format" in registration_page.get_alert_text()
    registration_page.accept_alert()


def test_registration_with_invalid_password(driver):
    registration_page = RegistrationPage(driver)
    registration_page.open_registration_page()
    # Используем валидный по формату email, чтобы проверялся именно пароль
    registration_page.fill_email_field(fake.email())
    registration_page.fill_password_field(INVALID_PASSWORD)
    registration_page.click_on_registration_button()

    assert "Wrong email or password format" in registration_page.get_alert_text()
    registration_page.accept_alert()


def test_registration_existed_user(driver):
    registration_page = RegistrationPage(driver)
    registration_page.open_registration_page()
    registration_page.fill_email_field(VALID_EMAIL)
    registration_page.fill_password_field(VALID_PASSWORD)
    registration_page.click_on_registration_button()

    assert registration_page.get_alert_text() == "User already exist"
    registration_page.accept_alert()

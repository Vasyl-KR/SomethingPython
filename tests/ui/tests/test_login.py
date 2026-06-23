import allure
import pytest

from tests.ui.pages.login_page import LoginPage


@allure.suite("UI")
@allure.feature("Login")
class TestLogin:
    @allure.tag("Smoke")
    @allure.title("Login page title is correct")
    def test_login_page_has_correct_title(self, driver):
        page = LoginPage(driver)
        page.open()
        assert "demosite" in page.page_title.lower()

    @allure.title("Login with invalid credentials shows error")
    def test_login_with_invalid_credentials_shows_error(self, driver):
        page = LoginPage(driver)
        page.open()
        page.login("invalid_user", "invalid_pass")
        assert page.get_error_message() != ""

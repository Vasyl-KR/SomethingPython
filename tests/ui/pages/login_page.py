from selenium.webdriver.common.by import By

from tests.core.helpers.config_reader import ConfigReader
from tests.core.pages.base_page import BasePage


class LoginPage(BasePage):
    _USERNAME_INPUT = (By.ID, "userName")
    _PASSWORD_INPUT = (By.ID, "password")
    _LOGIN_BUTTON = (By.ID, "login")
    _ERROR_MESSAGE = (By.ID, "name")

    def open(self) -> None:
        self._navigate_to(ConfigReader.base_ui_url() + "/login")

    def enter_username(self, username: str) -> None:
        self._wait_for_element(self._USERNAME_INPUT).send_keys(username)

    def enter_password(self, password: str) -> None:
        self._wait_for_element(self._PASSWORD_INPUT).send_keys(password)

    def click_login(self) -> None:
        self._click(self._LOGIN_BUTTON)

    def login(self, username: str, password: str) -> None:
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()

    def get_error_message(self) -> str:
        return self._wait_for_element(self._ERROR_MESSAGE).text

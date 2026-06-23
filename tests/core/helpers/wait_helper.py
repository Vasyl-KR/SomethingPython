from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

from tests.core.helpers.config_reader import ConfigReader


class WaitHelper:
    @staticmethod
    def wait_for_element(driver, locator, timeout: int = None):
        t = timeout or ConfigReader.default_timeout_seconds()
        return WebDriverWait(driver, t).until(EC.presence_of_element_located(locator))

    @staticmethod
    def wait_for_element_to_disappear(driver, locator, timeout: int = None) -> bool:
        t = timeout or ConfigReader.default_timeout_seconds()
        try:
            WebDriverWait(driver, t).until(EC.invisibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    @staticmethod
    def wait_for_element_to_be_clickable(driver, locator, timeout: int = None):
        t = timeout or ConfigReader.default_timeout_seconds()
        return WebDriverWait(driver, t).until(EC.element_to_be_clickable(locator))

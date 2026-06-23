from selenium.common.exceptions import ElementClickInterceptedException

from tests.core.helpers.wait_helper import WaitHelper


class BasePage:
    def __init__(self, driver):
        self._driver = driver

    def _wait_for_element(self, locator, timeout: int = None):
        return WaitHelper.wait_for_element(self._driver, locator, timeout)

    def _wait_for_clickable(self, locator, timeout: int = None):
        return WaitHelper.wait_for_element_to_be_clickable(self._driver, locator, timeout)

    def _click(self, locator) -> None:
        element = self._wait_for_clickable(locator)
        self._driver.execute_script("arguments[0].scrollIntoView({block:'center'});", element)
        try:
            element.click()
        except ElementClickInterceptedException:
            self._driver.execute_script("arguments[0].click();", element)

    def _navigate_to(self, url: str) -> None:
        self._driver.get(url)

    @property
    def page_title(self) -> str:
        return self._driver.title

    @property
    def current_url(self) -> str:
        return self._driver.current_url

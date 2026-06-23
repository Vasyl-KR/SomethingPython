import allure
import pytest

from tests.core.clients.api_client import ApiClient
from tests.core.drivers.driver_factory import DriverFactory
from tests.core.drivers.driver_manager import DriverManager
from tests.core.helpers.config_reader import ConfigReader
from tests.core.helpers.log import Log


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)


@pytest.fixture
def driver(request):
    Log.info(f"[TEST START] {request.node.nodeid}")
    drv = DriverFactory.create_driver()
    drv.maximize_window()
    drv.set_page_load_timeout(30)
    DriverManager.set_driver(drv)
    yield drv
    rep = getattr(request.node, "rep_call", None)
    status = "PASSED" if rep and rep.passed else "FAILED"
    Log.info(f"[TEST END] {request.node.nodeid} — {status}")
    if rep and rep.failed:
        screenshot = drv.get_screenshot_as_png()
        allure.attach(screenshot, name="Screenshot on failure", attachment_type=allure.attachment_type.PNG)
    DriverManager.quit_driver()


@pytest.fixture(scope="class")
def api(request):
    Log.info(f"[SUITE START] {request.node.nodeid}")
    client = ApiClient(ConfigReader.base_api_url())
    yield client
    Log.info(f"[SUITE END] {request.node.nodeid}")
    client.close()

import threading

_local = threading.local()


class DriverManager:
    @staticmethod
    def set_driver(driver) -> None:
        _local.driver = driver

    @staticmethod
    def get_driver():
        if not hasattr(_local, "driver") or _local.driver is None:
            raise RuntimeError("WebDriver not initialized for this thread")
        return _local.driver

    @staticmethod
    def quit_driver() -> None:
        if hasattr(_local, "driver") and _local.driver:
            _local.driver.quit()
            _local.driver = None

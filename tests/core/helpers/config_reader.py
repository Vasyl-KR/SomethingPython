import json
import os
from pathlib import Path

_config_path = Path(__file__).parent.parent.parent / "config" / "settings.json"
with open(_config_path) as _f:
    _config = json.load(_f)


def _get(key, default=None):
    env_val = os.environ.get(key)
    if env_val is not None:
        return env_val
    return _config.get(key, default)


class ConfigReader:
    @staticmethod
    def base_ui_url() -> str:
        return _get("BaseUiUrl", "https://demoqa.com")

    @staticmethod
    def base_api_url() -> str:
        return _get("BaseApiUrl", "https://demoqa.com")

    @staticmethod
    def headless_browser() -> bool:
        val = _get("HeadlessBrowser", False)
        if isinstance(val, str):
            return val.lower() == "true"
        return bool(val)

    @staticmethod
    def default_timeout_seconds() -> int:
        return int(_get("DefaultTimeoutSeconds", 10))

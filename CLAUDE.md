# CLAUDE.md

This file provides guidance to Claude Code when working with code in this repository.

## Project Overview

Python test automation framework for UI (Selenium + Chrome) and API (requests) testing using pytest and Allure reporting. Targets the DemoQA site/API as the reference application. This is a Python port of the .NET `Something` project.

## Common Commands

```bash
# Install dependencies
pip install -r requirements.txt

# Run all tests
pytest

# Run a single test by name
pytest tests/ui/tests/test_login.py::TestLogin::test_login_page_has_correct_title

# Run tests by marker
pytest -m smoke

# Run only UI tests
pytest tests/ui/

# Run only API tests
pytest tests/api/

# View Allure report (requires Allure CLI)
allure serve allure-results
```

## CI / GitHub Actions

Workflow: `.github/workflows/tests.yml`
- Triggers: push/PR to `main` and manual (`workflow_dispatch`)
- Runs tests headless (`HeadlessBrowser=true` env var)
- Publishes Allure report to GitHub Pages after each run

## Architecture

```
tests/
├── config/settings.json          # BaseUiUrl, BaseApiUrl, HeadlessBrowser, DefaultTimeoutSeconds
├── core/
│   ├── drivers/
│   │   ├── driver_factory.py     # Creates Chrome WebDriver with options
│   │   └── driver_manager.py     # Thread-local WebDriver storage
│   ├── clients/api_client.py     # requests.Session wrapper with typed GET/POST/PUT/DELETE + logging
│   ├── pages/base_page.py        # Base POM class with wait helpers and safe click
│   └── helpers/
│       ├── config_reader.py      # Static typed access to settings.json + env var overrides
│       ├── wait_helper.py        # WebDriverWait wrappers
│       └── log.py                # loguru wrapper — console + rolling daily file (logs/)
├── ui/
│   ├── pages/                    # Page Object Model classes (extend BasePage)
│   └── tests/                    # UI test classes (use `driver` fixture)
└── api/
    ├── models/                   # Dataclass DTOs with from_dict() factory methods
    └── tests/                    # API test classes (use `api` fixture)
conftest.py                       # pytest fixtures: `driver` (function scope), `api` (class scope)
```

### Key conventions

- **UI tests** use the `driver` fixture from `conftest.py` — WebDriver is set up and torn down automatically.
- **API tests** use the `api` fixture from `conftest.py` — `ApiClient` is shared per class.
- **Page classes** inherit `BasePage` and receive the WebDriver via constructor. Use `_wait_for_element(locator)` / `_wait_for_clickable(locator)` rather than direct `find_element` calls.
- **Clicking elements** — use `_click(locator)` from `BasePage`. It scrolls into view and falls back to JS click if an overlay intercepts.
- **Logging** — use `Log.info()`, `Log.debug()`, `Log.warning()`, `Log.error()` anywhere. Logs go to console and a rolling daily file under `logs/`.
- **Config** is read via `ConfigReader` static methods; any value can be overridden via environment variable (e.g. `HeadlessBrowser=true` in CI).
- **Allure attributes** — use `@allure.suite()`, `@allure.feature()`, `@allure.tag()`, `@allure.title()` on classes/methods. Results go to `allure-results/`.
- **ChromeDriver** is auto-managed by `webdriver-manager` — no manual binary needed.
- **Screenshot on failure** is captured automatically by the `driver` fixture and attached to Allure.

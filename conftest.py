import os
import pytest
from dotenv import load_dotenv

# Load environment-specific .env file before any fixture or test runs.
# Set ENV=prod or ENV=stage to load a different config file.
_env = os.getenv("ENV", "test")
_env_file = os.path.join(os.path.dirname(__file__), "config", f".env.{_env}")
load_dotenv(dotenv_path=_env_file, override=False)


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    # Attaches the call outcome to the test item so fixtures can read pass/fail state.
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)


# Re-export fixtures here so pytest auto-discovers them without explicit imports in test files.
from src.fixtures.pages_fixture import playwright_instance, browser, ui_context, ui_page, pages
from src.fixtures.api_fixture import api_client

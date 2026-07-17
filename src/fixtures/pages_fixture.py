import os
import pytest
from playwright.sync_api import sync_playwright

from src.pages.home_page import HomePage
from src.pages.signin_page import SignInPage
from src.pages.experience_popup import ExperiencePopup


@pytest.fixture(scope="session")
def playwright_instance():
    with sync_playwright() as playwright:
        yield playwright


@pytest.fixture(scope="session")
def browser(playwright_instance):
    headless = os.getenv("HEADLESS", "true").strip().lower() in {"1", "true", "yes"}
    browser = playwright_instance.chromium.launch(headless=headless, args=["--disable-http2"])
    yield browser
    browser.close()


@pytest.fixture(scope="function")
def ui_context(browser):
    context = browser.new_context(ignore_https_errors=True)
    yield context
    context.close()


@pytest.fixture(scope="function")
def ui_page(ui_context, request):
    page = ui_context.new_page()
    yield page
    rep_call = getattr(request.node, "rep_call", None)
    if rep_call and rep_call.failed:
        screenshot_dir = os.path.join("results", "screenshots")
        os.makedirs(screenshot_dir, exist_ok=True)
        safe_name = request.node.name.replace("/", "_").replace(":", "_")
        page.screenshot(path=os.path.join(screenshot_dir, f"{safe_name}.png"), full_page=True)


@pytest.fixture(scope="function")
def pages(ui_page):
    home = HomePage(ui_page)
    signin = SignInPage(ui_page)
    return {
        "page": ui_page,
        "home": home,
        "signin": signin,
        "experience_popup": ExperiencePopup(ui_page),
        "base_url": os.getenv("BASE_URL", "https://www.kroger.com/"),
    }

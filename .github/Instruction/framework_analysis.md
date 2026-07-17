# Framework Analysis — Playwright Python (Kroger Automation)

_Generated: 2026-06-03_

---

## What Is Done

| Area | Status | Notes |
|---|---|---|
| Project directory structure | Done | `test/`, `src/pages/`, `src/fixtures/`, `src/helpers/`, `config/`, `results/` all present |
| Browser fixture | Done | Session-scoped, headless toggle via `HEADLESS` env var, HTTP/2 disabled |
| Context + Page fixtures | Done | Function-scoped context and page — correct isolation per test |
| Page Object Model | Done | `HomePage` and `SignInPage` defined with typed `Locator` attributes |
| `pages` composite fixture | Done | Returns dict of page objects keyed by name |
| API client (`ApiClient`) | Done | Full CRUD, retry policy, connection pool, configurable timeout |
| API fixture | Done | Session-scoped `api_client`, pulls base URL/timeout/retries from env |
| pytest markers | Done | `api`, `positive`, `negative`, `login` registered in `pytest.ini` |
| Multi-env config files | Done | `.env.test`, `.env.stage`, `.env.prod` present (gitignored) |
| Login test file | Done (partial) | Two test cases exist — structure is correct, assertions missing |
| API integration test | Done | `GET /posts/1` and `POST /posts` against jsonplaceholder — assertions present |

---

## What Is Pending / Broken

### 1. No `conftest.py` — fixtures won't auto-discover

Every test file manually imports fixtures with:
```python
from src.fixtures.pages_fixture import pages
```
This is an anti-pattern. pytest discovers fixtures automatically only when they are registered in a `conftest.py`. Without it, fixtures must be imported explicitly — and `@pytest.mark.usefixtures("pages")` won't work unless the fixture is visible.

### 2. `sys.path.insert` hack in every test file

`test/login_scenario_test.py:3`, `test/sample_test.py:3` — This is a workaround for an import resolution issue. The proper fix is adding `pythonpath = .` to `pytest.ini`.

### 3. No `.env` file loading — credentials never load

The config files exist and are gitignored, but nothing in the code calls `load_dotenv()`. Tests fall back to placeholder strings like `"your_prod_username"`. The `python-dotenv` package is listed in the instruction doc but never wired in.

### 4. Missing assertions in both login tests

`test/login_scenario_test.py:22` and `line 39` both end with `# Add assertions here`. These tests currently validate nothing after the login action — they will always pass regardless of whether login succeeded or failed.

### 5. Suspicious locator for password field

`src/pages/signin_page.py:8`:
```python
self.password_input: Locator = page.locator('#forgotPassword')
```
The element ID `forgotPassword` almost certainly maps to a "Forgot Password" link, not the password input. This will likely cause tests to fill the wrong field. Needs verification against the live page.

### 6. `sample_scenario_test.py` is unfinished template code

`test/sample_scenario_test.py` still points to `playwright.dev` and uses the default `page` fixture from pytest-playwright — inconsistent with the rest of the framework which uses the custom `pages` fixture.

### 7. No `requirements.txt` or `pyproject.toml`

No dependency lockfile exists. Other developers cannot reproduce the environment reliably.

### 8. No report configuration in `pytest.ini`

The framework instructions call for HTML, XML, and JSON output, but `pytest.ini` only has marker definitions. Report flags must be passed manually each run.

### 9. `hello.py` leftover

`hello.py` is a `print("Hello, World!")` placeholder that should be removed.

---

## Suggested Enhancements

### Priority 1 — Must Fix (blocks test execution correctness)

| Enhancement | File(s) to change |
|---|---|
| Add `conftest.py` at root with fixture registration + `load_dotenv()` | New: `conftest.py` |
| Add `pythonpath = .` to `pytest.ini` to remove `sys.path` hacks | `pytest.ini` |
| Wire `load_dotenv()` to pick the right `.env` file based on `ENV` variable | `conftest.py` |
| Fix password locator (`#forgotPassword` → correct ID) | `src/pages/signin_page.py` |
| Add post-login assertions (account icon visible, welcome text, URL change) | `test/login_scenario_test.py` |
| Add negative login assertion (error message element visible) | `test/login_scenario_test.py` |

### Priority 2 — Should Have (framework maturity)

| Enhancement | Description |
|---|---|
| `requirements.txt` | Lock `playwright`, `pytest`, `pytest-html`, `pytest-xdist`, `python-dotenv`, `requests` |
| Report config in `pytest.ini` | Add `addopts = --html=results/report.html --junitxml=results/report.xml` |
| Screenshot on failure | Add a `ui_page` fixture finalizer that captures `page.screenshot()` when the test fails |
| Base URL in fixture | Move `BASE_URL` resolution into `pages_fixture.py` instead of each test reading it individually |
| Complete or delete `sample_scenario_test.py` | Either convert it to a real Kroger test or remove it |

### Priority 3 — Nice to Have (scale and coverage)

| Enhancement | Description |
|---|---|
| More page objects | `AccountPage`, `SearchPage`, `CartPage`, `CheckoutPage` as testing grows |
| API auth helper | If Kroger has an API, add token acquisition and auth header injection to `ApiClient` |
| Parallel execution | Add `-n auto` to `addopts` in `pytest.ini` once tests are stable |
| Allure reporting | Replace `pytest-html` with Allure for richer history, trend charts, and step-level screenshots |
| Data-driven login tests | Use `@pytest.mark.parametrize` for multiple invalid credential combinations (empty, special chars, SQL injection attempts) |
| CI/CD pipeline | Add a GitHub Actions workflow that runs tests on push with environment secrets |

---

## Summary

The framework skeleton is solid — POM structure, fixture layering, API client, and marker strategy are all well-designed. The two biggest gaps blocking real test value are:

- **(a) No `.env` loading** so credentials never flow in
- **(b) No post-action assertions** making tests pass vacuously

Those two issues are the first things worth tackling before expanding test coverage.

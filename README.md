# Playwright Python UI Automation Framework

UI and API automation framework built with Playwright + pytest, following the Page Object Model pattern.

---

## Project Structure

```
.
├── config/                  # Environment variable files
│   ├── .env.test
│   ├── .env.stage
│   └── .env.prod
├── src/
│   ├── pages/               # Page Object Models
│   │   ├── home_page.py
│   │   └── signin_page.py
│   ├── fixtures/            # Pytest fixtures (browser, pages, api client)
│   │   ├── pages_fixture.py
│   │   └── api_fixture.py
│   └── helpers/             # Shared utilities
│       └── api_client.py
├── test/                    # Test scenarios
│   ├── login_scenario_test.py
│   ├── rest_call_integration_test.py
│   ├── sample_scenario_test.py
│   └── sample_test.py
├── results/                 # Generated reports (HTML, XML, screenshots)
├── conftest.py
├── pytest.ini
└── requirements.txt
```

---

## Setup

### 1. Create and activate a virtual environment

```bash
python3 -m venv venv
```

macOS / Linux:
```bash
source venv/bin/activate
```

Windows:
```cmd
venv\Scripts\activate
```

### 2. Install dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 3. Install Playwright browsers

```bash
playwright install
```

> If you get `command not found`, make sure the virtual environment is active and run `pip show playwright` to confirm installation.

### 4. Configure environment variables

Copy the appropriate config file for your target environment and fill in the required values:

```
config/.env.test    ← used by default
config/.env.stage
config/.env.prod
```

Required variables:

| Variable            | Description                                  |
|---------------------|----------------------------------------------|
| `BASE_URL`          | Base URL of the application under test       |
| `USERNAME`          | Valid login email address                    |
| `PASSWORD`          | Valid login password                         |
| `INCORRECT_PASSWORD`| Invalid password for negative login tests    |
| `HEADLESS`          | `true` to run headless, `false` for headed   |
| `API_BASE_URL`      | Base URL for API tests                       |
| `API_TIMEOUT`       | Request timeout in seconds (default: 30)     |
| `API_RETRIES`       | Number of retries on failure (default: 3)    |
| `API_BACKOFF_FACTOR`| Retry backoff multiplier (default: 0.3)      |

---

## Running Tests

The active environment is controlled by the `ENV` variable (defaults to `test`):

```bash
ENV=test pytest      # uses config/.env.test  (default)
ENV=stage pytest     # uses config/.env.stage
ENV=prod pytest      # uses config/.env.prod
```

### Run all tests

```bash
pytest
```

### Run a specific test file

```bash
pytest test/login_scenario_test.py
pytest test/rest_call_integration_test.py
```

### Run a single test by name

```bash
pytest test/login_scenario_test.py::test_successful_login
pytest test/login_scenario_test.py::test_login_with_wrong_password
pytest test/login_scenario_test.py::test_login_with_valid_email_only
```

### Run by marker

```bash
pytest -m login       # all login UI tests
pytest -m positive    # positive test cases only
pytest -m negative    # negative test cases only
pytest -m api         # API integration tests only
```

Combine markers:

```bash
pytest -m "login and negative"   # negative login tests
pytest -m "not api"              # exclude API tests
```

### Run in headed mode (visible browser)

Set `HEADLESS=false` in your `.env` file, or override inline:

```bash
HEADLESS=false pytest test/login_scenario_test.py
```

### Run in parallel

```bash
pytest -n 4          # 4 parallel workers (requires pytest-xdist)
pytest -n auto       # use all available CPU cores
```

---

## Test Inventory

### Login UI Tests — `test/login_scenario_test.py`

| ID     | Test function                      | Markers            | Description                                                      |
|--------|------------------------------------|--------------------|------------------------------------------------------------------|
| UI-001 | `test_successful_login`            | `positive, login`  | Valid credentials → redirected home, account nav button visible  |
| UI-002 | `test_login_with_wrong_password`   | `negative, login`  | Valid email + wrong password → authentication error displayed    |
| UI-003 | `test_login_with_valid_email_only` | `negative, login`  | Valid email + no password → "Password is required" validation    |

### API Integration Tests — `test/rest_call_integration_test.py`

| Test function         | Markers | Description                              |
|-----------------------|---------|------------------------------------------|
| `test_get_post_by_id` | `api`   | GET /posts/1 returns 200 with correct id |
| `test_create_post`    | `api`   | POST /posts returns 201 with correct body|

---

## Reports

Reports are generated automatically after each run into the `results/` folder:

| File                     | Format   | Description           |
|--------------------------|----------|-----------------------|
| `results/report.html`    | HTML     | Human-readable report |
| `results/report.xml`     | JUnit XML| CI/CD compatible      |
| `results/screenshots/`   | PNG      | Captured on test failure (named after the failing test) |

Open the HTML report:

```bash
open results/report.html       # macOS
start results/report.html      # Windows
xdg-open results/report.html   # Linux
```

---

## Parallel Execution

Install `pytest-xdist` (already in `requirements.txt`) and pass `-n`:

```bash
pytest -n 4 -m login     # run login tests across 4 workers
```

> Note: each worker gets its own browser context, so tests are fully isolated.

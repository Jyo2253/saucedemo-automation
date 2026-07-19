# SauceDemo Automation Framework

Automated UI regression suite for [saucedemo.com](https://www.saucedemo.com/), built with Python, Selenium WebDriver, and PyTest using the Page Object Model (POM).

## Architecture

- `pages/` — Page Object classes (one per screen). All locators and interactions live here, isolated from test logic.
- `tests/` — Test cases only. Each test reads like a user scenario, not a locator lookup.
- `tests/conftest.py` — Shared `driver` fixture (headless Chrome via webdriver-manager) and a hook that auto-captures a screenshot on any test failure.

## Coverage

- **Login** (`test_login.py`): standard user happy path, locked-out user, and 4 parametrized invalid-credential cases.
- **Inventory & cart** (`test_inventory_and_cart.py`): price/name sorting, cart badge count on add/remove.
- **Checkout** (`test_checkout.py`): required-field validation, item total vs. tax vs. grand total math, and full checkout to confirmation.

**13 test cases** across 3 files, 5 page objects (Login, Inventory, Cart, Checkout Info, Checkout Review).

## Setup

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

Requires Google Chrome installed locally — `webdriver-manager` handles the matching ChromeDriver automatically.

## Run

```bash
pytest
```

Generates `reports/report.html` (self-contained, open directly in a browser). Any failure also drops a timestamped screenshot in `reports/screenshots/`.

Run a single file: `pytest tests/test_login.py`
Run without headless (to watch it run): remove `--headless=new` in `tests/conftest.py`.

## Notes

`secret_sauce` is SauceDemo's publicly documented shared password for all its demo accounts — not a real credential.

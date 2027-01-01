# SauceDemo Automated UI Testing

An automated UI testing project for [SauceDemo](https://www.saucedemo.com/) using **Python, Playwright, and Pytest**. This project validates key user workflows, including login, shopping cart operations, and checkout.

## Technologies Used

- Python
- Playwright
- Pytest
- pytest-html
- Page Object Model (POM)

## Project Structure

```text
saucedemo-automation/
│
├── pages/
│   ├── __init__.py
│   ├── login_page.py
│   ├── inventory_page.py
│   └── checkout_page.py
│
├── tests/
│   ├── __init__.py
│   ├── test_login.py
│   ├── test_cart.py
│   └── test_checkout.py
│
├── reports/
│   └── report.html
│
├── requirements.txt
└── README.md
```

## Automated Test Scenarios

### Login Testing
- Verify login page elements.
- Verify successful login with valid credentials.
- Verify error handling with invalid credentials.
- Verify error handling with empty login fields.

### Shopping Cart Testing
- Add a product to the cart.
- View the shopping cart.
- Remove a product from the cart.

### Checkout Testing
- Complete the checkout process successfully.
- Verify validation when checkout information is empty.

## Installation and Setup

**1. Clone the repository**

```bash
git clone <your-github-repository-url>
cd saucedemo-automation
```

**2. Install dependencies**

```bash
pip install -r requirements.txt
```

**3. Install Playwright browser**

```bash
playwright install chromium
```

## Running the Tests

Run the complete test suite:

```bash
python -m pytest tests/
```

## Generate HTML Test Report

```bash
python -m pytest tests/ --html=reports/report.html --self-contained-html
```

Open `reports/report.html` in a browser to view the test results.

## Test Execution Results

- **Total automated tests:** 9
- **Passed:** 9
- **Failed:** 0
- **Skipped:** 0
- **Consecutive successful runs:** 3

The suite was executed three consecutive times, with all nine tests passing on each run.

A negative login scenario was also tested, and an intentionally incorrect assertion was confirmed to fail as expected.

## Testing Approach

This project follows the **Page Object Model (POM)** to separate page-specific locators and actions from test cases. Playwright locators and assertions are used to improve test reliability and maintainability.

---

**Project:** SauceDemo Automated UI Testing  
**Purpose:** QA Internship – Automated UI Testing Task
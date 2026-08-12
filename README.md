# Playwright + Pytest Hybrid Automation Framework


![Python](https://img.shields.io/badge/Python-3.11-blue)
![Pytest](https://img.shields.io/badge/Pytest-Framework-green)
![Playwright](https://img.shields.io/badge/Playwright-brightgreen)
![Allure](https://img.shields.io/badge/Reporting-Allure-orange)


A lightweight UI automation framework built with Playwright and Pytest, 
using Page Object Model, cross-browser execution, and Allure reporting.

## Tech Stack

- **Playwright** (Python, sync API)
- **Pytest**
- **Allure Report**


## Project Structure

```
├── Config/
│   └── config.yaml
├── Constants/
│   └── constants.py
├── Pages/
│   ├── BasePage.py 
│   └── LoginPage.py
├── Tests/
│   └── UI/
│         ├── base_test.py
│         └── test_LoginPage.py
├── Reports/
│   └── allure_Report/
│       └── allure-report.png
├── Utilities/
│   └── config_reader.py
├── conftest.py
├── pytest.ini
└── requirements.txt
```

## 📊 Test Reporting (Allure)

![Allure Report](Reports/allure_Report/allure-report.png)

## Test Coverage

- Successful login
- Login page title validation
- Forgot-password link visibility
- Required-field validation (username, password, both blank)
- Invalid credentials error message


## Setup

```

git clone https://github.com/swatijanapana/<repo-name>.git
cd <Playwright-pytest-hybrid-framework-ui-api>
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
playwright install
pytest

```
## Author
Swati J
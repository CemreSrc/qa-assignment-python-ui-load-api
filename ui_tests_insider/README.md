# QA Engineer UI Automation – Insider
Author: **Cemre Sarıca**

This project contains a UI test automation suite for the Insider careers flow, implemented in Python using Selenium and Pytest with the Page Object Model (POM) pattern.

## Stack
- Python
- Selenium WebDriver
- Pytest
- Webdriver-Manager
- Page Object Model (POM)

## Scenario
- Open https://useinsider.com/
- Navigate: Company → Careers
- Verify main blocks on Careers page (Locations, Teams, Life at Insider)
- Navigate to Quality Assurance careers
- Click "See all QA jobs"
- Filter jobs by:
  - Location: Istanbul, Turkey
  - Department: Quality Assurance
- Verify that:
  - Filtered job list is not empty
  - Each job entry contains "Quality Assurance" and "Istanbul"
- Click "View Role" for the first job and verify redirect to Lever application page

## Features
- Browser parameterization via `--browser` (Chrome or Firefox)
- Automatic screenshot capture on test failure (stored under `screenshots/`)
- Reusable page objects and clear test flow

## How to Run

```bash
pip install -r requirements.txt

# Run with Chrome
pytest -v tests/test_insider_ui.py --browser=chrome

# Run with Firefox
pytest -v tests/test_insider_ui.py --browser=firefox
```


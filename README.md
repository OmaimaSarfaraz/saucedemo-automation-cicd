# SauceDemo Automated Testing — CI/CD Pipeline

## Project Overview

This project automates testing of the SauceDemo demo shopping website using Selenium WebDriver, Python, and Pytest. GitHub Actions runs the automated tests and deploys the HTML test report to GitHub Pages only when tests pass on the main branch.

## Technologies

- Python
- Selenium WebDriver
- Pytest
- pytest-html
- Git and GitHub
- GitHub Actions
- GitHub Pages

## Setup Instructions

Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
cd saucedemo-automation-cicd
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run all tests:

```bash
python -m pytest test/test_saucedemo.py -v
```

Generate the HTML report:

```bash
python -m pytest test/test_saucedemo.py -v --html=reports/report.html --self-contained-html
```

## Automated Test Plan

| Test ID | Test Scenario |
|---|---|
| TC01 | Valid login |
| TC02 | Invalid password |
| TC03 | Add product to cart |
| TC04 | Remove product from cart |
| TC05 | Checkout with missing required information |
| TC06 | Complete valid checkout |
| TC07 | Locked-out user login |
| TC08 | Login and logout |
| TC09 | Verify product detail name and price |
| TC10 | Sort products by price low to high |
| TC11 | Sort product names Z to A |
| TC12 | Add two different products |
| TC13 | Continue shopping and retain cart item |
| TC14 | Verify subtotal, tax, and total |
| TC15 | Cancel checkout and return to cart |

## CI/CD Pipeline

The GitHub Actions workflow:

1. Runs on pushes to main and pull requests targeting main.
2. Sets up Python and Chrome.
3. Installs project dependencies.
4. Executes all 15 automated tests in headless mode.
5. Uploads test reports and failure screenshots as workflow artifacts.
6. Deploys the HTML report to GitHub Pages only after successful tests on main.

## Published Test Report

https://omaimasarfaraz.github.io/saucedemo-automation-cicd/

## Baseline Test Result

- Baseline commit: `55de190afae9fb46e311d042885db38d32f12ce6`
- Tests passed: 15
- Tests failed: 0
- Deployment: Successful

## Failure Demonstration

A deliberately incorrect test assertion will be pushed to main to demonstrate that a failed test job prevents deployment. The previously published successful report should remain available. After restoring the correct assertion, a successful workflow should deploy an updated report.
# MERN Postgres Playwright Tests — Task Manager

Playwright + Python + Pytest + Cucumber/Behave BDD + Page Object Model +
Extent Report. Tests the Task Manager frontend and backend in three
environments: **local**, **SQA** and **UAT** (selected by `TEST_ENV`).

## Structure

```
pages/       Page Objects (login, tasks)
tests/       Pytest suites: test_smoke.py, test_regression.py, test_api.py
features/    Cucumber BDD feature files + step definitions
utils/       config.py (environment URLs), extent_report.py
docs/        ARCHITECTURE.md — 3-repo CI/CD flow, SQA vs UAT
```

## Run locally

```bash
pip install -r requirements.txt
playwright install chromium
cp .env.example .env

TEST_ENV=local pytest -m smoke        # smoke suite
TEST_ENV=local pytest -m regression   # regression suite
TEST_ENV=sqa   pytest -m smoke        # smoke against SQA
TEST_ENV=uat   pytest                 # everything against UAT
behave --tags=@smoke                  # BDD smoke scenarios
```

Extent reports are generated automatically:
`reports/extent-report.html` (Pytest) and
`reports/extent-bdd-report.html` (Behave).

## CI/CD

`.github/workflows/ci-cd.yml` runs on:
- `repository_dispatch` from frontend/backend deploys
  (`run-smoke` after SQA deploy, `run-regression` after UAT deploy)
- manual `workflow_dispatch` (choose environment + suite)
- nightly schedule: regression against SQA
- push/PR: test collection check only (no deployed app needed)

"""Environment-aware configuration.

TEST_ENV selects the target environment:
  local -> BASE_URL / API_URL (localhost defaults)
  sqa   -> SQA_BASE_URL / SQA_API_URL
  uat   -> UAT_BASE_URL / UAT_API_URL
CI sets these from GitHub Actions variables; locally use a .env file.
"""

import os

from dotenv import load_dotenv

load_dotenv()


class Config:
    TEST_ENV = os.getenv("TEST_ENV", "local").lower()

    _URLS = {
        "local": (os.getenv("BASE_URL", "http://localhost:5173"),
                  os.getenv("API_URL", "http://localhost:5000")),
        "sqa": (os.getenv("SQA_BASE_URL", "http://localhost:5173"),
                os.getenv("SQA_API_URL", "http://localhost:5000")),
        "uat": (os.getenv("UAT_BASE_URL", "http://localhost:5173"),
                os.getenv("UAT_API_URL", "http://localhost:5000")),
    }
    BASE_URL, API_URL = _URLS.get(TEST_ENV, _URLS["local"])

    EMAIL = os.getenv("TEST_EMAIL", "demo@example.com")
    PASSWORD = os.getenv("TEST_PASSWORD", "Demo@123")
    HEADLESS = os.getenv("HEADLESS", "true").lower() != "false"

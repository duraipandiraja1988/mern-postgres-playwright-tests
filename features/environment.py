"""Behave hooks: Playwright setup/teardown + Extent Report."""

import os

from playwright.sync_api import sync_playwright

from utils.config import Config
from utils.extent_report import ExtentReport

_extent = ExtentReport(
    title=f"Task Manager BDD Report ({Config.TEST_ENV.upper()})"
)


def before_scenario(context, scenario):
    context.playwright = sync_playwright().start()
    context.browser = context.playwright.chromium.launch(headless=Config.HEADLESS)
    context.browser_context = context.browser.new_context(
        viewport={"width": 1280, "height": 720}
    )
    context.page = context.browser_context.new_page()


def after_scenario(context, scenario):
    if scenario.status == "failed":
        os.makedirs("reports", exist_ok=True)
        context.page.screenshot(
            path=f"reports/{scenario.name.replace(' ', '_')}.png", full_page=True
        )
    context.browser_context.close()
    context.browser.close()
    context.playwright.stop()
    _extent.add_test(
        name=f"{scenario.feature.name}: {scenario.name}",
        status="pass" if scenario.status == "passed" else "fail",
        duration=scenario.duration,
        steps=[f"{s.keyword} {s.name} - {s.status}" for s in scenario.steps],
    )


def after_all(context):
    path = _extent.generate("reports/extent-bdd-report.html")
    print(f"\nExtent BDD report generated: {path}")

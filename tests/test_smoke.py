"""Smoke suite: critical paths, run after every SQA deployment."""

import time

import pytest


@pytest.mark.smoke
def test_valid_login(login_page):
    login_page.login()
    login_page.assert_login_successful()


@pytest.mark.smoke
def test_add_task(tasks_page):
    title = f"Smoke task {int(time.time())}"
    tasks_page.add_task(title)
    tasks_page.delete_task(title)

"""Regression suite: full coverage, run after UAT deployment + nightly."""

import time

import pytest


@pytest.mark.regression
def test_invalid_login_shows_error(login_page):
    login_page.login(email="wrong@example.com", password="wrong-password")
    login_page.assert_login_failed()


@pytest.mark.regression
def test_complete_and_delete_task(tasks_page):
    title = f"Regression task {int(time.time())}"
    tasks_page.add_task(title)
    tasks_page.complete_task(title)
    tasks_page.assert_task_completed(title)
    tasks_page.delete_task(title)


@pytest.mark.regression
def test_logout_returns_to_login(tasks_page, page):
    tasks_page.logout()
    assert page.get_by_test_id("login-button").is_visible()

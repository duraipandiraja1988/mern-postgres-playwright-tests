"""API tests against the backend for the selected environment."""

import time

import pytest
import requests

from utils.config import Config


@pytest.fixture(scope="module")
def auth_token():
    response = requests.post(
        f"{Config.API_URL}/api/auth/login",
        json={"email": Config.EMAIL, "password": Config.PASSWORD},
        timeout=15,
    )
    assert response.status_code == 200, response.text
    return response.json()["token"]


@pytest.mark.api
@pytest.mark.smoke
def test_health_endpoint():
    response = requests.get(f"{Config.API_URL}/api/health", timeout=15)
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


@pytest.mark.api
@pytest.mark.regression
def test_task_crud_via_api(auth_token):
    headers = {"Authorization": f"Bearer {auth_token}"}
    title = f"API task {int(time.time())}"

    created = requests.post(
        f"{Config.API_URL}/api/tasks", json={"title": title},
        headers=headers, timeout=15,
    )
    assert created.status_code == 201
    task_id = created.json()["id"]

    updated = requests.put(
        f"{Config.API_URL}/api/tasks/{task_id}", json={"completed": True},
        headers=headers, timeout=15,
    )
    assert updated.status_code == 200
    assert updated.json()["completed"] is True

    deleted = requests.delete(
        f"{Config.API_URL}/api/tasks/{task_id}", headers=headers, timeout=15
    )
    assert deleted.status_code == 200


@pytest.mark.api
@pytest.mark.regression
def test_tasks_require_authentication():
    response = requests.get(f"{Config.API_URL}/api/tasks", timeout=15)
    assert response.status_code == 401

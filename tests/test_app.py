from copy import deepcopy

import pytest
from fastapi.testclient import TestClient

from src.app import activities, app

client = TestClient(app)


@pytest.fixture(autouse=True)
def restore_activities():
    original = deepcopy(activities)
    yield
    activities.clear()
    activities.update(original)


def test_signup_normalizes_email_and_returns_created():
    response = client.post(
        "/activities/Chess%20Club/signup",
        params={"email": "  Student@Example.com  "},
    )

    assert response.status_code == 201
    assert "student@example.com" in activities["Chess Club"]["participants"]


def test_signup_rejects_invalid_email():
    response = client.post(
        "/activities/Chess%20Club/signup",
        params={"email": "not-an-email"},
    )

    assert response.status_code == 422
    assert len(activities["Chess Club"]["participants"]) == 2


def test_signup_rejects_duplicate_email_after_normalization():
    response = client.post(
        "/activities/Chess%20Club/signup",
        params={"email": " MICHAEL@MERGINGTON.EDU "},
    )

    assert response.status_code == 409


def test_signup_rejects_full_activity():
    activity = activities["Chess Club"]
    activity["participants"] = [
        f"student{index}@example.com"
        for index in range(activity["max_participants"])
    ]

    response = client.post(
        "/activities/Chess%20Club/signup",
        params={"email": "new-student@example.com"},
    )

    assert response.status_code == 409
    assert len(activity["participants"]) == activity["max_participants"]


def test_signup_returns_not_found_for_unknown_activity():
    response = client.post(
        "/activities/Unknown/signup",
        params={"email": "student@example.com"},
    )

    assert response.status_code == 404

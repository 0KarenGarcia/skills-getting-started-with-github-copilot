import pytest
from fastapi.testclient import TestClient

import src.app as app_module


client = TestClient(app_module.app)


@pytest.fixture
def activity_data(monkeypatch):
    activities = {
        "Chess Club": {
            "participants": ["student@mergington.edu"],
        }
    }
    monkeypatch.setattr(app_module, "activities", activities)
    return activities


def test_unregister_removes_participant(activity_data):
    response = client.delete(
        "/activities/Chess Club/signup",
        params={"email": "student@mergington.edu"},
    )

    assert response.status_code == 200
    assert activity_data["Chess Club"]["participants"] == []


def test_unregister_returns_not_found_for_missing_participant(activity_data):
    response = client.delete(
        "/activities/Chess Club/signup",
        params={"email": "unknown@mergington.edu"},
    )

    assert response.status_code == 404
    assert activity_data["Chess Club"]["participants"] == ["student@mergington.edu"]

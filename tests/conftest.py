import copy

import pytest
from fastapi.testclient import TestClient

from src.app import activities, app


@pytest.fixture
def client():
    return TestClient(app)


@pytest.fixture(autouse=True)
def reset_activities_participants():
    participants_snapshot = {
        name: copy.deepcopy(details["participants"]) for name, details in activities.items()
    }

    yield

    for name, participant_list in participants_snapshot.items():
        activities[name]["participants"] = participant_list

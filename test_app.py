
import pytest
from pathlib import Path
from app import app


@pytest.fixture
def client(tmp_path):
    app.config["TESTING"] = True
    app.config["DATA_DIR"] = str(tmp_path)

    with app.test_client() as client:
        yield client


def test_home_page_loads(client):
    response = client.get("/")
    assert response.status_code == 200


def test_valid_submission_is_saved_and_displayed(client, tmp_path):
    response = client.post(
        "/submit",
        data={
            "registration_number": "BSE-062",
            "assignment_url": "https://github.com/example/project",
        },
        follow_redirects=True,
    )

    assert response.status_code == 200
    assert b"BSE-062" in response.data
    assert b"https://github.com/example/project" in response.data

    saved_file = Path(tmp_path) / "submissions.json"
    assert saved_file.exists()

    saved_data = saved_file.read_text(encoding="utf-8")
    assert "BSE-062" in saved_data


def test_missing_registration_number_is_rejected(client):
    response = client.post(
        "/submit",
        data={
            "registration_number": "",
            "assignment_url": "https://github.com/example/project",
        },
    )

    assert response.status_code == 400


def test_invalid_submission_url_is_rejected(client):
    response = client.post(
        "/submit",
        data={
            "registration_number": "BSE-062",
            "assignment_url": "not-a-valid-url",
        },
    )

    assert response.status_code == 400

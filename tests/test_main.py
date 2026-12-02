
from fastapi.testclient import TestClient
from app.main import app, tasks

client = TestClient(app)


def setup_function():
    tasks.clear()


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_create_and_get_task():
    response = client.post(
        "/tasks",
        json={"title": "Learn FastAPI", "description": "Day 1"},
    )
    assert response.status_code == 201

    task_id = response.json()["id"]
    result = client.get(f"/tasks/{task_id}")

    assert result.status_code == 200
    assert result.json()["title"] == "Learn FastAPI"


def test_empty_title_is_rejected():
    response = client.post("/tasks", json={"title": ""})
    assert response.status_code == 422


def test_missing_task_returns_404():
    response = client.get("/tasks/999")
    assert response.status_code == 404

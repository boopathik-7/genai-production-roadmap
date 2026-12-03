
import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.database import SessionLocal
from app.models import TaskModel


@pytest.fixture(autouse=True)
def clean_database():
    db = SessionLocal()
    try:
        db.query(TaskModel).delete()
        db.commit()
        yield
    finally:
        db.query(TaskModel).delete()
        db.commit()
        db.close()


client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_create_and_get_task():
    response = client.post(
        "/tasks",
        json={"title": "Learn SQLAlchemy", "description": "Day 2"},
    )
    assert response.status_code == 201

    task_id = response.json()["id"]
    result = client.get(f"/tasks/{task_id}")

    assert result.status_code == 200
    assert result.json()["title"] == "Learn SQLAlchemy"


def test_list_tasks():
    client.post("/tasks", json={"title": "Task A"})
    client.post("/tasks", json={"title": "Task B"})

    response = client.get("/tasks")

    assert response.status_code == 200
    assert len(response.json()) == 2


def test_update_task():
    created = client.post("/tasks", json={"title": "Old title"})
    task_id = created.json()["id"]

    response = client.put(
        f"/tasks/{task_id}",
        json={"title": "New title", "description": "Updated"},
    )

    assert response.status_code == 200
    assert response.json()["title"] == "New title"


def test_delete_task():
    created = client.post("/tasks", json={"title": "Delete me"})
    task_id = created.json()["id"]

    response = client.delete(f"/tasks/{task_id}")
    assert response.status_code == 204

    result = client.get(f"/tasks/{task_id}")
    assert result.status_code == 404


def test_invalid_title():
    response = client.post("/tasks", json={"title": ""})
    assert response.status_code == 422

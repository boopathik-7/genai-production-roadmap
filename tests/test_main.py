
from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.models import TaskModel
from tests.conftest import TestSessionLocal


def test_health(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_root(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["docs"] == "/docs"


def test_create_and_get_task(client):
    response = client.post(
        "/tasks",
        json={
            "title": "Learn SQLAlchemy",
            "description": "Day 2",
        },
    )

    assert response.status_code == 201

    task_id = response.json()["id"]

    result = client.get(f"/tasks/{task_id}")

    assert result.status_code == 200
    assert result.json()["title"] == "Learn SQLAlchemy"


def test_list_tasks(client):
    client.post("/tasks", json={"title": "Task A"})
    client.post("/tasks", json={"title": "Task B"})

    response = client.get("/tasks")

    assert response.status_code == 200
    assert len(response.json()) == 2


def test_update_task(client):
    created = client.post(
        "/tasks",
        json={"title": "Old title"},
    )

    task_id = created.json()["id"]

    response = client.put(
        f"/tasks/{task_id}",
        json={
            "title": "New title",
            "description": "Updated",
        },
    )

    assert response.status_code == 200
    assert response.json()["title"] == "New title"


def test_delete_task(client):
    created = client.post(
        "/tasks",
        json={"title": "Delete me"},
    )

    task_id = created.json()["id"]

    response = client.delete(f"/tasks/{task_id}")

    assert response.status_code == 204

    result = client.get(f"/tasks/{task_id}")

    assert result.status_code == 404


def test_invalid_title(client):
    response = client.post(
        "/tasks",
        json={"title": ""},
    )

    assert response.status_code == 422


def test_data_persists_across_sessions(client):
    created = client.post(
        "/tasks",
        json={"title": "Persist me"},
    )

    task_id = created.json()["id"]

    with TestSessionLocal() as fresh_session:
        task = fresh_session.get(TaskModel, task_id)

        assert task is not None
        assert task.title == "Persist me"


def test_database_transaction_rollback(client, monkeypatch):

    def simulate_database_failure(self):
        raise SQLAlchemyError("Simulated database failure")

    monkeypatch.setattr(
        Session,
        "commit",
        simulate_database_failure,
    )

    response = client.post(
        "/tasks",
        json={
            "title": "Rollback Test",
            "description": "This must not be saved",
        },
    )

    assert response.status_code == 500

    with TestSessionLocal() as db:
        task = db.scalars(
            select(TaskModel).where(
                TaskModel.title == "Rollback Test"
            )
        ).first()

        assert task is None

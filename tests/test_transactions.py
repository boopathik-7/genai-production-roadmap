from sqlalchemy import select
from app.models import TaskModel

def test_transaction_rollback(db_session):
    task = TaskModel(title="Rollback test")

    try:
        db_session.add(task)
        db_session.flush()

        raise ValueError("Simulated failure")

    except ValueError:
        db_session.rollback()

    result = db_session.execute(
        select(TaskModel).where(
            TaskModel.title == "Rollback test"
        )
    ).scalar_one_or_none()

    assert result is None
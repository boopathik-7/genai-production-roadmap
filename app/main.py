
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

app = FastAPI(title="Task Management API")

class TaskCreate(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    description: str = Field(default="", max_length=500)

class Task(TaskCreate):
    id: int
    completed: bool = False

tasks: dict[int, Task] = {}
next_id = 1


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.post("/tasks", response_model=Task,
          status_code=status.HTTP_201_CREATED)
def create_task(task_data: TaskCreate):
    global next_id

    task = Task(
        id=next_id,
        title=task_data.title,
        description=task_data.description,
        completed=False,
    )
    tasks[next_id] = task
    next_id += 1
    return task


@app.get("/tasks", response_model=list[Task])
def list_tasks():
    return list(tasks.values())


@app.get("/tasks/{task_id}", response_model=Task)
def get_task(task_id: int):
    task = tasks.get(task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@app.put("/tasks/{task_id}", response_model=Task)
def update_task(task_id: int, task_data: TaskCreate):
    task = tasks.get(task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")

    updated_task = Task(
        id=task_id,
        title=task_data.title,
        description=task_data.description,
        completed=task.completed,
    )
    tasks[task_id] = updated_task
    return updated_task


@app.delete("/tasks/{task_id}",
            status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int):
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Task not found")
    del tasks[task_id]

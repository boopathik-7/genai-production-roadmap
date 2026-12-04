# GenAI Production Roadmap

## Project 1: Task Management API

A production-oriented REST API built using Python and FastAPI.

## Live Deployment

https://genai-production-roadmap.onrender.com

## API Documentation

https://genai-production-roadmap.onrender.com/docs

## Technologies Used

- Python
- FastAPI
- Pydantic
- PostgreSQL
- SQLAlchemy
- Docker
- Neon PostgreSQL
- Render

## Features

- Create tasks
- Retrieve all tasks
- Retrieve a task by ID
- Update tasks
- Delete tasks
- Health check endpoint
- Input validation

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /health | Health check |
| GET | /tasks | List tasks |
| POST | /tasks | Create task |
| GET | /tasks/{task_id} | Get task |
| PUT | /tasks/{task_id} | Update task |
| DELETE | /tasks/{task_id} | Delete task |

## Deployment

- Hosting: Render
- Database: Neon PostgreSQL
- Containerization: Docker

## Testing

Run tests locally:

```bash
pytest -v
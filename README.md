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


## Project Structure

```text
genai-production-roadmap/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   └── schemas.py
├── tests/
│   ├── conftest.py
│   └── test_main.py
├── .env.example
├── .gitignore
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## Local Installation

### 1. Clone the repository

```bash
git clone https://github.com/boopathik-7/genai-production-roadmap
cd genai-production-roadmap
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment (Windows)

```bash
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file using `.env.example` as a reference.

Add your database connection URL to `.env`.

### 6. Run the application

```bash
uvicorn app.main:app --reload
```

## Running Tests

```bash
pytest -v
```

## Live Application

https://genai-production-roadmap.onrender.com

## API Documentation

https://genai-production-roadmap.onrender.com/docs

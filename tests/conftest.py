
import os

import pytest
from dotenv import load_dotenv
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.engine import make_url
from sqlalchemy.orm import sessionmaker

from app.database import Base, DATABASE_URL, get_db
from app.main import app


# Load environment variables
load_dotenv()

# Test database configuration
TEST_DATABASE_URL = os.getenv("TEST_DATABASE_URL")

if not TEST_DATABASE_URL:
    raise RuntimeError("TEST_DATABASE_URL is missing")

# Prevent tests from using the production database
if make_url(TEST_DATABASE_URL) == make_url(DATABASE_URL):
    raise RuntimeError(
        "Test database must differ from production database"
    )


# Create test database engine
test_engine = create_engine(
    TEST_DATABASE_URL,
    pool_pre_ping=True,
)

# Create test session factory
TestSessionLocal = sessionmaker(
    bind=test_engine,
    autoflush=False,
    autocommit=False,
)


# Database dependency override
def override_get_db():
    db = TestSessionLocal()

    try:
        yield db
    finally:
        db.close()


# Clean database before and after every test
@pytest.fixture(autouse=True)
def clean_database():
    Base.metadata.drop_all(bind=test_engine)
    Base.metadata.create_all(bind=test_engine)

    yield

    Base.metadata.drop_all(bind=test_engine)


# Database session fixture for direct database testing
@pytest.fixture
def db_session(clean_database):
    db = TestSessionLocal()

    try:
        yield db
    finally:
        db.close()


# FastAPI test client fixture
@pytest.fixture
def client(clean_database):
    app.dependency_overrides[get_db] = override_get_db

    try:
        with TestClient(app) as test_client:
            yield test_client
    finally:
        app.dependency_overrides.clear()


# Dispose database engine after all tests
@pytest.fixture(scope="session", autouse=True)
def dispose_test_engine():
    yield
    test_engine.dispose()

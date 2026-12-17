import os
import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
from fastapi.testclient import TestClient

os.environ.setdefault("DB_ADDR", "localhost")
os.environ.setdefault("DB_USER", "postgres")
os.environ.setdefault("DB_PASSWORD", "postgres")
os.environ.setdefault("DB_NAME", "mydb")
os.environ.setdefault("DB_PORT", "5432")

import user_backend.db.session as session_mod

test_engine = create_engine(
    "sqlite://",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
test_session = sessionmaker(autocommit=False, autoflush=False, bind=test_engine)

session_mod.engine = test_engine
session_mod._session = test_session

from user_backend.models.base import Base
from user_backend.models.user import User
Base.metadata.create_all(bind=test_engine)

from user_backend.__main__ import app

@pytest.fixture
def client():
    return TestClient(app)

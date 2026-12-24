import os

os.environ["DB_ADDR"] = "localhost"
os.environ["DB_USER"] = "test"
os.environ["DB_PASSWORD"] = "test"
os.environ["DB_NAME"] = "test"
os.environ["DB_PORT"] = "5432"

from unittest.mock import MagicMock, patch

from fastapi.testclient import TestClient
from user_backend.__main__ import app

client = TestClient(app)


def test_get_users_empty():
    with patch("user_backend.routers.user.Database") as database:
        session = MagicMock()
        database.return_value.__enter__.return_value = session
        session.scalars.return_value = []

        response = client.get("/api/v1/users/")

        assert response.status_code == 200
        assert response.json() == []


def test_get_user_not_found():
    with patch("user_backend.routers.user.Database") as database:
        session = MagicMock()
        database.return_value.__enter__.return_value = session
        session.scalar.return_value = None

        response = client.get("/api/v1/users/999")

        assert response.status_code == 404
        assert response.json()["detail"] == "User not found"

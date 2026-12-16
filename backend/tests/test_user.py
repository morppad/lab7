import pytest
from fastapi.testclient import TestClient

from user_backend.__main__ import app
from user_backend.db.session import engine
from user_backend.models.base import Base
from user_backend.db import Database
from user_backend.models.user import User

client = TestClient(app)
URL = "/api/v1/users"


@pytest.fixture(autouse=True)
def prepare_database():
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)

    with Database() as db:
        db.add_all([
            User(name="Ivan Ivanov", age=20, male=True),
            User(name="Petr Petrov", age=21, male=True)
        ])

    yield

    Base.metadata.drop_all(engine)


def test_get_existed_user():
    response = client.get(f"{URL}/1")

    assert response.status_code == 200
    assert response.json() == {
        "id": 1,
        "name": "Ivan Ivanov",
        "age": 20,
        "male": True
    }


def test_get_unexisted_user():
    response = client.get(f"{URL}/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "User not found"


def test_create_user():
    response = client.post(
        f"{URL}/",
        json={"name": "Test User", "age": 22, "male": True}
    )

    assert response.status_code == 201
    assert isinstance(response.json(), int)

    user_id = response.json()
    result = client.get(f"{URL}/{user_id}")

    assert result.status_code == 200
    assert result.json()["name"] == "Test User"


def test_create_user_with_invalid_data():
    response = client.post(
        f"{URL}/",
        json={"name": "Test User", "age": "invalid"}
    )

    assert response.status_code == 422


def test_update_user_name():
    response = client.put(
        f"{URL}/2",
        json={"name": "Updated User"}
    )

    assert response.status_code == 204

    result = client.get(f"{URL}/2")
    assert result.json()["name"] == "Updated User"


def test_delete_user():
    response = client.delete(
        URL,
        params={"user_id": 2}
    )

    assert response.status_code == 204

    result = client.get(f"{URL}/2")
    assert result.status_code == 404
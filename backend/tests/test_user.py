import pytest
from pydantic import ValidationError
from user_backend.schemas.user import CreateUser, UpdateUser, UserInfo


def test_create_user():
    user = CreateUser(name="Ivan", age=20, male=True)
    assert user.name == "Ivan"
    assert user.age == 20
    assert user.male is True


def test_default_gender():
    user = CreateUser(name="Ivan", age=20)
    assert user.male is True


def test_invalid_age():
    with pytest.raises(ValidationError):
        CreateUser(name="Ivan", age="invalid")


def test_update_user():
    user = UpdateUser(name="Alex")
    assert user.name == "Alex"
    assert user.age is None
    assert user.male is None


def test_user_info():
    user = UserInfo(id=1, name="Ivan", age=20, male=True)
    assert user.id == 1
    assert user.name == "Ivan"
    assert user.age == 20
    assert user.male is True
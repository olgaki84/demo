import pytest
from api_clients.user_api import UserApi


@pytest.fixture
def api():
    return UserApi()


def test_get_users_returns_200(api):
    response = api.get_users()
    assert response.status_code == 200


def test_get_users_returns_list_of_10_users(api):
    response = api.get_users()
    users = response.json()
    assert isinstance(users, list)
    assert len(users) == 10


def test_users_have_required_fields(api):
    response = api.get_users()
    for user in response.json():
        assert "id" in user
        assert "name" in user
        assert "email" in user
        assert "@" in user["email"]


def test_get_user_by_id(api):
    response = api.get_user_by_id(1)
    assert response.status_code == 200
    user = response.json()
    assert user["id"] == 1
    assert user["name"] == "Leanne Graham"


@pytest.mark.parametrize("user_id, expected_status", [
    (11, 404),   # id больше количества пользователей
    (0, 404),    # id вне диапазона
])
def test_get_nonexistent_user_returns_404(api, user_id, expected_status):
    response = api.get_user_by_id(user_id)
    assert response.status_code == expected_status
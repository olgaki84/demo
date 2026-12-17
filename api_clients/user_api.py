import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


class UserApi:
    """Клиент для работы с API пользователей jsonplaceholder."""

    def __init__(self, base_url: str = BASE_URL):
        self.base_url = base_url

    def get_users(self) -> requests.Response:
        return requests.get(f"{self.base_url}/users")

    def get_user_by_id(self, user_id: int) -> requests.Response:
        return requests.get(f"{self.base_url}/users/{user_id}")
import pytest

from validator import is_valid_email


@pytest.mark.parametrize("email, expected", [
    # валидные
    ("user@mail.ru", True),
    ("ivan.petrov@gmail.com", True),
    ("a@b.co", True),
    # невалидные
    ("usermail.ru", False),        # нет @
    ("user@mailru", False),        # в домене нет точки
    ("@mail.ru", False),           # пустая часть до @
    ("user@", False),              # пустая часть после @
    ("us er@mail.ru", False),      # пробел внутри
    ("a@b@c.ru", False),           # две собаки
])
def test_email_validity(email, expected):
    assert is_valid_email(email) == expected


def test_email_not_string():
    with pytest.raises(TypeError):
        is_valid_email(123)

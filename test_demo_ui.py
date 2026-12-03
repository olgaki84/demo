
import pytest

def test_success(driver):
    # Просто заходим на сайт и проверяем заголовок
    driver.get("https://www.google.com")
    assert "Google" in driver.title

@pytest.mark.xfail(reason="Демо-тест: элемент qwerty123 не существует, падение ожидаемо")
def test_fail(driver):
    # Этот тест специально падает, чтобы мы увидели скриншот
    driver.get("https://www.google.com")
    # Ошибка: такого элемента нет
    element = driver.find_element("name", "qwerty123")
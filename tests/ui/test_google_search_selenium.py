import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from webdriver_manager.chrome import ChromeDriverManager


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    # Если хочешь видеть окно браузера — закомментируй следующую строку:
    options.add_argument("--headless")

    service = Service(ChromeDriverManager().install())
    browser = webdriver.Chrome(service=service, options=options)
    yield browser
    browser.quit()


def test_google_search(driver):
    driver.get("https://www.google.com")

    search_box = driver.find_element(By.NAME, "q")
    search_box.send_keys("Selenium Python pytest")
    search_box.send_keys(Keys.RETURN)

    # Ждём, пока появятся результаты (хотя бы один заголовок h3)
    results = driver.find_elements(By.CSS_SELECTOR, "h3")
    assert len(results) > 0, "Результаты поиска не появились"

    # Простая проверка: в первом заголовке есть слово "Selenium"
    first_title = results[0].text.lower()
    assert "selenium" in first_title
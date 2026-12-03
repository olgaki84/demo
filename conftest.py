from datetime import datetime
from pathlib import Path

import allure
import pytest

# базовая папка проекта
BASE_DIR = Path(__file__).parent
SCREENSHOTS_DIR = BASE_DIR / "logs" / "assets"
SCREENSHOTS_DIR.mkdir(parents=True, exist_ok=True)


@pytest.fixture
def sample_numbers():
    return 10, 5


@pytest.fixture
def driver():
    from selenium import webdriver
    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    d = webdriver.Chrome(options=options)
    yield d
    d.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and (report.failed or hasattr(report, "wasxfail")):
        driver = getattr(item, "funcargs", {}).get("driver")

        if driver:
            file_name = item.fspath.basename.replace(".py", "")
            test_name = item.name
            ts = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            filename = f"{file_name}__{test_name}__{ts}.png"
            path = SCREENSHOTS_DIR / filename

            driver.save_screenshot(str(path))
            allure.attach.file(
                str(path),
                name=filename,
                attachment_type=allure.attachment_type.PNG,
            )
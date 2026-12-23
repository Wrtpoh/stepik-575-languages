import pytest
from selenium import webdriver


def pytest_addoption(parser):
    parser.addoption("--language", default="en")


@pytest.fixture
def browser(request):
    options = webdriver.ChromeOptions()
    options.add_experimental_option("prefs", {
        "intl.accept_languages": request.config.getoption("--language")
    })
    with webdriver.Chrome(options=options) as driver:
        yield driver

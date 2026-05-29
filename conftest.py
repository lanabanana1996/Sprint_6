import pytest

from helpers.driver_factory import create_firefox_driver


@pytest.fixture
def driver():
    driver = create_firefox_driver()
    yield driver
    driver.quit()

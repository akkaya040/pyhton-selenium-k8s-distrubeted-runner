import pytest
from helpers.driver_factory import create_driver

@pytest.fixture
def driver():
    driver = create_driver()
    yield driver
    driver.quit()

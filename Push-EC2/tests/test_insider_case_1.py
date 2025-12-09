import pytest
from helpers.driver_factory import get_chrome_driver
from pages.home_page import HomePage
from pages.careers_page import CareersPage


@pytest.fixture(scope="function")
def driver():
    drv = get_chrome_driver(headless=False)
    yield drv
    try:
        drv.quit()
    except Exception:
        pass


def test_insider_case_1(driver):
    home = HomePage(driver)
    careers = CareersPage(driver)

    # 1) Visit home page and verify opened
    home.open()
    assert home.is_open(), "Insider home page did not open."

    # 2) Navigate to Careers via Company menu and verify blocks
    home.navigate_to_careers()
    assert careers.verify_blocks_present(), "Careers page blocks (Locations/Teams/Life) missing."

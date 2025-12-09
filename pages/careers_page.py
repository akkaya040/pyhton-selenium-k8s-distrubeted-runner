from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CareersPage:
    LOCATIONS_BLOCK = (By.XPATH,
                       "//*[contains(@id,'location') or contains(translate(., 'LOCATIONS','locations'), 'locations') or contains(., 'Locations')]")
    TEAMS_BLOCK = (By.XPATH, "//*[contains(., 'Teams') or contains(., 'teams')]")
    LIFE_BLOCK = (By.XPATH, "//*[contains(., 'Life at Insider') or contains(., 'Life')]")
    QA_PAGE_URL = "https://useinsider.com/careers/quality-assurance/"
    SEE_ALL_QA_JOBS = (
    By.XPATH, "//a[contains(.,'See all QA jobs') or contains(.,'See all Jobs') or contains(.,'See all')]")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def verify_blocks_present(self):
        # Some sites lazy-load; wait a bit for blocks
        self.wait.until(EC.visibility_of_element_located(self.LOCATIONS_BLOCK))
        self.wait.until(EC.visibility_of_element_located(self.TEAMS_BLOCK))
        self.wait.until(EC.visibility_of_element_located(self.LIFE_BLOCK))
        return True

    def go_to_qa_page(self):
        # direct navigate to QA careers (faster / stable)
        self.driver.get(self.QA_PAGE_URL)

    def click_see_all_qa_jobs(self):
        el = self.wait.until(EC.element_to_be_clickable(self.SEE_ALL_QA_JOBS))
        el.click()

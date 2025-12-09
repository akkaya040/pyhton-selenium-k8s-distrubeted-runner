from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class QAJobsPage:
    LOCATION_FILTER_BUTTON = (By.XPATH, "//label[@for='filter-by-location']/..//span[@class='select2-selection__arrow']")
    DEPARTMENT_FILTER_BUTTON = (By.XPATH, "//label[@for='filter-by-department']/..//span[@class='select2-selection__arrow']")
    JOB_LIST_ITEMS = (By.CSS_SELECTOR, ".position-list-item-wrapper")
    VIEW_ROLE_BUTTON = (By.XPATH, "//a[contains(.,'View Role') or contains(.,'Apply') or contains(@href,'lever.co')]")
    POSITION_SEL = (By.CSS_SELECTOR, ".position-title")
    DEPARTMENT_SEL = (By.CSS_SELECTOR, ".position-department ")
    LOCATION_SEL = (By.CSS_SELECTOR, ".position-location")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def filter_by(self, location_text="Istanbul, Turkiye", department_text="Quality Assurance"):
        try:
            dep_btns = self.driver.find_elements(*self.DEPARTMENT_FILTER_BUTTON)
            for b in dep_btns:
                try:
                    b.click()
                    option = self.wait.until(
                        EC.element_to_be_clickable((By.XPATH, f"//li[contains(., '{department_text}')]")))
                    option.click()
                    break
                except:
                    continue
        except Exception:
            pass

        try:
            loc_btns = self.driver.find_elements(*self.LOCATION_FILTER_BUTTON)
            for b in loc_btns:
                try:
                    b.click()
                    option = self.wait.until(
                        EC.element_to_be_clickable((By.XPATH, f"//li[contains(., '{location_text}')]")))
                    option.click()
                    break
                except:
                    continue
        except Exception:
            pass

    def get_jobs(self):
        self.wait.until(EC.presence_of_all_elements_located(self.JOB_LIST_ITEMS))
        items = self.driver.find_elements(*self.JOB_LIST_ITEMS)
        return items

    def validate_job_fields(
            self,
            job_el,
            expected_position="Quality Assurance",
            expected_dept="Quality Assurance",
            expected_location="Istanbul, Turkey"
    ):
        def safe_get(el, locator):
            try:
                return el.find_element(*locator).text
            except:
                return ""

        pos = safe_get(job_el, self.POSITION_SEL)
        dept = safe_get(job_el, self.DEPARTMENT_SEL)
        loc = safe_get(job_el, self.LOCATION_SEL)

        # contains kontrolü
        return (
                expected_position.lower() in pos.lower() and
                expected_dept.lower() in dept.lower() and
                expected_location.lower() in loc.lower()
        )

    def click_first_view_role(self):
        anchors = self.driver.find_elements(By.TAG_NAME, "a")
        for a in anchors:
            href = a.get_attribute("href") or ""
            text = a.text or ""
            if "lever.co" in href or "View Role" in text or "Apply" in text:
                a.click()
                return
        # fallback: click first anchor in job list
        jobs = self.get_jobs()
        if jobs:
            link = jobs[0].find_element(By.TAG_NAME, "a")
            link.click()

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class HomePage:
    URL = "https://useinsider.com/"
    COMPANY_MENU = (By.XPATH, "//a[contains(normalize-space(),'Company')]")
    CAREERS_LINK = (By.XPATH, "//a[contains(normalize-space(),'Careers')]")
    HERO_SECTION = (By.CSS_SELECTOR, "img[alt='insider_logo']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def open(self):
        self.driver.get(self.URL)

    def is_open(self):
        # check page title or hero section is visible
        try:
            self.wait.until(EC.visibility_of_element_located(self.HERO_SECTION))
            return True
        except:
            return False

    def navigate_to_careers(self):
        # Click Company -> Careers (if Company is a menu)
        try:
            comp = self.wait.until(EC.element_to_be_clickable(self.COMPANY_MENU))
            comp.click()
        except:
            # maybe it's a simple link
            pass

        # Click Careers link
        link = self.wait.until(EC.element_to_be_clickable(self.CAREERS_LINK))
        link.click()

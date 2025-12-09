import os
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

def create_driver():
    selenium_url = os.getenv("SELENIUM_REMOTE_URL")

    options = Options()
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--no-sandbox")
    options.add_argument("--headless=new")

    driver = webdriver.Remote(
        command_executor=selenium_url,
        options=options
    )

    driver.set_window_size(1920, 1080)
    return driver

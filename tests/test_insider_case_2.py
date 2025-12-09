import time
import pytest
from helpers.driver_factory import get_chrome_driver
from pages.careers_page import CareersPage
from pages.qa_jobs_page import QAJobsPage
from selenium.common.exceptions import WebDriverException


@pytest.fixture(scope="function")
def driver():
    drv = get_chrome_driver(headless=False)
    yield drv
    try:
        drv.quit()
    except Exception:
        pass


def test_insider_case_2(driver):
    careers = CareersPage(driver)
    qa = QAJobsPage(driver)

    # 3) Go to QA careers page, click 'See all QA jobs', filter (Istanbul + QA)
    careers.go_to_qa_page()
    try:
        careers.click_see_all_qa_jobs()
    except Exception:
        pass

    qa.filter_by(location_text="Istanbul, Turkiye",
                 department_text="Quality Assurance")

    jobs = qa.get_jobs()
    assert len(jobs) > 0, "No QA jobs found for Istanbul, Turkey."

    # 4) Validate job fields
    failing = []
    for idx, job in enumerate(jobs, start=1):
        ok = qa.validate_job_fields(
            job,
            expected_position="Quality Assurance",
            expected_dept="Quality Assurance",
            expected_location="Istanbul, Turkiye"
        )
        if not ok:
            failing.append(idx)

    assert not failing, f"Some jobs did not match filters, failing items: {failing}"

    # 5) Open first job detail and verify redirect to Lever
    current_windows = driver.window_handles
    qa.click_first_view_role()
    time.sleep(2)

    try:
        new_handles = driver.window_handles
        if len(new_handles) > len(current_windows):
            driver.switch_to.window(new_handles[-1])
    except WebDriverException:
        pass

    time.sleep(3)
    current_url = driver.current_url.lower()
    assert "lever" in current_url, f"Not redirected to Lever. Current URL: {current_url}"

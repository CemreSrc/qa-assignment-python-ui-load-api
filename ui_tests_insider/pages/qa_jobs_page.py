from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class QAJobsPage:
    def __init__(self, driver):
        self.driver = driver
        self.see_all_qa_jobs_btn = (By.XPATH, "//a[contains(.,'See all QA jobs')]")
        self.location_dropdown = (By.ID, "select2-filter-by-location-container")
        self.department_dropdown = (By.ID, "select2-filter-by-department-container")
        self.select2_search_input = (By.XPATH, "//input[@class='select2-search__field']")
        self.job_list_items = (By.CSS_SELECTOR, "div.position-list-item")
        self.view_role_link_inside_job = (By.XPATH, ".//a[contains(.,'View Role')]")

    def click_see_all_qa_jobs(self):
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.see_all_qa_jobs_btn)
        ).click()

    def _select_from_select2(self, dropdown_locator, text):
        self.driver.find_element(*dropdown_locator).click()
        search = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.select2_search_input)
        )
        search.clear()
        search.send_keys(text)
        search.send_keys(Keys.ENTER)

    def filter_jobs(self, location_text: str, department_text: str):
        self._select_from_select2(self.location_dropdown, location_text)
        self._select_from_select2(self.department_dropdown, department_text)

    def get_job_elements(self):
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_any_elements_located(self.job_list_items)
        )
        return self.driver.find_elements(*self.job_list_items)

    def click_view_role_of_first_job(self):
        jobs = self.get_job_elements()
        if not jobs:
            raise AssertionError("No jobs found to click 'View Role'.")
        first_job = jobs[0]
        view_role = first_job.find_element(*self.view_role_link_inside_job)
        view_role.click()

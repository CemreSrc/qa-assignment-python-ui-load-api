from selenium.webdriver.common.by import By


class CareersPage:
    def __init__(self, driver):
        self.driver = driver
        self.locations_block = (By.ID, "career-our-location")
        self.teams_block = (By.ID, "career-find-our-calling")
        self.life_at_insider_block = (By.ID, "career-life-at-insider")
        self.qa_link = (By.XPATH, "//a[contains(@href,'quality-assurance')]")

    def is_opened(self):
        return "/careers" in self.driver.current_url

    def are_main_blocks_visible(self):
        return (
            self.driver.find_element(*self.locations_block).is_displayed()
            and self.driver.find_element(*self.teams_block).is_displayed()
            and self.driver.find_element(*self.life_at_insider_block).is_displayed()
        )

    def go_to_qa_jobs(self):
        self.driver.find_element(*self.qa_link).click()

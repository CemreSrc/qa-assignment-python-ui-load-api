from selenium.webdriver.common.by import By


class HomePage:
    def __init__(self, driver):
        self.driver = driver
        self.company_menu = (By.XPATH, "//a[contains(@href,'company')]")
        self.careers_link = (By.XPATH, "//a[contains(@href,'careers')]")

    def open(self):
        self.driver.get("https://useinsider.com/")

    def is_home_page_opened(self):
        return "Insider" in self.driver.title

    def go_to_careers(self):
        self.driver.find_element(*self.company_menu).click()
        self.driver.find_element(*self.careers_link).click()

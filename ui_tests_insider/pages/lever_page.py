class LeverPage:
    def __init__(self, driver):
        self.driver = driver

    def is_opened(self):
        return "lever" in self.driver.current_url.lower()

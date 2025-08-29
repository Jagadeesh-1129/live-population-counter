from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class PopulationPage:
    """Page Object for the World Population Clock page"""

    def _init_(self, driver):
        self.driver = driver
        self.url = "https://www.theworldcounts.com/challenges/planet-earth/state-of-the-planet/world-population-clock-live"
        self.population_xpath = "//div[@id='counternumber']"

    def open(self):
        """Open the target URL"""
        self.driver.get(self.url)

    def get_population(self):
        """Extract population text using explicit wait"""
        population_element = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located((By.XPATH, self.population_xpath))
        )
        return population_element.text
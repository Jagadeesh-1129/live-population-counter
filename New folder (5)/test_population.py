# tests/test_population.py

import time
import pytest
from pages.population_page import PopulationPage


@pytest.mark.population
def test_extract_population(driver):
    """
    Test to continuously extract and print world population count
    until user presses CTRL+C
    """
    population_page = PopulationPage(driver)
    population_page.open()

    try:
        while True:
            population = population_page.get_population()
            print(f" Current World Population: {population}")
            time.sleep(2)  # wait before fetching again
    except KeyboardInterrupt:
        print("\n Stopped by user (CTRL+C).")
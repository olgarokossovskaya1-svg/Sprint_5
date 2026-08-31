from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions
import locators


def find_advertisement_in_profile(driver, ad_title):
    wait = WebDriverWait(driver, 10)

    while True:
        titles = driver.find_elements(*locators.PROFILE_CARD_TITLES)
        titles_texts = [title.text.strip() for title in titles]

        if ad_title in titles_texts:
            return True

        next_buttons = driver.find_elements(*locators.PROFILE_PAGINATION_NEXT)

        if not next_buttons:
            return False

        next_buttons[0].click()

        wait.until(expected_conditions.presence_of_all_elements_located(locators.PROFILE_CARD_TITLES))
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
import locators
import data
from selenium.webdriver.common.by import By
import time

class TestAddAdvertisment:

    #проверка создания объявления неавторизованным пользователем
    def test_add_advertisment_without_user_auth(self, driver):

        wait = WebDriverWait(driver, 5)
            
        wait.until(expected_conditions.element_to_be_clickable(locators.BTN_CREATE_ADV)).click()
        popup_title = WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(locators.POP_UP_AUTH_TITLE))

        assert popup_title.text == 'Чтобы разместить объявление, авторизуйтесь'

    #проверка создания объявления авторизованным пользователем
    def test_addvertisment_with_user_auth(self, driver):
        wait = WebDriverWait(driver, 10)
        unique_suffix = str(int(time.time()))
        ad_title = f'{data.GOOD["Название"]} {unique_suffix}'
            
        wait.until(expected_conditions.element_to_be_clickable(locators.BTN_ENTER_REG)).click()
        wait.until(expected_conditions.element_to_be_clickable(locators.INP_ENTER_EMAIL)).send_keys(data.ALREADY_EXIST_ACC['email'])
        wait.until(expected_conditions.element_to_be_clickable(locators.INP_ENTER_PASS)).send_keys(data.ALREADY_EXIST_ACC['password'])
        wait.until(expected_conditions.element_to_be_clickable(locators.BTN_USER_LOGIN)).click()
            
        wait.until(expected_conditions.presence_of_element_located(locators.BTN_USER_AVATAR))
        wait.until(expected_conditions.element_to_be_clickable(locators.BTN_CREATE_ADV)).click()

        wait.until(expected_conditions.element_to_be_clickable(locators.INP_ADV_NAME)).send_keys(ad_title)

        wait.until(expected_conditions.element_to_be_clickable(locators.DROPDOWN_CATEGORY_ARROW)).click()
        wait.until(expected_conditions.element_to_be_clickable((By.XPATH, f"//button[.//span[text()='{data.GOOD['Категория']}']]"))).click()

        wait.until(expected_conditions.element_to_be_clickable(locators.RADIO_USED)).click()

        wait.until(expected_conditions.element_to_be_clickable(locators.DROPDOWN_CITY_ARROW)).click()
        wait.until(expected_conditions.element_to_be_clickable((By.XPATH, f"//button[.//span[text()='{data.GOOD['Город']}']]"))).click()

        desc = wait.until(expected_conditions.presence_of_element_located(locators.INP_ADV_ABOUT))
        desc.clear()
        desc.send_keys(data.GOOD['Описание'])

        price = wait.until(expected_conditions.element_to_be_clickable(locators.INP_ADV_COST))
        price.send_keys(str(data.GOOD['Стоимость']))

        wait.until(expected_conditions.element_to_be_clickable(locators.BTN_PUBLISH_ADV)).click()
        wait.until(expected_conditions.invisibility_of_element_located(locators.BTN_PUBLISH_ADV))

        wait.until(expected_conditions.element_to_be_clickable(locators.BTN_USER_AVATAR)).click()
        wait.until(expected_conditions.presence_of_element_located(locators.PROFILE_TITLE_MY_ADS))
        wait.until(expected_conditions.presence_of_all_elements_located(locators.PROFILE_CARD_TITLES))

        card_found = False

        while True:
            titles = driver.find_elements(*locators.PROFILE_CARD_TITLES)
            titles_texts = [t.text.strip() for t in titles]

            print('Найденные объявления:', titles_texts)
            print('Ищем:', ad_title)
            print('Количество найденных заголовков:', len(titles))

            if ad_title in titles_texts:
                card_found = True
                break

            next_buttons = driver.find_elements(*locators.PROFILE_PAGINATION_NEXT)

            if not next_buttons:
                break

            next_buttons[0].click()

            wait.until(expected_conditions.presence_of_all_elements_located(locators.PROFILE_CARD_TITLES))

        assert card_found, 'Карточка не найдена ни на одной странице профиля'
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
import locators
import data
import urls

class TestLogin:

    #логин пользователя
    def test_login_success(self, driver):
            
            wait = WebDriverWait(driver, 5)
    
            wait.until(expected_conditions.element_to_be_clickable(locators.BTN_ENTER_REG)).click()
            wait.until(expected_conditions.element_to_be_clickable(locators.INP_ENTER_EMAIL)).send_keys(data.ALREADY_EXIST_ACC['email'])
            wait.until(expected_conditions.element_to_be_clickable(locators.INP_ENTER_PASS)).send_keys(data.ALREADY_EXIST_ACC['password'])
            driver.find_element(*locators.BTN_USER_LOGIN).click()
    
            wait.until(expected_conditions.url_contains(urls.BASE_URL))
    
            assert driver.current_url == urls.LOGIN_URL
            assert wait.until(expected_conditions.visibility_of_element_located(locators.USER_AVATAR))
            assert wait.until(expected_conditions.visibility_of_element_located(locators.USER_NICKNAME))
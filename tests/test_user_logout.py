from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
import locators
import data

class TestLogout:

    #логаут пользователя
    def test_logout_success(self, driver):

        wait = WebDriverWait(driver, 5)
            
        wait.until(expected_conditions.element_to_be_clickable(locators.BTN_ENTER_REG)).click()
        driver.find_element(*locators.INP_ENTER_EMAIL).send_keys(data.ALREADY_EXIST_ACC['email'])
        driver.find_element(*locators.INP_ENTER_PASS).send_keys(data.ALREADY_EXIST_ACC['password'])
        driver.find_element(*locators.BTN_USER_LOGIN).click()

        wait.until(expected_conditions.visibility_of_element_located(locators.USER_AVATAR))
        wait.until(expected_conditions.visibility_of_element_located(locators.USER_NICKNAME))
        wait.until(expected_conditions.element_to_be_clickable(locators.BTN_USER_LOGOUT)).click()

        assert wait.until(expected_conditions.invisibility_of_element_located(locators.USER_AVATAR))
        assert wait.until(expected_conditions.invisibility_of_element_located(locators.USER_NICKNAME))
        assert wait.until(expected_conditions.visibility_of_element_located(locators.BTN_ENTER_REG))
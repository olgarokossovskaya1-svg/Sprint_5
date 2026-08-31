from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
import random
import locators
import data
import urls

class TestRegistration:

    #тест успешной регистрации
    def test_reg_success(self, driver):
        email = f'user_{random.randint(100000, 999999)}@mail.ru'
        password = "OlyaRok123"
        wait = WebDriverWait(driver, 5)

        wait.until(expected_conditions.element_to_be_clickable(locators.BTN_ENTER_REG)).click()
        wait.until(expected_conditions.element_to_be_clickable(locators.BTN_NO_ACC)).click()

        wait.until(expected_conditions.element_to_be_clickable(locators.INP_ENTER_EMAIL)).send_keys(email)
        driver.find_element(*locators.INP_ENTER_PASS).send_keys(password)
        driver.find_element(*locators.INP_SUBMIT_PASS).send_keys(password)
        driver.find_element(*locators.BTN_CREATE_ACC).click()

        wait = WebDriverWait(driver, 10)

        assert wait.until(expected_conditions.url_contains(urls.REGISTRATION_URL))
        assert wait.until(expected_conditions.visibility_of_element_located(locators.USER_AVATAR))
        assert wait.until(expected_conditions.visibility_of_element_located(locators.USER_NICKNAME))

    #тест регистрации пользователя не по маске
    def test_reg_incorrect_email(self, driver):
        email = f'user_{random.randint(100000, 999999)}@mail'
        wait = WebDriverWait(driver, 5)

        wait.until(expected_conditions.element_to_be_clickable(locators.BTN_ENTER_REG)).click()
        wait.until(expected_conditions.element_to_be_clickable(locators.BTN_NO_ACC)).click()
        driver.find_element(*locators.INP_ENTER_EMAIL).send_keys(email)
        driver.find_element(*locators.BTN_CREATE_ACC).click()

        assert wait.until(expected_conditions.visibility_of_element_located(locators.EMAIL_ERROR_BORD))
        assert wait.until(expected_conditions.visibility_of_element_located(locators.PASS_ERROR_BORD))
        assert wait.until(expected_conditions.visibility_of_element_located(locators.SUBMIT_PASS_ERROR_BORD))

        error_message = wait.until(expected_conditions.visibility_of_element_located(locators.REG_ERROR_TEXT))
        assert error_message.text == 'Ошибка'

    #тест регистрации существующего пользователя
    def test_reg_user_already_exist(self, driver):
        wait = WebDriverWait(driver, 5)

        wait.until(expected_conditions.element_to_be_clickable(locators.BTN_ENTER_REG)).click()
        wait.until(expected_conditions.element_to_be_clickable(locators.BTN_NO_ACC)).click()
        
        wait.until(expected_conditions.element_to_be_clickable(locators.INP_ENTER_EMAIL)).send_keys(data.ALREADY_EXIST_ACC['email'])
        wait.until(expected_conditions.element_to_be_clickable(locators.INP_ENTER_PASS)).send_keys(data.ALREADY_EXIST_ACC['password'])
        wait.until(expected_conditions.element_to_be_clickable(locators.INP_SUBMIT_PASS)).send_keys(data.ALREADY_EXIST_ACC['password'])
        wait.until(expected_conditions.element_to_be_clickable(locators.BTN_CREATE_ACC)).click()
    
        assert wait.until(expected_conditions.visibility_of_element_located(locators.EMAIL_ERROR_BORD))
        assert wait.until(expected_conditions.visibility_of_element_located(locators.PASS_ERROR_BORD))
        assert wait.until(expected_conditions.visibility_of_element_located(locators.SUBMIT_PASS_ERROR_BORD))
    
        error_message = wait.until(expected_conditions.visibility_of_element_located(locators.REG_ERROR_TEXT))
        assert error_message.text == 'Ошибка'
    
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

driver = webdriver.Chrome()

driver.get("https://qa-mesto.education-services.ru/")

driver.find_element(By.ID, "email").send_keys("olyarok@mail.ru")
driver.find_element(By.ID, "password").send_keys("123")
driver.find_element(By.CLASS_NAME, "auth-form__button").click()

WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((By.CLASS_NAME, "header__user")))

element = driver.find_element(By.TAG_NAME, "footer")
driver.execute_script("arguments[0].scrollIntoView();", element) 
assert 'Mesto Russia' in element.text

new_cookie = {"name": "my_first_cookie", "value": "15"}
driver.add_cookie(new_cookie)  
driver.delete_cookie("new_cookie") 
new_cookie = {"name": "my_first_cookie", "value": "25"}
driver.add_cookie(new_cookie)  

cookie = driver.get_cookie("my_first_cookie")
assert cookie['value'] == '25'

#driver.quit() 
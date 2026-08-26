from selenium.webdriver.common.by import By

#all buttons
BTN_ENTER_REG = (By.XPATH, "//button[text()='Вход и регистрация']")
BTN_NO_ACC = (By.XPATH, "//button[text()='Нет аккаунта']")
BTN_CREATE_ACC = (By.XPATH, "//button[text()= 'Создать аккаунт']")
BTN_USER_LOGIN = (By.XPATH, "//button[text()= 'Войти']")
BTN_USER_LOGOUT = (By.XPATH, "//button[text()= 'Выйти']")
BTN_USER_AVATAR = (By.CSS_SELECTOR, "button.circleSmall")
BTN_CREATE_ADV = (By.XPATH, "//button[text()= 'Разместить объявление']")
BTN_PUBLISH_ADV = (By.XPATH, "//button[text()= 'Опубликовать']")


#rigistration inputs
INP_ENTER_EMAIL = (By.NAME, 'email')
INP_ENTER_PASS = (By.NAME, 'password')
INP_SUBMIT_PASS = (By.NAME, 'submitPassword')

#inputs with errors
EMAIL_ERROR_BORD = (By.XPATH, "//input[@name='email']/parent::div[contains(@class, 'inputError')]")
PASS_ERROR_BORD = (By.XPATH, "//input[@name='password']/parent::div[contains(@class, 'inputError')]")
SUBMIT_PASS_ERROR_BORD = (By.XPATH, "//input[@name='submitPassword']/parent::div[contains(@class, 'input_inputError')]")
REG_ERROR_TEXT = (By.XPATH, "//span[contains(@class, 'input_span') and text()='Ошибка']")


#header_asserts
USER_AVATAR = (By.CLASS_NAME, 'circleSmall')
USER_NICKNAME = (By.CSS_SELECTOR, 'h3.profileText.name')

#pop_up_create_ad_for_non_auth_users
POP_UP_AUTH_TITLE = (By.XPATH, "//h1[contains(@class,'h1') and contains(., 'Чтобы разместить объявление')]")

#creating_adv
INP_ADV_NAME = (By.NAME, 'name')
INP_ADV_ABOUT = (By.XPATH, "//textarea[@name='description' and @placeholder='Описание товара']")
INP_ADV_COST = (By.NAME, 'price')
DROPDOWN_CATEGORY_ARROW = (By.XPATH, "//input[@name='category']/following-sibling::button[@type='button']")
DROPDOWN_CITY_ARROW = (By.XPATH, "//input[@name='city']/following-sibling::button[@type='button']")

RADIO_NEW = (By.XPATH, "//label[contains(text(), 'Новый')]")
RADIO_USED = (By.XPATH, "//label[contains(text(), 'Б/У')]")

#my_profile
PROFILE_TITLE_MY_ADS = (By.XPATH, "//h1[contains(text(), 'Мои объявления')]")
PROFILE_PAGINATION_NEXT = (By.CSS_SELECTOR, 'button.arrowButton--right')
PROFILE_PAGINATION_COUNTER = (By.XPATH, "//p[contains(@class,'spanGlobal') and contains(normalize-space(), 'из')]")
PROFILE_CARD_TITLES = (By.CSS_SELECTOR, 'div.card div.about h2.h2')
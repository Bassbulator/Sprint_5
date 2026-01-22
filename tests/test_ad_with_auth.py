from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from locators import AdLocators


def test_ad_with_auth_login_before(driver, registered_user, filling_ad_data):

    driver.get("https://qa-desk.stand.praktikum-services.ru/")

    # Получаем email и пароль из фикстуры
    EMAIL, PASSWORD = registered_user

    #Авторизуемся
    driver.find_element(*AdLocators.AUTH_BUTTON).click()
    #Ожидаем появления формы логина
    WebDriverWait(driver, 3).until(
        expected_conditions.visibility_of_element_located(AdLocators.LOGIN_FORM)
        )
    #Вводим email и пароль
    driver.find_element(*AdLocators.EMAIL).send_keys(EMAIL)
    driver.find_element(*AdLocators.PASSWORD).send_keys(PASSWORD)
    driver.find_element(*AdLocators.LOGIN_BUTTON).click()


    #Ожидаем появления аватара и имени пользователя в хедере
    WebDriverWait(driver, 3).until(
        expected_conditions.visibility_of_element_located(AdLocators.AVATAR)
        )
    WebDriverWait(driver, 3).until(
        expected_conditions.visibility_of_element_located(AdLocators.USER_NAME)
        )

    #Нажимаем кнопку "Разместить объявление"
    driver.find_element(*AdLocators.AD_BUTTON).click()

    #Ожидаем появления формы нового объявления
    WebDriverWait(driver, 10).until(
        expected_conditions.visibility_of_element_located(AdLocators.NAME)
        )
    
    NAME, DESCRIPTION = filling_ad_data
    
    #Заполняем поля объявления
    driver.find_element(*AdLocators.NAME).send_keys(NAME)
    WebDriverWait(driver, 10).until(
        expected_conditions.element_to_be_clickable(AdLocators.DESCRIPTION)
        )
    driver.find_element(*AdLocators.DESCRIPTION).send_keys(DESCRIPTION)
    driver.find_element(*AdLocators.PRICE).send_keys("666")
    driver.find_element(*AdLocators.CATEGORY).click()
    WebDriverWait(driver, 10).until(
        expected_conditions.element_to_be_clickable(AdLocators.CATEGORY_ITEM)
        )
    driver.find_element(*AdLocators.CATEGORY_ITEM).click()
    driver.find_element(*AdLocators.CITY_DROPDOWN_BTN).click()
    WebDriverWait(driver, 10).until(
        expected_conditions.element_to_be_clickable(AdLocators.CITY)
        )
    driver.find_element(*AdLocators.CITY).click()
    driver.find_element(*AdLocators.CONDITION).click()
    #Отправляем форму
    driver.find_element(*AdLocators.PUBLISH_BUTTON).click()
    #import pdb
    #pdb.set_trace()
    #Переходим в профиль
    driver.find_element(*AdLocators.AVATAR).click()
    WebDriverWait(driver, 5).until(
        expected_conditions.visibility_of_element_located(AdLocators.AD_CARD_NAME)
        )
    assert driver.find_element(*AdLocators.AD_CARD_NAME).text == NAME

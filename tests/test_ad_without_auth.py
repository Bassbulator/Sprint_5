from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from locators import AdLocators


def test_ad_without_auth_show_login_form(driver):

    driver.get("https://qa-desk.stand.praktikum-services.ru/")

    #Нажимаем кнопку "Разместить объявление"
    driver.find_element(*AdLocators.AD_BUTTON).click()

    #Ожидаем появления формы авторизации
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(AdLocators.LOGIN_FORM))

    #Проверяем наличие формы авторизации
    assert driver.find_element(*AdLocators.LOGIN_FORM).is_displayed()
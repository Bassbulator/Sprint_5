from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from locators import Logout


def test_login(driver, registered_user):
    driver.get("https://qa-desk.stand.praktikum-services.ru/")

    # Получаем email и пароль из фикстуры
    EMAIL, PASSWORD = registered_user

    # Авторизуемся
    driver.find_element(*Logout.AUTH_BUTTON).click()
    driver.find_element(*Logout.EMAIL).send_keys(EMAIL)
    driver.find_element(*Logout.PASSWORD).send_keys(PASSWORD)
    driver.find_element(*Logout.LOGIN_BUTTON).click()

    # Ожидаем появления аватара и имени пользователя в хедере
    WebDriverWait(driver, 3).until(
        expected_conditions.visibility_of_element_located(Logout.AVATAR)
        )
    WebDriverWait(driver, 3).until(
        expected_conditions.visibility_of_element_located(Logout.USER_NAME)
        )

    #Делаем логаут
    driver.find_element(*Logout.LOGOUT_BUTTON).click()

    #Дожидаемся исчезновения элементов
    WebDriverWait(driver, 3).until(expected_conditions.invisibility_of_element_located(Logout.AVATAR))
    WebDriverWait(driver, 3).until(expected_conditions.invisibility_of_element_located(Logout.USER_NAME))

    #Делаем проверки
    assert not driver.find_element(*Logout.AVATAR).is_displayed()
    assert not driver.find_element(*Logout.USER_NAME).is_displayed()
    assert driver.find_element(*Logout.AUTH_BUTTON).is_displayed()
    
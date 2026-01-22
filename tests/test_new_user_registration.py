from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from locators import RegisterLocators


def test_new_user_registration_success(driver, user_credentials):
    driver.get("https://qa-desk.stand.praktikum-services.ru/")

    # Получаем email и пароль из фикстуры
    EMAIL, PASSWORD = user_credentials

    # Авторизуемся
    driver.find_element(*RegisterLocators.AUTH_BUTTON).click()
    # Переходим к регистрации нового пользователя
    driver.find_element(*RegisterLocators.NO_ACCOUNT_BUTTON).click()
    #Ожидаем появления формы регистрации
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(RegisterLocators.REGISTER_FORM))

    #Заполняем форму регистрации
    driver.find_element(*RegisterLocators.EMAIL).send_keys(EMAIL)
    driver.find_element(*RegisterLocators.PASSWORD).send_keys(PASSWORD)
    driver.find_element(*RegisterLocators.CONFIRM_PASSWORD).send_keys(PASSWORD)
    #Ожидаем активации кнопки создания аккаунта и кликаем по ней
    WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(RegisterLocators.CREATE_ACCOUNT_BUTTON))
    driver.find_element(*RegisterLocators.CREATE_ACCOUNT_BUTTON).click()

    #Ожидаем появления аватара и имени пользователя в хедере
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.CSS_SELECTOR, ".circleSmall")))
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.CSS_SELECTOR, ".profileText.name")))

    #Проверяем, что пользователь зарегистрирован и отображется аватар и имя User.
    assert driver.find_element(By.CSS_SELECTOR, "h3.profileText.name").text == "User."
    assert driver.find_element(By.CSS_SELECTOR, ".circleSmall").is_displayed()

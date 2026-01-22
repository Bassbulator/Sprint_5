from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from locators import IncorrectEmailRegistration


def test_registration_incorrect_email_mask_fail_registration(driver, incorrect_email_user):

    driver.get("https://qa-desk.stand.praktikum-services.ru/")

    # Получаем email и пароль из фикстуры
    EMAIL, PASSWORD = incorrect_email_user

    #Авторизуемся
    driver.find_element(*IncorrectEmailRegistration.AUTH_BUTTON).click()
    #Переходим к регистрации нового пользователя
    driver.find_element(*IncorrectEmailRegistration.NO_ACCOUNT_BUTTON).click()
    #Ожидаем появления формы регистрации
    WebDriverWait(driver, 3).until(
        expected_conditions.visibility_of_element_located(IncorrectEmailRegistration.REGISTER_FORM)
        )
    #Заполняем форму регистрации
    driver.find_element(*IncorrectEmailRegistration.EMAIL).send_keys(EMAIL)
    driver.find_element(*IncorrectEmailRegistration.PASSWORD).send_keys(PASSWORD)
    driver.find_element(*IncorrectEmailRegistration.CONFIRM_PASSWORD).send_keys(PASSWORD)
    #Нажимаем на кнопку создания аккаунта
    driver.find_element(*IncorrectEmailRegistration.CREATE_ACCOUNT_BUTTON).click()

    #Ожидаем появления ошибки
    WebDriverWait(driver, 3).until(
        expected_conditions.visibility_of_element_located(IncorrectEmailRegistration.ERROR_MESSAGE)
    )

    #Проверка отображения ошибки
    assert driver.find_element(*IncorrectEmailRegistration.ERROR_MESSAGE).text == "Ошибка"
    #Проверяем, что поля стали красными
    email_border_color = driver.find_element(*IncorrectEmailRegistration.EMAIL_ERROR_INPUT).value_of_css_property("border-color")
    password_border_color = driver.find_element(*IncorrectEmailRegistration.PASSWORD_ERROR_INPUT).value_of_css_property("border-color")
    submit_password_border_color = driver.find_element(*IncorrectEmailRegistration.SUBMIT_PASSWORD_ERROR_INPUT).value_of_css_property("border-color")
    assert "rgb(255, 105, 114)" in email_border_color
    assert "rgb(255, 105, 114)" in password_border_color
    assert "rgb(255, 105, 114)" in submit_password_border_color

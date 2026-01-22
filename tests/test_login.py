from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from locators import Login


def test_login_success(driver, registered_user):
    driver.get("https://qa-desk.stand.praktikum-services.ru/")

    # Получаем email и пароль из фикстуры
    EMAIL, PASSWORD = registered_user

    # Авторизуемся
    driver.find_element(*Login.AUTH_BUTTON).click()
    driver.find_element(*Login.EMAIL).send_keys(EMAIL)
    driver.find_element(*Login.PASSWORD).send_keys(PASSWORD)
    driver.find_element(*Login.LOGIN_BUTTON).click()

    # Ожидаем появления аватара и имени пользователя в хедере
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Login.AVATAR))
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((Login.USER_NAME)))

    assert driver.find_element(By.CSS_SELECTOR, "h3.profileText.name").text == "User."
    assert driver.find_element(By.CSS_SELECTOR, ".circleSmall").is_displayed()
    assert driver.current_url == "https://qa-desk.stand.praktikum-services.ru/login"

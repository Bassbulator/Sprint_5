import pytest
from selenium import webdriver
import random
import string


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()


@pytest.fixture
def user_credentials():
    email = f"{''.join(random.choices(string.ascii_lowercase + string.digits, k=7))}@{''.join(random.choices(string.ascii_lowercase + string.digits, k=7))}.{''.join(random.choices(string.ascii_lowercase, k=3))}"
    password = "test123456"
    
    return email, password


@pytest.fixture
def registered_user(driver):
    email = "user666@user.com"
    password = "test123"
    
    return email, password


@pytest.fixture
def incorrect_email_user():
    email = "usergmail.com"
    password = "test123456"
    
    return email, password


@pytest.fixture
def filling_ad_data():
    letters = string.ascii_letters
    name = f"Объявление{random.randint(1,99)}"
    description = f"{''.join(random.choice(string.ascii_letters + string.digits) for i in range(100))}"

    return name, description

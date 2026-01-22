from selenium.webdriver.common.by import By


class RegisterLocators:

    AUTH_BUTTON = (By.XPATH, "//button[text()='Вход и регистрация']")
    NO_ACCOUNT_BUTTON = (By.XPATH, "//button[text()='Нет аккаунта']")
    EMAIL = (By.NAME, "email")
    PASSWORD = (By.NAME, "password")
    CONFIRM_PASSWORD = (By.NAME, "submitPassword")
    CREATE_ACCOUNT_BUTTON = (By.XPATH, "//div[@class='homePage_modal__zSdUB']/form[@class='popUp_shell__LuyqR']/div[@class='popUp_buttonRow__+W8JD']/button[text()='Создать аккаунт']")
    REGISTER_FORM = (By.CSS_SELECTOR, "form.popUp_shell__LuyqR")


class Login:

    AUTH_BUTTON = (By.XPATH, "//button[text()='Вход и регистрация']")
    EMAIL = (By.CSS_SELECTOR, "input[name='email']")
    PASSWORD = (By.NAME, "password")
    LOGIN_BUTTON = (By.XPATH, ".//form/div[@class='popUp_buttonRow__+W8JD']/button[@type='submit']")
    AVATAR = (By.CSS_SELECTOR, "button.circleSmall")
    USER_NAME = (By.CSS_SELECTOR, "h3.profileText.name")
    LOGIN_FORM = (By.CSS_SELECTOR, "form.popUp_shell__LuyqR")


class Logout(Login):

    LOGOUT_BUTTON = (By.CSS_SELECTOR, ".spanGlobal.btnSmall")


class IncorrectEmailRegistration(RegisterLocators):
    ERROR_MESSAGE = (By.CSS_SELECTOR, "span.input_span__yWPqB")
    EMAIL_ERROR_INPUT = (By.XPATH, "//input[@name='email']/..")
    PASSWORD_ERROR_INPUT = (By.XPATH, "//input[@name='password']/..")
    SUBMIT_PASSWORD_ERROR_INPUT = (By.XPATH, "//input[@name='submitPassword']/..")


class RegisteredUserRegistration(IncorrectEmailRegistration):
    pass


class AdLocators(Login):
    AD_BUTTON = (By.XPATH, ".//button[text()='Разместить объявление']")
    NEW_AD_FORM = (By.CSS_SELECTOR, "form.popUp_shell__LuyqR")
    NAME = (By.NAME, "name")
    CATEGORY = (By.XPATH, ".//div[@class='dropDownMenu_input__itKtw']/input[@name='category']/following-sibling::button[@class='dropDownMenu_arrowDown__pfGL1 dropDownMenu_noDefault__wSKsP']")
    CATEGORY_ITEM = (By.XPATH, ".//div[@class='dropDownMenu_dropMenu__sBxhz']/div[@class='dropDownMenu_options__CmHmm']/button[4]")
    CONDITION = (By.CSS_SELECTOR, "div.radioUnput_inputActive__eC-HY")
    CITY_DROPDOWN_BTN = (By.XPATH, ".//div[@class='dropDownMenu_input__itKtw']/input[@name='city']/following-sibling::button[@class='dropDownMenu_arrowDown__pfGL1 dropDownMenu_noDefault__wSKsP']")
    CITY = (By.XPATH, ".//div[@class='dropDownMenu_dropMenu__sBxhz']/div[@class='dropDownMenu_options__CmHmm']/button[3]")
    DESCRIPTION = (By.CSS_SELECTOR, "textarea.textarea_inputStandart__IoNxq.spanGlobal")
    PRICE = (By.NAME, "price")
    PUBLISH_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
    PROFILE = (By.CSS_SELECTOR, "button.circleSmall")
    AD_CARD_NAME = (By.XPATH, ".//div[@class='profilePage_gridAndPaginaton__togPs']/div/div/div/div[@class='about']/h2[@class='h2']")

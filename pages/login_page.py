import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


class LoginPage:
    LOGIN_PAGE_TITLE = By.XPATH, "//*[text()='Sign in to GitHub']"
    LOGIN_FIELD = By.ID, "login_field"
    PASSWORD_FIELD = By.ID, "password"
    SIGN_IN_BUTTON = By.NAME, "commit"

    def __init__(self, driver):
        self.driver = driver

    def wait_login_page_loaded(self):
        waiter = WebDriverWait(self.driver, 10)
        waiter.until(
            EC.visibility_of_element_located(self.LOGIN_PAGE_TITLE)
        )

    @allure.step("Ввести username, пароль и нажать кнопку Sign in")
    def sign_in(self, username, password):
        self.driver.find_element(*self.LOGIN_FIELD).send_keys(username)
        self.driver.find_element(*self.PASSWORD_FIELD).send_keys(password)
        self.driver.find_element(*self.SIGN_IN_BUTTON).click()

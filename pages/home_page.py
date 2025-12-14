import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


class HomePage:
    HOME_TITLE = By.XPATH, "//h2[text()='Home']"
    NEW_BTN = By.CSS_SELECTOR, "[href='/new']"
    USER_MENU = By.XPATH, "//*[@aria-label='Open user navigation menu']"
    REPOSITORIES_BTN = By.XPATH, "//span[text()='Repositories']/ancestor::a"

    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.waiter = WebDriverWait(driver, timeout)

    def wait_home_page_loaded(self):
        self.waiter.until(
            EC.visibility_of_element_located(self.HOME_TITLE)
        )

    @allure.step("Нажать кнопку New")
    def push_new_btn(self):
        self.driver.find_element(*self.NEW_BTN).click()

    @allure.step("Открыть меню пользователя")
    def open_user_navigation_menu(self):
        self.driver.find_element(*self.USER_MENU).click()

    @allure.step("Нажать кнопку Repositories")
    def push_repositories_btn(self):
        repositories_btn = self.waiter.until(
            EC.element_to_be_clickable(
                self.REPOSITORIES_BTN
            )
        )
        repositories_btn.click()

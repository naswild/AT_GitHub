import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


class RepoPage:
    REPO_TITLE = By.XPATH, "//strong[text()='Quick setup']"
    SETTINGS_BTN = By.XPATH, "//*[@data-content='Settings']"

    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.waiter = WebDriverWait(driver, timeout)

    def wait_repo_page_loaded(self):
        self.waiter.until(
            EC.visibility_of_element_located(self.REPO_TITLE)
        )

    @allure.step("Нажать кнопку Settings")
    def push_settings(self):
        self.driver.find_element(*self.SETTINGS_BTN).click()

    @allure.step("Найти репозиторий с названием {new_name}")
    def find_repo_name(self, new_name) -> str:
        return self.driver.find_element(By.XPATH, f"//*[text()='{new_name}']").text

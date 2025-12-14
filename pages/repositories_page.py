import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


class RepositoriesPage:
    EDIT_PROFILE_BTN = By.XPATH, "//*[text()='Edit profile']"

    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.waiter = WebDriverWait(driver, timeout)

    def wait_repositories_page_loaded(self):
        self.waiter.until(
            EC.visibility_of_element_located(self.EDIT_PROFILE_BTN)
        )

    @allure.step("Выбрать репозиторий с названием {repo_name}")
    def choose_repository(self, repo_name):
        self.driver.find_element(By.XPATH, f"//*[contains(text(), '{repo_name}')]").click()

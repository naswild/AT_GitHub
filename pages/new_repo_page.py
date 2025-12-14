import allure
from selenium.webdriver import Keys, ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


class NewRepoPage:
    CREATE_REPO_TITLE = By.XPATH, "//h1[text()='Create a new repository']"
    REPO_NAME_INPUT = By.ID, "repository-name-input"
    REPO_NAME_VALID = By.XPATH, "//span[@id='RepoNameInput-is-available']"
    CREATE_REPO_BTN = By.XPATH, "//span[text()='Create repository']"
    CREATED_REPO_TITLE = By.XPATH, "//strong[text()='Quick setup']"

    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.waiter = WebDriverWait(self.driver, timeout)

    def wait_new_repo_page_loaded(self):
        self.waiter.until(
            EC.visibility_of_element_located(self.CREATE_REPO_TITLE)
        )

    @allure.step("Ввести новое имя репозитория")
    def input_new_repo_name(self, name: str):
        self.driver.find_element(*self.REPO_NAME_INPUT).send_keys(name, Keys.ENTER)
        self.waiter.until(
            EC.visibility_of_element_located(self.REPO_NAME_VALID)
        )

    @allure.step("Нажать кнопку Create repository")
    def click_create_repository(self):
        create_repo_btn = self.driver.find_element(*self.CREATE_REPO_BTN)
        ActionChains(self.driver).move_to_element(create_repo_btn).perform()
        create_repo_btn.click()

    def wait_next_page_loaded(self):
        self.waiter.until(
            EC.visibility_of_element_located(self.CREATED_REPO_TITLE)
        )

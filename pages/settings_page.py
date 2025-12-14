import allure
from selenium.webdriver import Keys, ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


class SettingsPage:
    SETTINGS_TITLE = By.XPATH, "//h2[text()='General']"
    NEW_NAME_FIELD = By.NAME, "new_name"
    DELETE_BTN = By.ID, "dialog-show-repo-delete-menu-dialog"
    DIALOG_MENU_TITLE = By.ID, "repo-delete-menu-dialog-title"
    PROCEED_DELETE_BTN = By.ID, "repo-delete-proceed-button"
    DELETE_WARNING = By.CSS_SELECTOR, ".flash.mt-3.flash-warn"
    CONFIRM_LABEL = By.XPATH, "//label[@class='FormControl-label']"
    CONFIRMATION_INPUT = By.XPATH, "//input[@data-test-selector='repo-delete-proceed-confirmation']"
    PASSWORD_INPUT = By.ID, "sudo_password"
    DELETE_MSG = By.XPATH, "//div[@role='alert']"
    CHANGE_VISIBILITY_BTN = By.ID, "visibility_menu-button"
    DIALOG_MENU_MAKE_PRIVATE = By.XPATH, "//button[@data-show-dialog-id='visibility-menu-dialog-private']"
    PROCEED_PRIVATE_BTN = By.ID, "repo-visibility-proceed-button-private"
    PRIVATE_REPO_MSG = By.CSS_SELECTOR, ".flex-auto.mb-md-0.mb-2"

    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.waiter = WebDriverWait(driver, timeout)

    def wait_settings_page_loaded(self):
        self.waiter.until(
            EC.visibility_of_element_located(self.SETTINGS_TITLE)
        )

    @allure.step("Изменить имя на {new_name}")
    def change_name(self, new_name: str):
        input_field = self.driver.find_element(*self.NEW_NAME_FIELD)
        input_field.clear()
        input_field.send_keys(new_name, Keys.RETURN)

    @allure.step("Удалить репозиторий")
    def delete_repo(self, user_name: str, repo_name: str, password: str) -> str:
        delete_btn = self.driver.find_element(*self.DELETE_BTN)
        ActionChains(self.driver).move_to_element(delete_btn).perform()
        delete_btn.click()
        self.waiter.until(
            EC.visibility_of_element_located(self.DIALOG_MENU_TITLE)
        )
        self.driver.find_element(*self.PROCEED_DELETE_BTN).click()
        self.waiter.until(
            EC.visibility_of_element_located(self.DELETE_WARNING)
        )
        self.driver.find_element(*self.PROCEED_DELETE_BTN).click()
        self.waiter.until(
            EC.visibility_of_element_located(self.CONFIRM_LABEL)
        )
        confirm_msg = user_name + "/" + repo_name
        self.driver.find_element(*self.CONFIRMATION_INPUT).send_keys(
            confirm_msg)
        self.driver.find_element(*self.PROCEED_DELETE_BTN).click()
        password_elements = self.driver.find_elements(*self.PASSWORD_INPUT)
        if password_elements:
            password_elements[0].send_keys(password, Keys.RETURN)
        return self.driver.find_element(*self.DELETE_MSG).text.strip()

    @allure.step("Изменить видимость репозитория на приватный")
    def change_visibility_for_private(self):
        change_visibility_btn = self.driver.find_element(*self.CHANGE_VISIBILITY_BTN)
        ActionChains(self.driver).move_to_element(change_visibility_btn).perform()
        change_visibility_btn.click()
        self.driver.find_element(*self.DIALOG_MENU_MAKE_PRIVATE).click()
        self.waiter.until(
            EC.text_to_be_present_in_element(self.PROCEED_PRIVATE_BTN,
                                             "I want to make this repository private")
        )
        self.driver.find_element(*self.PROCEED_PRIVATE_BTN).click()
        self.waiter.until(
            EC.text_to_be_present_in_element(self.PROCEED_PRIVATE_BTN,
                                             "I have read and understand these effects")
        )
        self.driver.find_element(*self.PROCEED_PRIVATE_BTN).click()
        self.waiter.until(
            EC.text_to_be_present_in_element(self.PROCEED_PRIVATE_BTN,
                                             "Make this repository private")
        )
        self.driver.find_element(*self.PROCEED_PRIVATE_BTN).click()
        private_repo_msg = self.driver.find_element(*self.PRIVATE_REPO_MSG)
        self.waiter.until(
            EC.visibility_of_element_located(self.PRIVATE_REPO_MSG)
        )
        # ActionChains(self.driver).move_to_element(private_repo_msg).perform()
        return private_repo_msg.text.strip()

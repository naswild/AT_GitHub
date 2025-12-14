import os

import allure
import pytest
from dotenv import load_dotenv

@allure.epic("UI Automation")
@allure.severity("blocker")
class TestUi:
    load_dotenv()
    username = os.getenv("GITHUB_USERNAME")
    password = os.getenv("GITHUB_PASSWORD")
    token = os.getenv("GITHUB_TOKEN")

    @allure.story("Авторизация")
    @allure.feature("AUTHORIZATION")
    @pytest.mark.ui_test
    def test_login(self, login_page, home_page):
        login_page.wait_login_page_loaded()
        login_page.sign_in(self.username, self.password)
        home_page.wait_home_page_loaded()

    @allure.story("Создание нового репозитория")
    @allure.feature("CREATE")
    @pytest.mark.ui_test
    def test_new_repo(self, driver, login_page, home_page, new_repo_page, repository_api, delete_repository):
        login_page.wait_login_page_loaded()
        login_page.sign_in(self.username, self.password)
        home_page.wait_home_page_loaded()
        home_page.push_new_btn()
        new_repo_page.wait_new_repo_page_loaded()
        new_repo_page.input_new_repo_name("test_repo")
        new_repo_page.click_create_repository()
        new_repo_page.wait_next_page_loaded()
        url = driver.current_url

        assert url.endswith("test_repo")


    @allure.story("Редактирование имени репозитория")
    @allure.feature("REPO INFORMATION UPDATE")
    @pytest.mark.ui_test
    def test_rename_repo(self, driver, login_page, home_page, repositories_page, repo_page, settings_page, repository_api):
        repository_api.create_repository(self.token, "test_repo", "test_repo_desc", True)
        login_page.wait_login_page_loaded()
        login_page.sign_in(self.username, self.password)
        home_page.wait_home_page_loaded()
        home_page.open_user_navigation_menu()
        home_page.push_repositories_btn()
        repositories_page.wait_repositories_page_loaded()
        repositories_page.choose_repository("test_repo")
        repo_page.wait_repo_page_loaded()
        repo_page.push_settings()
        settings_page.wait_settings_page_loaded()
        settings_page.change_name("changed_name")
        repo_page.wait_repo_page_loaded()
        new_name = repo_page.find_repo_name("changed_name")
        assert new_name == "changed_name"

        repository_api.delete_repository(self.token, "changed_name")

    @allure.story("Редактирование видимости репозитория")
    @allure.feature("REPO INFORMATION UPDATE")
    @pytest.mark.ui_test
    def test_change_visibility_for_private(self, driver, login_page, home_page, repositories_page, repo_page,
                                           settings_page, repository_api):
        repository_api.create_repository(self.token, "test_repo", "test_repo_desc", False)
        login_page.wait_login_page_loaded()
        login_page.sign_in(self.username, self.password)
        home_page.wait_home_page_loaded()
        home_page.open_user_navigation_menu()
        home_page.push_repositories_btn()
        repositories_page.wait_repositories_page_loaded()
        repositories_page.choose_repository("test_repo")
        repo_page.wait_repo_page_loaded()
        repo_page.push_settings()
        settings_page.wait_settings_page_loaded()
        msg = settings_page.change_visibility_for_private()

        assert msg.endswith("This repository is currently private.")

        repository_api.delete_repository(self.token, "test_repo")

    @allure.story("Удаление репозитория")
    @allure.feature("DELETE")
    @pytest.mark.ui_test
    def test_delete_repo(self, driver, login_page, home_page, repositories_page, repo_page, settings_page, repository_api, create_repo):
        login_page.wait_login_page_loaded()
        login_page.sign_in(self.username, self.password)
        home_page.wait_home_page_loaded()
        home_page.open_user_navigation_menu()
        home_page.push_repositories_btn()
        repositories_page.wait_repositories_page_loaded()
        repositories_page.choose_repository("test_repo")
        repo_page.wait_repo_page_loaded()
        repo_page.push_settings()
        settings_page.wait_settings_page_loaded()
        text_msg = settings_page.delete_repo(self.username, "test_repo", self.password)

        assert text_msg.startswith("Your repository")
        assert text_msg.endswith("was successfully deleted.")

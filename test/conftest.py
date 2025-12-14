import os

import pytest
from dotenv import load_dotenv
from selenium import webdriver

from api_pages.RepositoryApi import RepositoryApi
from pages.login_page import LoginPage
from pages.home_page import HomePage
from pages.new_repo_page import NewRepoPage
from pages.repo_page import RepoPage
from pages.repositories_page import RepositoriesPage
from pages.settings_page import SettingsPage

load_dotenv()
base_url = os.getenv("BASE_URL")
token = os.getenv("GITHUB_TOKEN")
@pytest.fixture()
def driver():
    driver = webdriver.Chrome()
    driver.get("https://github.com/login")
    driver.implicitly_wait(10)
    driver.maximize_window()
    yield driver
    driver.quit()

@pytest.fixture()
def login_page(driver):
    return LoginPage(driver)

@pytest.fixture()
def home_page(driver):
    return HomePage(driver)

@pytest.fixture()
def new_repo_page(driver):
    return NewRepoPage(driver)

@pytest.fixture()
def repositories_page(driver):
    return RepositoriesPage(driver)

@pytest.fixture()
def repo_page(driver):
    return RepoPage(driver)

@pytest.fixture()
def settings_page(driver):
    return SettingsPage(driver)

@pytest.fixture()
def repository_api():
    return RepositoryApi(base_url)

@pytest.fixture()
def create_delete_private_repo(repository_api):
    new_repository = repository_api.create_repository(token, "test_repo", "test_desc", True)
    yield new_repository
    repository_api.delete_repository(token, "test_repo")

@pytest.fixture()
def create_repo(repository_api):
    new_repository = repository_api.create_repository(token, "test_repo", "test_desc", True)
    yield new_repository

@pytest.fixture()
def delete_repository(repository_api):
    yield
    repository_api.delete_repository(token, "test_repo")
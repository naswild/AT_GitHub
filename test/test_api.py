import os

import allure
import pytest
from dotenv import load_dotenv

@allure.epic("API Automation")
@allure.severity("blocker")
class TestApi:
    load_dotenv()
    token = os.getenv("GITHUB_TOKEN")

    @allure.story("Работа с репозиториями")
    @allure.feature("CRUD OPERATIONS")
    @pytest.mark.api_test
    def test_get_repository_list(self, repository_api):
        response = repository_api.get_repository_list()

        assert response.status_code == 200
        assert response.json() is not None
        assert len(response.json()) > 0

    @allure.story("Работа с репозиториями")
    @allure.feature("CRUD OPERATIONS")
    @pytest.mark.api_test
    def test_get_private_repository_with_authentification(self, repository_api, create_delete_private_repo):
        response = repository_api.get_repository("test_repo", self.token)

        assert response.status_code == 200
        assert response.json().get("name") == "test_repo"
        assert response.json().get("private") == True


    @allure.story("Работа с репозиториями")
    @allure.feature("CRUD OPERATIONS")
    @pytest.mark.api_test
    def test_get_private_repository_without_authentification(self, repository_api, create_delete_private_repo):
        response = repository_api.get_repository("test_repo")

        assert response.status_code == 404
        assert response.json().get("message") == "Not Found"
        assert response.json().get("status") == "404"

    @allure.story("Работа с репозиториями")
    @allure.feature("CRUD OPERATIONS")
    @pytest.mark.api_test
    def test_create_private_repository(self, repository_api, delete_repository):
        response = repository_api.create_repository(self.token, "test_repo", "test_repo_desc", True)

        assert response.status_code == 201
        assert response.json().get("name") == "test_repo"
        assert response.json().get("private") == True

    @allure.story("Работа с репозиториями")
    @allure.feature("CRUD OPERATIONS")
    @pytest.mark.api_test
    def test_delete_repository(self, repository_api, create_repo):
        response = repository_api.delete_repository(self.token, "test_repo")

        assert response.status_code == 204

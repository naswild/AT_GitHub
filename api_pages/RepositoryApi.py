import os

import allure
import requests
from dotenv import load_dotenv


class RepositoryApi:

    load_dotenv()
    username = os.getenv("GITHUB_USERNAME")

    GET_REPOSITORY_LIST = "/users/" + username + "/repos"
    GET_REPOSITORY = "/repos/" + username + "/"
    CREATE_REPOSITORY = "/user/repos"
    DELETE_REPOSITORY = "/repos/" + username + "/"

    def __init__(self, url):
        self.url = url

    @allure.step("Получить список репозиториев")
    def get_repository_list(self) -> requests.Response:
        return requests.get(self.url + self.GET_REPOSITORY_LIST)

    @allure.step("Получить информацию о репозитории с названием {repo_name}")
    def get_repository(self, repo_name: str, token=None) -> requests.Response:
        my_headers = self.build_header(token)
        return requests.get(self.url + self.GET_REPOSITORY + repo_name, headers=my_headers)

    @allure.step("Создать репозиторий")
    def create_repository(self, token, repo_name, repo_description, is_private) -> requests.Response:
        my_headers = self.build_header(token)
        body = {
            "name": repo_name,
            "description": repo_description,
            "private": is_private
        }
        return requests.post(self.url + self.CREATE_REPOSITORY, headers=my_headers, json=body)

    @allure.step("Удалить репозиторий с названием {repo_name}")
    def delete_repository(self, token, repo_name):
        my_headers = self.build_header(token)
        return requests.delete(self.url + self.DELETE_REPOSITORY + repo_name, headers=my_headers)

    def build_header(self, token) -> dict:
        if token is None:
            return {}
        return {
            "Authorization": "Bearer " + token
        }

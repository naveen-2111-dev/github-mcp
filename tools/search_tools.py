import config.env_config as env
import requests

class SearchTools:
    def __init__(self):
        self.base_url = f"{env.EnvConfig().get_github_base_url()}/search"

    def search_users(self, query):
        url = f"{self.base_url}/users"
        params = {'q': query}
        response = requests.get(url, params=params)
        if response.status_code == 200:
            return response.json()
        else:
            return "user not found"
        
    def search_repositories(self, query):
        url = f"{self.base_url}/repositories"
        params = {'q': query}
        response = requests.get(url, params=params)
        if response.status_code == 200:
            return response.json()
        else:
            return "repository not found"
        
    def search_code(self, query):
        url = f"{self.base_url}/code"
        params = {'q': query}
        response = requests.get(url, params=params)
        if response.status_code == 200:
            return response.json()
        else:
            return "code not found"
        
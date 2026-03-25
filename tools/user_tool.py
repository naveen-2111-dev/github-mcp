import requests
import config.env_config as env

class UserTool:
    def __init__(self, user_name: str):
        self.base_url = env.EnvConfig().get_github_base_url()
        self.user_name = user_name
        self.url = f"{self.base_url}/users/{self.user_name}"

    def _get(self, url):
        response = requests.get(url)
        if response.status_code == 200:
            return response.json()
        return {"error": f"Failed. Status code: {response.status_code}"}

    def get_user_profile(self):
        return self._get(self.url)

    def get_user_repositories(self):
        return self._get(f"{self.url}/repos?per_page=100")

    def get_user_followers(self):
        return self._get(f"{self.url}/followers?per_page=100")

    def get_user_following(self):
        return self._get(f"{self.url}/following?per_page=100")

    def get_user_gists(self):
        return self._get(f"{self.url}/gists?per_page=100")

    def get_user_starred_repositories(self):
        return self._get(f"{self.url}/starred?per_page=100")

    def get_mutual_followers(self, other_user_name: str):
        response1 = requests.get(f"{self.url}/followers?per_page=100")
        response2 = requests.get(f"{self.base_url}/users/{other_user_name}/followers?per_page=100")

        if response1.status_code == 200 and response2.status_code == 200:
            followers_a = {f["login"] for f in response1.json()}
            followers_b = {f["login"] for f in response2.json()}
            return list(followers_a & followers_b)

        return {"error": "Failed to fetch followers"}
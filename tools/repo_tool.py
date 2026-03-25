import config.env_config as env
import requests
import base64

class RepoTool:
    def __init__(self, owner: str):
        self.base_url = env.EnvConfig().get_github_base_url()
        self.url = f"{self.base_url}/repos/{owner}"

    def _get(self, url):
        response = requests.get(url)
        if response.status_code == 200:
            return response.json()
        return {"error": f"Failed. Status code: {response.status_code}"}

    def get_repo_details(self, repo_name: str):
        return self._get(f"{self.url}/{repo_name}")

    def get_repo_contents(self, repo_name: str):
        return self._get(f"{self.url}/{repo_name}/contents")

    def get_repo_path_contents(self, repo_name: str, path: str):
        url = f"{self.url}/{repo_name}/contents/{path}"
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()

            if isinstance(data, dict) and data.get("type") == "file":
                encoded = data.get("content", "")
                try:
                    decoded = base64.b64decode(encoded).decode("utf-8")
                except Exception:
                    decoded = None

                return {
                    "name": data.get("name"),
                    "path": data.get("path"),
                    "content": decoded
                }

            return data

        return {"error": f"Failed. Status code: {response.status_code}"}

    def get_repo_readme(self, repo_name: str):
        url = f"{self.url}/{repo_name}/readme"
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()
            encoded = data.get("content", "")
            try:
                decoded = base64.b64decode(encoded).decode("utf-8")
            except Exception:
                decoded = None

            return {
                "name": data.get("name"),
                "path": data.get("path"),
                "content": decoded
            }

        return {"error": f"Failed. Status code: {response.status_code}"}

    def get_repo_branches(self, repo_name: str):
        return self._get(f"{self.url}/{repo_name}/branches?per_page=100")

    def get_repo_tags(self, repo_name: str):
        return self._get(f"{self.url}/{repo_name}/tags?per_page=100")

    def get_repo_contributors(self, repo_name: str):
        return self._get(f"{self.url}/{repo_name}/contributors?per_page=100")

    def get_repo_commits(self, repo_name: str):
        return self._get(f"{self.url}/{repo_name}/commits?per_page=100")

    def get_repo_issues(self, repo_name: str):
        return self._get(f"{self.url}/{repo_name}/issues?per_page=100")

    def get_repo_stargazers(self, repo_name: str):
        return self._get(f"{self.url}/{repo_name}/stargazers?per_page=100")

    def get_repo_forks(self, repo_name: str):
        return self._get(f"{self.url}/{repo_name}/forks?per_page=100")

    def get_repo_watchers(self, repo_name: str):
        return self._get(f"{self.url}/{repo_name}/watchers?per_page=100")

    def get_repo_pull_requests(self, repo_name: str):
        return self._get(f"{self.url}/{repo_name}/pulls?per_page=100")
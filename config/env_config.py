from dotenv import load_dotenv
import os

load_dotenv()

class EnvConfig:
    def __init__(self):
        self._github_base_url = "https://api.github.com"
        self._groq_api_key = os.getenv("GROQ_API_KEY")
        
    def get_github_base_url(self):
        return self._github_base_url

    def get_groq_api_key(self):
        return self._groq_api_key
from github import Github
from github import Auth
import os


def list_repositories():
    try:
        g = _login()
        return [repo.name for repo in g.get_user().get_repos()]
    finally:
        g.close()

class Content:
    def __init__(self, repo_name: str, path: str = "", type: str = "file", size: int = 0):
        self.repo_name = repo_name
        self.path = path
        self.type = type
        self.size = size

def list_files(repo_name: str, path: str = "") -> list[Content]:
    try:
        g = _login()
        repo = g.get_user().get_repo(repo_name)
        contents = repo.get_contents(path)

        if isinstance(contents, list):
            return [
                Content(repo_name=repo_name, path=content.path, type=content.type, size=content.size) 
                    for content in contents
            ]
        else:
            return [Content(repo_name=repo_name, path=contents.path, type=contents.type, size=contents.size)]   
    finally:
        g.close()

def get_file_content(repo_name: str, file_path: str) -> str:
    try:
        g = _login()
        repo = g.get_user().get_repo(repo_name)
        file_content = repo.get_contents(file_path)
        return file_content.decoded_content.decode("utf-8")
    finally:
        g.close()

def _login() -> Github:
        auth = Auth.Token(os.getenv("GITHUB_TOKEN"))
        return Github(auth=auth)


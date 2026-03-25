from fastapi import APIRouter
from tools.repo_tool import RepoTool

router = APIRouter()

@router.get("/repo/details", operation_id="get_repo_details")
def get_repo_details(owner: str, repo: str):
    return RepoTool(owner).get_repo_details(repo)


@router.get("/repo/contents", operation_id="get_repo_contents")
def get_repo_contents(owner: str, repo: str):
    return RepoTool(owner).get_repo_contents(repo)


@router.get("/repo/path", operation_id="get_repo_path_contents")
def get_repo_path_contents(owner: str, repo: str, path: str):
    return RepoTool(owner).get_repo_path_contents(repo, path)


@router.get("/repo/readme", operation_id="get_repo_readme")
def get_repo_readme(owner: str, repo: str):
    return RepoTool(owner).get_repo_readme(repo)


@router.get("/repo/branches", operation_id="get_repo_branches")
def get_repo_branches(owner: str, repo: str):
    return RepoTool(owner).get_repo_branches(repo)


@router.get("/repo/tags", operation_id="get_repo_tags")
def get_repo_tags(owner: str, repo: str):
    return RepoTool(owner).get_repo_tags(repo)


@router.get("/repo/contributors", operation_id="get_repo_contributors")
def get_repo_contributors(owner: str, repo: str):
    return RepoTool(owner).get_repo_contributors(repo)


@router.get("/repo/commits", operation_id="get_repo_commits")
def get_repo_commits(owner: str, repo: str):
    return RepoTool(owner).get_repo_commits(repo)


@router.get("/repo/issues", operation_id="get_repo_issues")
def get_repo_issues(owner: str, repo: str):
    return RepoTool(owner).get_repo_issues(repo)


@router.get("/repo/stargazers", operation_id="get_repo_stargazers")
def get_repo_stargazers(owner: str, repo: str):
    return RepoTool(owner).get_repo_stargazers(repo)


@router.get("/repo/forks", operation_id="get_repo_forks")
def get_repo_forks(owner: str, repo: str):
    return RepoTool(owner).get_repo_forks(repo)


@router.get("/repo/watchers", operation_id="get_repo_watchers")
def get_repo_watchers(owner: str, repo: str):
    return RepoTool(owner).get_repo_watchers(repo)


@router.get("/repo/pulls", operation_id="get_repo_pull_requests")
def get_repo_pull_requests(owner: str, repo: str):
    return RepoTool(owner).get_repo_pull_requests(repo)
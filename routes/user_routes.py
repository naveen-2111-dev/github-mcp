from fastapi import APIRouter
from tools.user_tool import UserTool

router = APIRouter()

@router.get("/user/profile", operation_id="get_user_profile")
def get_user_profile(username: str):
    return UserTool(username).get_user_profile()


@router.get("/user/repos", operation_id="get_user_repositories")
def get_user_repositories(username: str):
    return UserTool(username).get_user_repositories()


@router.get("/user/followers", operation_id="get_user_followers")
def get_user_followers(username: str):
    return UserTool(username).get_user_followers()


@router.get("/user/following", operation_id="get_user_following")
def get_user_following(username: str):
    return UserTool(username).get_user_following()


@router.get("/user/gists", operation_id="get_user_gists")
def get_user_gists(username: str):
    return UserTool(username).get_user_gists()


@router.get("/user/starred", operation_id="get_user_starred_repositories")
def get_user_starred_repositories(username: str):
    return UserTool(username).get_user_starred_repositories()


@router.get("/user/mutual-followers", operation_id="get_mutual_followers")
def get_mutual_followers(username: str, other_username: str):
    return UserTool(username).get_mutual_followers(other_username)
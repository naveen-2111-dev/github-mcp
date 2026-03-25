from fastapi import APIRouter
from tools.search_tools import SearchTools

router = APIRouter()

@router.get("/search/users", operation_id="search_users")
def search_users(query: str):
    return SearchTools().search_users(query)


@router.get("/search/repositories", operation_id="search_repositories")
def search_repositories(query: str):
    return SearchTools().search_repositories(query)


@router.get("/search/code", operation_id="search_code")
def search_code(query: str):
    return SearchTools().search_code(query)
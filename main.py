from fastapi import FastAPI
from fastapi_mcp import FastApiMCP
import uvicorn
from routes.user_routes import router as user
from routes.repo_routes import router as repo
from routes.search_routes import router as search
from routes.inbound_mcp_route import router as inbound_mcp

app = FastAPI()

app.include_router(user)
app.include_router(repo)
app.include_router(search)
app.include_router(inbound_mcp)

mcp = FastApiMCP(
    app,
    include_operations=[
        "get_repo_details",
        "get_repo_contents",
        "get_repo_path_contents",
        "get_repo_readme",
        "get_repo_branches",
        "get_repo_tags",
        "get_repo_contributors",
        "get_repo_commits",
        "get_repo_issues",
        "get_repo_stargazers",
        "get_repo_forks",
        "get_repo_watchers",
        "get_repo_pull_requests",
        "search_users",
        "search_repositories",
        "search_code",
        "get_user_profile",
        "get_user_repositories",
        "get_user_followers",
        "get_user_following",
        "get_user_gists",
        "get_user_starred_repositories",
        "get_mutual_followers",
    ]
)

mcp.mount_http()

@app.get("/")
def read_root():
    return app.openapi()

if __name__ == "__main__":
    uvicorn.run("main:app", port=8080, host="0.0.0.0", reload=True)

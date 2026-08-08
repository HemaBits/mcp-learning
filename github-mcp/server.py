from fastmcp import FastMCP
from github import Github
from dotenv import load_dotenv
import os

load_dotenv()

mcp = FastMCP("GitHub")

token = os.getenv("GITHUB_TOKEN")
github = Github(token)


@mcp.tool()
def get_user() -> str:
    """Returns the authenticated GitHub user."""

    user = github.get_user()

    return f"""
Username : {user.login}
Name     : {user.name}
Followers: {user.followers}
Following: {user.following}
Public Repositories: {user.public_repos}
"""

@mcp.tool()
def list_repositories() -> str:
    """Returns all GitHub repositories."""

    repos = github.get_user().get_repos()

    repo_names = []

    for repo in repos:
        repo_names.append(repo.name)

    return "\n".join(repo_names)


@mcp.tool()
def create_repository(repo_name: str) -> str:
    """Creates a new GitHub repository."""

    user = github.get_user()

    repo = user.create_repo(repo_name)

    return f"Repository '{repo.name}' created successfully!"


@mcp.tool()
def list_branches(repo_name: str) -> str:
    """Lists all branches in a repository."""

    repo = github.get_user().get_repo(repo_name)

    branches = repo.get_branches()

    branch_names = []

    for branch in branches:
        branch_names.append(branch.name)

    return "\n".join(branch_names)


@mcp.tool()
def list_issues(repo_name: str) -> str:
    """Lists all issues in a repository."""

    repo = github.get_user().get_repo(repo_name)

    issues = repo.get_issues(state="all")

    issue_list = []

    for issue in issues:
        issue_list.append(f"#{issue.number} - {issue.title}")

    if not issue_list:
        return "No issues found."

    return "\n".join(issue_list)


@mcp.tool()
def create_file(repo_name: str, file_name: str, content: str) -> str:
    """Creates a new file in a GitHub repository."""

    repo = github.get_user().get_repo(repo_name)

    repo.create_file(
        path=file_name,
        message=f"Created {file_name}",
        content=content
    )

    return f"{file_name} created successfully!"


@mcp.tool()
def read_file(repo_name: str, file_name: str) -> str:
    """Reads a file from a GitHub repository."""

    repo = github.get_user().get_repo(repo_name)

    file = repo.get_contents(file_name)

    return file.decoded_content.decode("utf-8")



@mcp.tool()
def update_file(repo_name: str, file_name: str, new_content: str) -> str:
    """Updates a file in a GitHub repository."""

    repo = github.get_user().get_repo(repo_name)

    file = repo.get_contents(file_name)

    repo.update_file(
        path=file.path,
        message=f"Updated {file_name}",
        content=new_content,
        sha=file.sha
    )

    return f"{file_name} updated successfully!"


@mcp.tool()
def delete_file(repo_name: str, file_name: str) -> str:
    """Deletes a file from a GitHub repository."""

    repo = github.get_user().get_repo(repo_name)

    file = repo.get_contents(file_name)

    repo.delete_file(
        path=file.path,
        message=f"Deleted {file_name}",
        sha=file.sha
    )

    return f"{file_name} deleted successfully!"




if __name__ == "__main__":
    mcp.run()
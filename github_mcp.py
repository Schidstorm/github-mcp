from mcp.server.fastmcp import FastMCP
import github_helper

mcp = FastMCP("github")

def run():
    mcp.run(transport='stdio')

@mcp.tool()
async def get_repositories() -> str:
    """Get repository names of the current user.
    """
    repos = github_helper.list_repositories()
    return "\n---\n".join(repos)

@mcp.tool()
async def list_repository_files(repository: str, path: str) -> str:
    """List files in a GitHub repository at a given path.

    Args:
        repository: The name of the repository.
        path: The path within the repository to list files from.
    """
    files = github_helper.list_files(repository, path)
    formattedFiles = []
    for file in files:  # Only show next 5 periods
        formattedFile = f"""
{file.path}:
Type: {file.type}
Size: {file.size} bytes
"""
        formattedFiles.append(formattedFile)

    return "\n---\n".join(formattedFiles)

@mcp.tool()
async def get_repository_file_content(repository: str, path: str) -> str:
    """Get the content of a file in a GitHub repository.

    Args:
        repository: The name of the repository.
        path: The path within the repository to the file.
    """
    try:
        content = github_helper.get_file_content(repository, path)
    except Exception as e:
        if "404" in str(e):
            raise ValueError(f"File '{path}' not found in repository '{repository}'. It may not exist or you may not have access to it.")
        elif "403" in str(e):
            raise ValueError(f"Access denied to '{path}' in repository '{repository}'. Check your GitHub token permissions.")
        else:
            raise

    return content
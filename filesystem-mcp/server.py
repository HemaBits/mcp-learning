from fastmcp import FastMCP
import os

mcp = FastMCP("Filesystem")

# ---------------- TOOLS ----------------

@mcp.tool()
def list_files() -> list[str]:
    """List all files inside sample_files."""
    return os.listdir("sample_files")


@mcp.tool()
def read_file(filename: str) -> str:
    """Read a file."""
    with open(f"sample_files/{filename}", "r") as file:
        return file.read()


@mcp.tool()
def create_file(filename: str, content: str) -> str:
    """Create a new file."""
    with open(f"sample_files/{filename}", "w") as file:
        file.write(content)
    return f"{filename} created successfully."


@mcp.tool()
def write_file(filename: str, content: str) -> str:
    """Overwrite the contents of a file."""
    with open(f"sample_files/{filename}", "w") as file:
        file.write(content)
    return f"{filename} updated successfully."


@mcp.tool()
def delete_file(filename: str) -> str:
    """Delete a file."""
    os.remove(f"sample_files/{filename}")
    return f"{filename} deleted successfully."


@mcp.tool()
def rename_file(old_name: str, new_name: str) -> str:
    """Rename a file."""
    os.rename(
        f"sample_files/{old_name}",
        f"sample_files/{new_name}"
    )
    return f"{old_name} renamed to {new_name}."


# ---------------- RESOURCES ----------------

@mcp.resource("filesystem://count")
def file_count() -> str:
    """Returns the number of files."""
    count = len(os.listdir("sample_files"))
    return f"Total files: {count}"


@mcp.resource("filesystem://files")
def file_list() -> str:
    """Returns all filenames."""
    return "\n".join(os.listdir("sample_files"))


# ---------------- PROMPT ----------------

@mcp.prompt()
def summarize_file(filename: str) -> str:
    """Prompt to summarize a file."""
    return f"Read the contents of {filename} and provide a short summary."


# ---------------- RUN SERVER ----------------

if __name__ == "__main__":
    mcp.run()
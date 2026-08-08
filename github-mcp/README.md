# GitHub MCP Server 🚀

A Model Context Protocol (MCP) server built using **FastMCP** that integrates with the **GitHub API**.

This project allows Claude Desktop (or any MCP-compatible client) to interact with GitHub through custom MCP tools.

---

# Features

This MCP server currently supports:

- Get GitHub Profile
- List Repositories
- Create Repository
- List Branches
- List Issues
- Create Issues
- Create Files
- Read Files
- Update Files
- Delete Files

---

# Tech Stack

- Python
- FastMCP
- PyGithub
- python-dotenv
- GitHub API
- Claude Desktop

---

# Project Structure

```
github-mcp/
│
├── server.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
├── screenshots/
└── venv/
```

---

# Prerequisites

Before running this project, make sure you have:

- Python 3.12+
- Git
- VS Code
- Claude Desktop
- GitHub Account

---

# Installation

## Clone the Repository

```bash
git clone <repository-url>

cd github-mcp
```

---

## Create Virtual Environment

macOS / Linux

```bash
python3 -m venv venv
```

Activate it

```bash
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# GitHub Personal Access Token

Create a Personal Access Token from GitHub.

GitHub

→ Settings

→ Developer Settings

→ Personal Access Tokens

→ Fine-grained Token

Grant the required permissions.

---

# Create .env File

Create a file named

```
.env
```

Inside it write

```env
GITHUB_TOKEN=your_personal_access_token
```

---

# Running the Server

Start the MCP server

```bash
python server.py
```

---

# Testing using FastMCP Inspector

Run

```bash
fastmcp dev inspector server.py
```

Open the Inspector.

Test every tool individually.

---

# Connecting to Claude Desktop

Open

```
~/Library/Application Support/Claude/claude_desktop_config.json
```

Add

```json
{
  "mcpServers": {
    "github-mcp": {
      "command": "/path/to/venv/bin/python",
      "args": [
        "/path/to/server.py"
      ]
    }
  }
}
```

Restart Claude Desktop.

---

# Example Prompts

After connecting to Claude Desktop, try:

```
Show my GitHub profile.

List my repositories.

Create a repository named AI-Learning.

List all branches.

Create an issue.

Read README.md.

Delete a file.
```

---

# Screenshots

## Project Structure

![Project Structure](screenshots/project-structure.png)

---

## Claude Desktop Connected

Shows the GitHub MCP server successfully connected and running inside Claude Desktop.

![Claude Connected](screenshots/claude-connected.png)

---

## Claude Using GitHub MCP

Claude invoking the GitHub MCP server to list GitHub repositories.

![Claude Demo](screenshots/claude-demo.png)

---

## FastMCP Inspector - Available Tools

The FastMCP Inspector displaying all available tools exposed by the GitHub MCP server.

![FastMCP Inspector Tools](screenshots/fastmcp-inspector-tools.png)

---

## FastMCP Inspector - Server Console

Server logs displayed in the FastMCP Inspector after launching the MCP server.

![FastMCP Inspector Console](screenshots/fastmcp-inspector-console.png)

---

## GitHub Repository

The final GitHub repository after publishing the project.

![GitHub Repository](screenshots/github-repository.png)

# Future Improvements

- Pull Request Management
- GitHub Actions
- Commit History
- Repository Search
- AI Code Review
- GitHub + RAG Integration

---

# Author

Hema K R

Bangalore Institute of Technology

Aspiring AI / ML Engineer
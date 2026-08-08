# Filesystem MCP Server 📁

A **Model Context Protocol (MCP)** server built using **FastMCP** that performs common file system operations on local files and directories.

This project was created to learn how MCP servers interact with the local file system and how to expose file operations as MCP tools that can be used by MCP-compatible clients such as Claude Desktop.

---

# Features

This MCP server supports:

- Read a file
- Write to a file
- List files in a directory
- Access MCP Resources
- Use MCP Prompts

---

# Tech Stack

- Python
- FastMCP

---

# Project Structure

```
filesystem-mcp/
│
├── server.py
├── sample_files/
│   ├── student.txt
│   └── notes.txt
├── README.md
├── requirements.txt
├── .gitignore
└── venv/
```

---

# Prerequisites

Before running this project, make sure you have:

- Python 3.12+
- Git
- VS Code
- FastMCP

---

# Installation

## Clone the Repository

```bash
git clone <repository-url>

cd filesystem-mcp
```

---

## Create a Virtual Environment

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

# Running the Server

Start the MCP server:

```bash
python server.py
```

---

# Testing with FastMCP Inspector

Launch the Inspector:

```bash
fastmcp dev inspector server.py
```

This opens the FastMCP Inspector in your browser, allowing you to test each tool, resource, and prompt exposed by the server.

---

# Sample Files

The project contains sample files for testing:

```
sample_files/
├── student.txt
└── notes.txt
```

These files can be used to test reading, writing, and listing operations.

---

# Available MCP Tools

| Tool | Description |
|------|-------------|
| Read File | Reads the contents of a specified file |
| Write File | Writes content to a specified file |
| List Directory | Lists files and folders inside a directory |

---

# MCP Resources

This project demonstrates how to expose **Resources** through MCP.

Resources provide structured information that clients can retrieve without calling a tool.

---

# MCP Prompts

This project demonstrates reusable **MCP Prompts**.

Prompts help guide AI assistants to perform common filesystem tasks consistently.

---

# Example Prompts

After connecting this server to an MCP client, try:

```
Read the contents of student.txt.

Write "Hello MCP" into notes.txt.

List all files inside sample_files.

Show the available filesystem resources.

Use the filesystem prompt to summarize a file.
```

---

# Learning Outcomes

By building this project, I learned:

- How to build a filesystem MCP server
- Creating MCP tools
- Working with local files and directories
- Understanding MCP Resources
- Understanding MCP Prompts
- Testing MCP servers using FastMCP Inspector

---

# Future Improvements

- Delete files
- Rename files
- Copy files
- Move files
- Search for files
- Recursive directory listing
- File metadata support

---

# Author

Hema K R

B.E. Electrical Engineering

Bangalore Institute of Technology

Aspiring AI / ML Engineer
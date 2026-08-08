# Calculator MCP Server 🧮

A simple **Model Context Protocol (MCP)** server built using **FastMCP** that provides basic arithmetic operations.

This project was created to understand the fundamentals of building MCP servers, creating MCP tools, and integrating them with MCP-compatible clients such as Claude Desktop.

---

# Features

This MCP server supports the following operations:

- Addition
- Subtraction
- Multiplication
- Division

---

# Tech Stack

- Python
- FastMCP

---

# Project Structure

```
calculator-mcp/
│
├── server.py
├── README.md
├── .gitignore
├── student.txt
└── venv/
```

---

# Prerequisites

Before running this project, ensure you have:

- Python 3.12+
- Git
- VS Code
- FastMCP

---

# Installation

## Clone the Repository

```bash
git clone <repository-url>

cd calculator-mcp
```

---

## Create a Virtual Environment

macOS / Linux

```bash
python3 -m venv venv
```

Activate the virtual environment:

```bash
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install fastmcp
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

This opens the FastMCP Inspector in your browser, where you can test each calculator tool interactively.

---

# Available MCP Tools

| Tool | Description |
|------|-------------|
| `add()` | Adds two numbers |
| `subtract()` | Subtracts one number from another |
| `multiply()` | Multiplies two numbers |
| `divide()` | Divides one number by another |

---

# Example Prompts

After connecting the server to an MCP client, try:

```
Add 25 and 15.

Subtract 40 from 75.

Multiply 18 by 12.

Divide 100 by 5.
```

---

# Learning Outcomes

By building this project, I learned:

- How to create an MCP server
- How to define MCP tools using FastMCP
- Running an MCP server locally
- Testing tools using FastMCP Inspector
- Understanding the basic MCP workflow

---

# Future Improvements

- Power calculation
- Square root
- Modulus operation
- Scientific calculator functions
- Input validation and error handling

---

# Author

Hema K R

B.E. Electrical Engineering

Bangalore Institute of Technology

Aspiring AI / ML Engineer
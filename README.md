# MCP Toolbox for Databases + FastMCP Server

This project demonstrates how to use the **MCP Toolbox for Databases** with a **FastMCP** server to build and expose database tools that can be invoked by LLM-based agents or applications.

## 🧰 MCP Toolbox for Databases

The [MCP Toolbox](https://github.com/googleapis/genai-toolbox) provides a command-line interface and UI for running MCP-compatible tools locally.

Use it to inspect, test, and run database-related tools defined in your `toolbox.yaml`.

### Run Toolbox UI

```bash
toolbox --ui --tools-file toolbox.yaml
```

This launches a local MCP Toolbox interface where you can browse and execute tools directly.

## ⚡ FastMCP Server

[FastMCP](https://pypi.org/project/fastmcp/) is a high-performance MCP server framework for Python.
It allows you to define and expose MCP tools using simple async functions.

### Run FastMCP Server

```bash
fastmcp run main.py:mcp --transport http --port 5000
```

This command starts a FastMCP server with:

* `main.py:mcp` → entry point to your MCP instance
* `--transport http` → uses HTTP transport for communication
* `--port 5000` → serves the MCP server on port 5000

Once running, your MCP tools can be connected to clients such as the MCP Toolbox, ChatKit, or any agent framework supporting the MCP protocol.

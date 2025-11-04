import uuid
from fastmcp import FastMCP

# Create an MCP server instance
mcp = FastMCP("Task MCP Server")

tasks = [
    {"id": "1", "description": "task 1", "is_completed": False},
    {"id": "2", "description": "task 2", "is_completed": False},
]


@mcp.tool
async def list_tasks() -> list[dict]:
    """List all tasks

    Returns:
        list[dict]: All tasks
    """
    return tasks


@mcp.tool
async def update_task(id: str, complete: bool) -> dict:
    """Mark a task as completed by ID

    Args:
        id (str): Task ID

    Returns:
        dict: The updated task item
    """
    for task in tasks:
        if task["id"] == id:
            task["is_completed"] = complete
            return task

    # If not found
    return {"error": f"Task with id {id} not found"}


@mcp.tool
async def add_task(description: str) -> dict:
    """Add a new task

    Args:
        description (str): Task description

    Returns:
        dict: The newly created task
    """
    task = {
        "id": str(uuid.uuid4()),  # unique ID
        "description": description,
        "is_completed": False,
    }

    tasks.append(task)
    return task


if __name__ == "__main__":
    mcp.run()

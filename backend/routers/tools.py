from fastapi import APIRouter, HTTPException
from typing import List
from models import Tool, ToolExecutionRequest, ToolExecutionResponse

router = APIRouter(prefix="/api/tools", tags=["tools"])

# Mock tool database - in production, this would be a real database
TOOLS = [
    Tool(
        id="analytics_dashboard",
        name="Analytics Dashboard",
        description="Visualize and analyze your data with interactive charts and graphs",
        category="Analytics",
        icon="📊",
        parameters={"data_source": "string", "chart_type": "string"}
    ),
    Tool(
        id="team_chat",
        name="Team Chat",
        description="Real-time messaging and collaboration with your team",
        category="Communication",
        icon="💬",
        parameters={"channel": "string"}
    ),
    Tool(
        id="task_manager",
        name="Task Manager",
        description="Organize and track your tasks and projects",
        category="Productivity",
        icon="✅",
        parameters={"project_id": "string"}
    ),
    Tool(
        id="code_editor",
        name="Code Editor",
        description="Write and edit code with syntax highlighting and auto-completion",
        category="Development",
        icon="💻",
        parameters={"language": "string", "theme": "string"}
    ),
    Tool(
        id="image_processor",
        name="Image Processor",
        description="Edit, resize, and enhance images with powerful processing tools",
        category="Media",
        icon="🖼️",
        parameters={"operation": "string", "quality": "number"}
    ),
    Tool(
        id="video_converter",
        name="Video Converter",
        description="Convert videos between different formats and resolutions",
        category="Media",
        icon="🎬",
        parameters={"input_format": "string", "output_format": "string"}
    ),
    Tool(
        id="file_storage",
        name="File Storage",
        description="Store and share files securely in the cloud",
        category="Productivity",
        icon="📁",
        parameters={"folder": "string"}
    ),
    Tool(
        id="calendar",
        name="Calendar",
        description="Schedule events and manage your time effectively",
        category="Productivity",
        icon="📅",
        parameters={"view": "string"}
    ),
]


@router.get("/", response_model=List[Tool])
async def get_tools(category: str = None):
    """
    Get all available tools, optionally filtered by category.
    """
    if category:
        return [tool for tool in TOOLS if tool.category.lower() == category.lower()]
    return TOOLS


@router.get("/{tool_id}", response_model=Tool)
async def get_tool(tool_id: str):
    """
    Get details about a specific tool.
    """
    tool = next((t for t in TOOLS if t.id == tool_id), None)
    if not tool:
        raise HTTPException(status_code=404, detail="Tool not found")
    return tool


@router.post("/execute", response_model=ToolExecutionResponse)
async def execute_tool(request: ToolExecutionRequest):
    """
    Execute a tool with given parameters.
    In production, this would actually execute the tool logic.
    """
    tool = next((t for t in TOOLS if t.id == request.tool_id), None)
    if not tool:
        raise HTTPException(status_code=404, detail="Tool not found")

    # Mock execution - in production, this would call actual tool implementations
    return ToolExecutionResponse(
        success=True,
        result={
            "tool_id": request.tool_id,
            "tool_name": tool.name,
            "parameters": request.parameters,
            "message": f"Successfully executed {tool.name}"
        },
        message=f"{tool.name} executed successfully"
    )


@router.get("/categories/list")
async def get_categories():
    """
    Get all unique tool categories.
    """
    categories = list(set(tool.category for tool in TOOLS))
    return {"categories": sorted(categories)}

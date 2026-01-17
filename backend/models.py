from pydantic import BaseModel
from typing import List, Optional, Dict, Any


class ChatMessage(BaseModel):
    role: str
    content: str


class ChatRequest(BaseModel):
    message: str
    conversation_history: Optional[List[ChatMessage]] = []


class ChatResponse(BaseModel):
    response: str
    conversation_history: List[ChatMessage]


class Tool(BaseModel):
    id: str
    name: str
    description: str
    category: str
    parameters: Optional[Dict[str, Any]] = {}
    icon: Optional[str] = None


class ToolExecutionRequest(BaseModel):
    tool_id: str
    parameters: Dict[str, Any]


class ToolExecutionResponse(BaseModel):
    success: bool
    result: Any
    message: Optional[str] = None

from pydantic import BaseModel
from typing import List, Optional, Any, Dict

class Message(BaseModel):
    role: str  # user / assistant
    content: str
    tool_calls: Optional[List[Dict]] = None
    tool_results: Optional[List[Dict]] = None

class ChatRequest(BaseModel):
    messages: List[Message]

class ToolCall(BaseModel):
    name: str
    args: Optional[Dict] = None

class ToolResult(BaseModel):
    name: str
    result: Any

class ChatResponse(BaseModel):
    role: str = "assistant"
    content: str
    tool_calls: Optional[List[ToolCall]] = None
    tool_results: Optional[List[ToolResult]] = None
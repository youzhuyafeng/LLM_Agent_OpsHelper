from fastapi import APIRouter, HTTPException
from models import ChatRequest, ChatResponse
from services.llm import chat_with_llm
import logging

router = APIRouter(prefix="/chat", tags=["chat"])
logger = logging.getLogger(__name__)

@router.post("", response_model=ChatResponse)  # 注意这里改为 ""，无斜杠
async def chat(request: ChatRequest):
    try:
        messages = [msg.dict() for msg in request.messages]
        result = await chat_with_llm(messages)
        return ChatResponse(**result)
    except Exception as e:
        logger.error(f"对话处理失败: {e}")
        raise HTTPException(status_code=500, detail=str(e))
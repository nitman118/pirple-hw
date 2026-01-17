from fastapi import APIRouter, HTTPException
from models import ChatRequest, ChatResponse
from agent import get_agent

router = APIRouter(prefix="/api/chat", tags=["chat"])


@router.post("/message", response_model=ChatResponse)
async def send_message(request: ChatRequest):
    """
    Send a message to the CamAssist chatbot and receive a response.
    """
    try:
        agent = get_agent()

        # Convert Pydantic models to dicts
        history = [{"role": msg.role, "content": msg.content} for msg in request.conversation_history]

        # Get response from agent
        result = agent.chat(request.message, history)

        return ChatResponse(
            response=result["response"],
            conversation_history=[
                {"role": msg["role"], "content": msg["content"]}
                for msg in result["conversation_history"]
            ]
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Chat error: {str(e)}")


@router.post("/recommend-tools")
async def recommend_tools(query: str):
    """
    Get tool recommendations based on a natural language query.
    """
    try:
        agent = get_agent()
        tool_ids = agent.get_tool_recommendation(query)
        return {"recommended_tools": tool_ids}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Recommendation error: {str(e)}")

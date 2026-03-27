from fastapi import APIRouter
from services.chat import ChatService

router = APIRouter()
chat_service = ChatService()

@router.post("/chat")
async def chat(message: str):
    response = await chat_service.get_response(message)
    return {"response": response}

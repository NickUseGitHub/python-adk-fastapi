from fastapi import Depends, APIRouter
from app.deps.test_class import TestClass
from app.deps.ai_pool import AiPool, get_ai_pool

router = APIRouter()


@router.get("/")
async def greeting(q: str, ai_pool: AiPool = Depends(get_ai_pool)):
    text_response = await ai_pool.handle_message(
        session_id="what-ever-session-id", user_id="what-ever-user-id", q=q
    )

    return {"text_response": text_response}

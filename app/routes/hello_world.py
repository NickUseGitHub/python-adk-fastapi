from fastapi import Depends, APIRouter
from app.deps.test_class import TestClass
from app.deps.ai_runner import AiRunner

router = APIRouter()


@router.get("/")
async def greeting(q: str, aiRunner: AiRunner = Depends(AiRunner)):
    text_response = await aiRunner.talk_to_agent(
        session_id="what-ever-session-id", user_id="what-ever-user-id", q=q
    )

    return {"text_response": text_response}

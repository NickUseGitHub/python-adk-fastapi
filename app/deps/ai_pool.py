import asyncio
from app.deps.ai_runner import AiRunner


class AiPool:
    def __init__(self, size: int):
        self.pool = asyncio.Queue()
        self.size = size

    async def initialize(self):
        for _ in range(self.size):
            agent_runner = AiRunner()
            await self.pool.put(agent_runner)

    async def handle_message(self, session_id: str, user_id: str, q: str):
        agent_runner = await self.pool.get()
        try:
            response = await agent_runner.talk_to_agent(
                session_id=session_id, user_id=user_id, q=q
            )
            return response
        finally:
            await self.pool.put(agent_runner)


# Singleton instance
_ai_pool: AiPool | None = None


# 🔐 Function to initialize it
async def initialize_agent_pool(size: int = 5):
    global _ai_pool
    _ai_pool = AiPool(size=size)
    await _ai_pool.initialize()


async def get_ai_pool() -> AiPool:
    return _ai_pool

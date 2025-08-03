from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.routes import hello_world
from app.deps.ai_pool import initialize_agent_pool


# Startup event to initialize the agent pool
@asynccontextmanager
async def lifespan(app: FastAPI):
    await initialize_agent_pool()
    yield


app = FastAPI(lifespan=lifespan)
app.include_router(hello_world.router, prefix="/api/hello-world")

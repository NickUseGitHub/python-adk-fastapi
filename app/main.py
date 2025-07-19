from fastapi import FastAPI
from app.routes import hello_world

app = FastAPI()

app.include_router(hello_world.router, prefix="/api/hello-world")

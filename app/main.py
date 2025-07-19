from fastapi import FastAPI
from app.routes import helloWorld

app = FastAPI()

app.include_router(helloWorld.router, prefix="/api/hello-world")

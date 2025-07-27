import asyncio
import uvicorn
from dotenv import load_dotenv
from app.main import app

load_dotenv()

async def main():
    config = uvicorn.Config("app.main:app", port=5000, log_level="info", reload=True)
    server = uvicorn.Server(config)
    await server.serve()

if __name__ == "__main__":
    asyncio.run(main())
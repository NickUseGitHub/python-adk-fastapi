import asyncio
import uvicorn
from app.main import app

async def main():
    config = uvicorn.Config("app.main:app", port=5000, log_level="info", reload=True, reload_dirs=["/app"])
    server = uvicorn.Server(config)
    await server.serve()

if __name__ == "__main__":
    asyncio.run(main())
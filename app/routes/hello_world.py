from fastapi import Depends, APIRouter
from app.deps.test_class import TestClass

router = APIRouter()

@router.get("/")
async def greeting(
    q: str,
    testObj: TestClass = Depends(TestClass)
):
    return {"Hello": f"q: {q} {testObj.get_number()}"}
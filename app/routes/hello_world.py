from fastapi import Depends, APIRouter
from app.deps.test_class import TestClass

router = APIRouter()

@router.get("/")
async def greeting(
    testObj: TestClass = Depends(TestClass)
):
    return {"Hello": testObj.get_number()}
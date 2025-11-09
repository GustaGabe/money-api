from fastapi import APIRouter

router = APIRouter(prefix="/users", tags=["users"])

@router.get("/", status_code=200)
def read_users():
    return {"message": "List of users"}
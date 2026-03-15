from fastapi import APIRouter
from app.data.repositories.user_repository import UserRepository
from app.models.user import User

router = APIRouter(prefix="/discover", tags=["discover"])
repo = UserRepository()


@router.get("/{university}", response_model=list[User])
def discover(university: str):
    users = repo.get_users_by_university(university)
    return users
from fastapi import APIRouter, HTTPException
from app.data.repositories.user_repository import UserRepository
from app.models.user import User

router = APIRouter(prefix="/profiles", tags=["profiles"])
repo = UserRepository()


@router.post("", response_model=User)
def create_profile(profile: User):
    result = repo.create_profile(profile.dict())
    # Supabase returns a list of inserted rows
    created = (result or [None])[0]
    if not created:
        raise HTTPException(status_code=500, detail="Failed to create profile")
    return created


@router.get("/{user_id}", response_model=User)
def get_profile(user_id: str):
    user = repo.get_user_by_id(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user
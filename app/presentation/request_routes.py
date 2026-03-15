from fastapi import APIRouter
from app.data.repositories.request_repository import RequestRepository
from app.models.meetup_request import MeetupRequest

router = APIRouter(prefix="/requests", tags=["requests"])
repo = RequestRepository()


@router.post("/linkup", response_model=MeetupRequest)
def linkup(request: MeetupRequest):
    result = repo.send_request(request.dict())
    # Supabase returns a list of inserted rows
    return (result or [None])[0]


@router.get("/user/{user_id}")
def get_requests_for_user(user_id: str):
    return repo.get_requests_for_user(user_id)
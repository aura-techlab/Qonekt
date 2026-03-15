from pydantic import BaseModel


class MeetupRequest(BaseModel):
    sender_id: str
    receiver_id: str
    suggested_location: str
    suggested_time: str
    status: str = "pending"
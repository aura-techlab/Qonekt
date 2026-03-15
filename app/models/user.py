from pydantic import BaseModel


class User(BaseModel):
    id: str
    name: str
    university: str
    bio: str
    interests: list[str]
    vibe_tag: str
    profile_photo_url: str
from app.data.repositories.user_repository import UserRepository


def create_profile(profile: dict):
    return UserRepository().create_profile(profile)
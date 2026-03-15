from app.data.repositories.user_repository import UserRepository


def discover_users(university: str):
    return UserRepository().get_users_by_university(university)
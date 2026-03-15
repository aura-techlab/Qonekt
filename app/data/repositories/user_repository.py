from app.data.supabase_client import insert, select


class UserRepository:
    def get_users_by_university(self, university: str):
        # PostgREST requires filter syntax like university=eq.<value>
        params = {"university": f"eq.{university}"}
        return select("profiles", params=params) or []

    def get_user_by_id(self, user_id: str):
        params = {"id": f"eq.{user_id}"}
        results = select("profiles", params=params)
        return (results or [None])[0]

    def create_profile(self, profile: dict):
        return insert("profiles", [profile])

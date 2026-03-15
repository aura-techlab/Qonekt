from app.data.supabase_client import insert, select


class RequestRepository:
    def send_request(self, request: dict):
        return insert("meet_requests", [request])

    def get_requests_for_user(self, user_id: str):
        # Return requests where user is sender or receiver
        params = {"or": f"sender_id.eq.{user_id},receiver_id.eq.{user_id}"}
        return select("meet_requests", params=params) or []

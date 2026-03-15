from app.data.supabase_client import supabase

class UserRepository:

    def get_users_by_university(self, university):
        response = supabase.table("profiles") \
            .select("*") \
            .eq("university", university) \
            .execute()

        return response.data

    def create_profile(self, profile):
        response = supabase.table("profiles") \
            .insert(profile) \
            .execute()

        return response.data
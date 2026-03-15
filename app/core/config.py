from pydantic import BaseSettings


class Settings(BaseSettings):
    supabase_url: str
    supabase_key: str
    app_name: str = "IRL Link App API"

    class Config:
        env_file = ".env"


settings = Settings()
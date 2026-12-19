from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_version: str = "0.1.0"
    database_url: str = "postgresql://guestbook:supersecretpassword@db:5432/guestbook_db"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    app_name: str = "Appointments API"
    api_prefix: str = "/api/v1"
    database_url: str = "postgresql://appointments:appointments@localhost:5433/appointments"
    secret_key: str = "change-me-in-production"
    access_token_expire_minutes: int = 60
    cors_origins: list[str] = ["http://localhost:5173", "http://localhost:3000", "http://localhost:5280"]


settings = Settings()

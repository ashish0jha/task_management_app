from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    DB_CONNECTION_LINK: str
    SECRET_KEY: str
    ALGORITHM: str
    EXPIRY_TIME: int
    GMAIL: str
    MAIL_APP_PASSWORD: str

settings = Settings()
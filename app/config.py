from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    DB_URL: str

    SECRET_KEY: str
    ALGORITHM: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int
    QDRANT_URL: str
    QDRANT_API_KEY: str
    GOOGLE_API_KEY: str

    class Config:
        env_file = ".env"


settings = Settings()
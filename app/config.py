from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    database_url: str = "sqlite:///./incidents.db"
    secret_key: str = "<KEY>"

    class Config:
        env_file = ".env"
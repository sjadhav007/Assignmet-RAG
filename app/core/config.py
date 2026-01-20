from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "Legal RAG"
    log_level: str = "INFO"

    qdrant_host: str = "localhost"
    qdrant_port: int = 6333

    class Config:
        env_file = ".env"
        case_sensitive = False

       



settings = Settings()

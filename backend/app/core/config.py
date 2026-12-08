from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables / .env file."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # Application
    app_name: str = "ResearchMate"
    environment: str = "development"
    log_level: str = "INFO"

    # Database
    database_url: str = (
        "postgresql+psycopg://researchmate:researchmate@localhost:5432/researchmate"
    )

    # Redis
    redis_url: str = "redis://localhost:6379/0"

    # Milvus (wired in Task 2)
    milvus_uri: str = "http://localhost:19530"
    milvus_collection: str = "researchmate_chunks"

    # Embedding (self-hosted bge-m3 via vLLM /pooling; wired in Task 2)
    embedding_base_url: str = "http://localhost:8000"
    embedding_path: str = "/pooling"
    embedding_model: str = "bge-m3"
    embedding_dim: int = 1024
    embedding_batch_size: int = 32
    embedding_timeout_seconds: float = 60.0

    # Uploads
    max_upload_size_mb: int = 50
    storage_dir: str = "data/uploads"


@lru_cache
def get_settings() -> Settings:
    return Settings()

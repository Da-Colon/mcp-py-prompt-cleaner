from typing import Optional
from pydantic_settings import BaseSettings
from pydantic import ConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables"""

    llm_api_endpoint: str = "https://api.openai.com/v1/chat/completions"
    llm_api_key: Optional[str] = None
    llm_model: str = "gpt-4"
    llm_timeout: float = 60.0
    llm_max_tokens: int = 600
    content_max_retries: int = 2

    model_config = ConfigDict(env_file=".env", case_sensitive=False)


# Global settings instance
settings = Settings()

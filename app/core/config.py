from functools import lru_cache

from pydantic_settings import (
    BaseSettings,
    SettingsConfigDict,
)


class Settings(BaseSettings):

    APP_NAME: str = "PROLIBER News API"

    APP_VERSION: str = "1.0.0"

    APP_DESCRIPTION: str = (
        "API para coleta de notícias, "
        "resolução de URLs reais e "
        "extração de artigos."
    )

    ENV: str = "development"

    DEBUG: bool = False

    LOG_LEVEL: str = "INFO"

    API_KEY: str = ""

    USER_AGENT: str = (
        "Mozilla/5.0 "
        "(Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 "
        "(KHTML, like Gecko) "
        "Chrome/137.0 Safari/537.36"
    )

    REQUEST_TIMEOUT: int = 30

    model_config = SettingsConfigDict(
        env_file=".env",
        case_sensitive=True,
        extra="ignore",
    )


@lru_cache
def get_settings() -> Settings:

    return Settings()


settings = get_settings()
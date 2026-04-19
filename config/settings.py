from pydantic_settings import BaseSettings, SettingsConfigDict
from pathlib import Path
from typing import Optional


class Settings(BaseSettings):
    """Configuración central del proyecto Dashboard de Inteligencia Empática Pre-Reunión"""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

    # Google Calendar
    google_credentials_path: str = "credentials.json"
    google_token_path: str = "token.json"

    # LLM
    openai_api_key: str

    # Notificaciones
    slack_webhook_url: Optional[str] = None

    @property
    def google_credentials_full_path(self) -> Path:
        return Path(self.google_credentials_path).resolve()

    @property
    def google_token_full_path(self) -> Path:
        return Path(self.google_token_path).resolve()


def get_settings() -> Settings:
    return Settings()
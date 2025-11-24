"""Configurações do aplicativo."""

import os
from dataclasses import dataclass
from typing import Optional


@dataclass
class Config:
    """Configurações da aplicação."""

    # Caminhos
    base_path: str = os.getenv("MUSIC_BASE_PATH", "")

    # API
    musicbrainz_user_agent: str = os.getenv(
        "MUSICBRAINZ_USER_AGENT",
        "MusicFolderOrganizer/1.0 (https://github.com/yourusername/music-folder-organizer)",
    )

    # Comportamento
    search_online: bool = os.getenv("SEARCH_ONLINE", "true").lower() == "true"
    use_colors: bool = os.getenv("USE_COLORS", "true").lower() == "true"
    log_level: str = os.getenv("LOG_LEVEL", "INFO")

    # Validação de anos
    min_valid_year: int = int(os.getenv("MIN_VALID_YEAR", "1950"))
    max_valid_year: int = int(os.getenv("MAX_VALID_YEAR", "2026"))

    @classmethod
    def from_env(cls) -> "Config":
        """Cria configuração a partir de variáveis de ambiente."""
        return cls()

    def validate(self) -> bool:
        """
        Valida as configurações.

        Returns:
            True se configurações são válidas

        Raises:
            ValueError: Se configurações são inválidas
        """
        if self.min_valid_year > self.max_valid_year:
            raise ValueError("MIN_VALID_YEAR must be less than MAX_VALID_YEAR")

        if self.log_level not in ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]:
            raise ValueError(f"Invalid log level: {self.log_level}")

        return True
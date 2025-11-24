"""Serviço para buscar informações de álbuns na API do MusicBrainz."""

import requests
import time
from typing import Optional
import logging

logger = logging.getLogger(__name__)


class MusicBrainzService:
    """Cliente para interagir com a API do MusicBrainz."""

    BASE_URL = "https://musicbrainz.org/ws/2/release-group/"
    USER_AGENT = "MusicFolderOrganizer/1.0 (https://github.com/yourusername/music-folder-organizer)"
    RATE_LIMIT_DELAY = 1.0  # Segundos entre requisições

    def __init__(self, user_agent: Optional[str] = None):
        self.user_agent = user_agent or self.USER_AGENT
        self.last_request_time = 0

    def _respect_rate_limit(self):
        """Respeita o rate limit da API."""
        elapsed = time.time() - self.last_request_time
        if elapsed < self.RATE_LIMIT_DELAY:
            time.sleep(self.RATE_LIMIT_DELAY - elapsed)
        self.last_request_time = time.time()

    def search_album_year(self, artist: str, album: str) -> Optional[str]:
        """
        Busca o ano de lançamento de um álbum.

        Args:
            artist: Nome do artista
            album: Nome do álbum

        Returns:
            Ano de lançamento ou None se não encontrado
        """
        try:
            self._respect_rate_limit()

            params = {
                "query": f'artist:"{artist}" AND releasegroup:"{album}"',
                "fmt": "json",
                "limit": 1,
            }

            headers = {"User-Agent": self.user_agent}

            response = requests.get(
                self.BASE_URL, params=params, headers=headers, timeout=10
            )

            if response.status_code == 200:
                data = response.json()
                release_groups = data.get("release-groups", [])

                if release_groups:
                    first_release_date = release_groups[0].get("first-release-date", "")
                    if first_release_date:
                        year = first_release_date.split("-")[0]
                        logger.info(f"Found year {year} for {artist} - {album}")
                        return year

            logger.warning(f"No year found for {artist} - {album}")
            return None

        except requests.RequestException as e:
            logger.error(f"API request failed: {e}")
            return None
        except Exception as e:
            logger.error(f"Unexpected error searching album year: {e}")
            return None
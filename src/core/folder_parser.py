"""Módulo responsável por analisar e extrair informações de nomes de pastas."""

import re
from typing import Tuple, Optional


class FolderParser:
    """Parser para extrair informações de artista, álbum e ano de nomes de pastas."""

    def __init__(self):
        self.year_pattern = re.compile(r"(\d{4})")
        self.min_valid_year = 1950
        self.max_valid_year = 2026

    def extract_year(self, text: str) -> Optional[str]:
        """
        Extrai o ano de uma string se existir.

        Args:
            text: String para buscar o ano

        Returns:
            Ano encontrado como string ou None
        """
        matches = self.year_pattern.findall(text)

        for match in matches:
            year = int(match)
            if self.min_valid_year <= year <= self.max_valid_year:
                return str(year)

        return None

    def _remove_year_from_text(self, text: str, year: str) -> str:
        """
        Remove o ano de uma string, incluindo parênteses ou colchetes ao redor.

        Args:
            text: Texto do qual remover o ano
            year: Ano a ser removido

        Returns:
            Texto sem o ano
        """
        # Padrões para remover ano com parênteses, colchetes ou sozinho
        patterns = [
            rf'\s*\({year}\)',  # Remove (ano)
            rf'\s*\[{year}\]',  # Remove [ano]
            rf'\s*{year}',      # Remove ano sozinho
        ]

        result = text
        for pattern in patterns:
            result = re.sub(pattern, '', result)

        return result.strip()

    def parse(self, folder_name: str) -> Tuple[str, Optional[str], str]:
        """
        Analisa o nome da pasta e extrai artista, ano e álbum.

        Args:
            folder_name: Nome da pasta para analisar

        Returns:
            Tupla contendo (artista, ano, álbum)
        """
        clean_name = folder_name.strip()

        # Tenta extrair o ano primeiro
        year = self.extract_year(clean_name)

        # Define separadores comuns
        separators = [" - ", " – ", " — ", "-", "_"]

        parts = None
        for sep in separators:
            if sep in clean_name:
                parts = [p.strip() for p in clean_name.split(sep) if p.strip()]
                break

        if not parts:
            parts = [clean_name]

        # Remove partes que contém apenas o ano
        if year:
            parts = [p for p in parts if p != year and not (p.isdigit() and p == year)]

            # Remove o ano de cada parte (para casos como "álbum (ano)")
            parts = [self._remove_year_from_text(p, year) for p in parts]

            # Remove partes vazias após a remoção do ano
            parts = [p for p in parts if p.strip()]

        # Identifica artista e álbum baseado na quantidade de partes
        if len(parts) >= 2:
            artist = parts[0]
            album = parts[-1]
        elif len(parts) == 1:
            # Se só tem uma parte, considera como álbum
            artist = "Unknown Artist"
            album = parts[0]
        else:
            artist = "Unknown Artist"
            album = clean_name

        return artist, year, album
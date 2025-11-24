"""Validadores e utilitários de validação."""

from pathlib import Path
from typing import List, Optional


class PathValidator:
    """Validador para caminhos e arquivos."""

    @staticmethod
    def validate_directory(path: str) -> Path:
        """
        Valida se o caminho é um diretório válido.

        Args:
            path: Caminho para validar

        Returns:
            Path object se válido

        Raises:
            ValueError: Se o caminho não é válido
        """
        directory = Path(path)

        if not directory.exists():
            raise ValueError(f"Directory does not exist: {path}")

        if not directory.is_dir():
            raise ValueError(f"Path is not a directory: {path}")

        return directory

    @staticmethod
    def get_subdirectories(path: Path) -> List[Path]:
        """
        Obtém lista de subdiretórios em um caminho.

        Args:
            path: Caminho para buscar subdiretórios

        Returns:
            Lista de subdiretórios
        """
        return [f for f in path.iterdir() if f.is_dir()]

    @staticmethod
    def is_music_folder(path: Path) -> bool:
        """
        Verifica se uma pasta provavelmente contém música.

        Args:
            path: Caminho da pasta

        Returns:
            True se provavelmente é uma pasta de música
        """
        music_extensions = {".mp3", ".flac", ".wav", ".m4a", ".ogg", ".wma", ".aac"}

        for file in path.iterdir():
            if file.is_file() and file.suffix.lower() in music_extensions:
                return True

        return False
"""Módulo responsável pela lógica de renomeação de pastas."""

from pathlib import Path
from typing import Optional, List, Dict, Any
from dataclasses import dataclass


@dataclass
class RenameOperation:
    """Representa uma operação de renomeação."""

    original_path: Path
    new_path: Path
    artist: str
    album: str
    year: Optional[str]
    status: str = "pending"
    error_message: Optional[str] = None


class FolderRenamer:
    """Gerencia operações de renomeação de pastas."""

    @staticmethod
    def create_folder_name(artist: str, year: Optional[str], album: str) -> str:
        """
        Cria o nome da pasta no padrão desejado.

        Args:
            artist: Nome do artista
            year: Ano do álbum
            album: Nome do álbum

        Returns:
            Nome formatado da pasta
        """
        if year:
            return f"{artist} - {year} - {album}"
        return f"{artist} - Unknown Year - {album}"

    def prepare_rename_operations(
        self, base_path: Path, parsed_folders: List[Dict[str, Any]]
    ) -> List[RenameOperation]:
        """
        Prepara lista de operações de renomeação.

        Args:
            base_path: Caminho base das pastas
            parsed_folders: Lista de pastas analisadas

        Returns:
            Lista de operações de renomeação
        """
        operations = []

        for folder_info in parsed_folders:
            folder_path = folder_info["path"]
            artist = folder_info["artist"]
            year = folder_info["year"]
            album = folder_info["album"]

            new_name = self.create_folder_name(artist, year, album)
            new_path = folder_path.parent / new_name

            operation = RenameOperation(
                original_path=folder_path,
                new_path=new_path,
                artist=artist,
                album=album,
                year=year,
            )

            # Valida se precisa renomear
            if new_name == folder_path.name:
                operation.status = "skipped"
                operation.error_message = "Already in correct format"
            elif new_path.exists():
                operation.status = "error"
                operation.error_message = "Destination already exists"
            else:
                operation.status = "ready"

            operations.append(operation)

        return operations

    def execute_rename(self, operation: RenameOperation, dry_run: bool = True) -> bool:
        """
        Executa uma operação de renomeação.

        Args:
            operation: Operação para executar
            dry_run: Se True, apenas simula a operação

        Returns:
            True se sucesso, False caso contrário
        """
        if operation.status != "ready":
            return False

        if not dry_run:
            try:
                operation.original_path.rename(operation.new_path)
                operation.status = "completed"
                return True
            except Exception as e:
                operation.status = "error"
                operation.error_message = str(e)
                return False
        else:
            operation.status = "simulated"
            return True
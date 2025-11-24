"""Orquestrador principal da aplicação."""

import logging
from pathlib import Path
from typing import List, Dict, Any

from src.core.folder_parser import FolderParser
from src.core.folder_renamer import FolderRenamer, RenameOperation
from src.services.musicbrainz_service import MusicBrainzService
from src.utils.validators import PathValidator
from src.utils.display import ConsoleDisplay
from src.exceptions import InvalidPathError

logger = logging.getLogger(__name__)


class MusicOrganizerOrchestrator:
    """Orquestra o processo de organização de pastas de música."""

    def __init__(
        self,
        search_online: bool = True,
        use_colors: bool = True,
        user_agent: str = None,
    ):
        self.parser = FolderParser()
        self.renamer = FolderRenamer()
        self.validator = PathValidator()
        self.display = ConsoleDisplay(use_colors=use_colors)
        self.search_online = search_online

        if search_online:
            self.musicbrainz = MusicBrainzService(user_agent=user_agent)
        else:
            self.musicbrainz = None

    def process_directory(self, base_path: str, dry_run: bool = True) -> bool:
        """
        Processa um diretório e organiza suas pastas.

        Args:
            base_path: Caminho do diretório para processar
            dry_run: Se True, apenas simula as operações

        Returns:
            True se processamento foi bem-sucedido
        """
        try:
            # Valida e obtém o caminho
            directory = self.validator.validate_directory(base_path)
            folders = self.validator.get_subdirectories(directory)

            if not folders:
                self.display.print_header("Nenhuma pasta encontrada!")
                return False

            self.display.print_header(
                f"Processando {len(folders)} pastas {'(SIMULAÇÃO)' if dry_run else ''}"
            )

            # Analisa todas as pastas
            parsed_folders = self._parse_folders(folders)

            # Busca anos faltantes online se configurado
            if self.search_online:
                self._fetch_missing_years(parsed_folders)

            # Prepara operações de renomeação
            operations = self.renamer.prepare_rename_operations(directory, parsed_folders)

            # Executa operações
            self._execute_operations(operations, dry_run)

            # Exibe resumo
            self.display.print_summary(operations, dry_run)

            return True

        except InvalidPathError as e:
            logger.error(f"Invalid path: {e}")
            print(f"❌ Erro: {e}")
            return False
        except Exception as e:
            logger.exception(f"Unexpected error: {e}")
            print(f"❌ Erro inesperado: {e}")
            return False

    def _parse_folders(self, folders: List[Path]) -> List[Dict[str, Any]]:
        """Analisa lista de pastas e extrai informações."""
        parsed = []

        for folder in folders:
            # Pula pastas que não parecem conter música
            if not self.validator.is_music_folder(folder):
                logger.debug(f"Skipping non-music folder: {folder.name}")
                continue

            artist, year, album = self.parser.parse(folder.name)

            parsed.append(
                {
                    "path": folder,
                    "original_name": folder.name,
                    "artist": artist,
                    "year": year,
                    "album": album,
                }
            )

            self.display.print_folder_info(folder.name, artist, album, year)

        return parsed

    def _fetch_missing_years(self, parsed_folders: List[Dict[str, Any]]):
        """Busca anos faltantes usando a API do MusicBrainz."""
        if not self.musicbrainz:
            return

        for folder_info in parsed_folders:
            if not folder_info["year"] and folder_info["artist"] != "Unknown Artist":
                print(f"   🔍 Buscando ano online para {folder_info['album']}...")

                year = self.musicbrainz.search_album_year(
                    folder_info["artist"], folder_info["album"]
                )

                if year:
                    folder_info["year"] = year
                    print(f"   ✓ Ano encontrado: {year}")
                else:
                    print(f"   ℹ Ano não encontrado online")

    def _execute_operations(self, operations: List[RenameOperation], dry_run: bool):
        """Executa as operações de renomeação."""
        for operation in operations:
            if operation.status == "ready":
                success = self.renamer.execute_rename(operation, dry_run)
                if success:
                    logger.info(
                        f"{'Simulated' if dry_run else 'Renamed'}: "
                        f"{operation.original_path.name} → {operation.new_path.name}"
                    )

            self.display.print_operation_result(operation)
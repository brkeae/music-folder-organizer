#!/usr/bin/env python3
"""
Music Folder Organizer - Organizador de pastas de música MP3.

Renomeia pastas de álbuns para o formato padrão: Artista - Ano - Álbum
"""

import argparse
import sys
from pathlib import Path

from src.config import Config
from src.orchestrator import MusicOrganizerOrchestrator
from src.utils.logger import setup_logger
from src.exceptions import ConfigurationError


def parse_arguments():
    """Parse argumentos da linha de comando."""
    parser = argparse.ArgumentParser(
        description="Organiza pastas de música no formato: Artista - Ano - Álbum",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Exemplos:
  %(prog)s /caminho/para/musicas           # Simula organização
  %(prog)s /caminho/para/musicas --execute # Executa organização
  %(prog)s /caminho/para/musicas --no-online # Sem busca online
        """,
    )

    parser.add_argument(
        "path",
        nargs="?",
        help="Caminho da pasta com os álbuns para organizar",
    )

    parser.add_argument(
        "--execute",
        action="store_true",
        help="Executa renomeação (padrão é apenas simular)",
    )

    parser.add_argument(
        "--no-online",
        action="store_true",
        help="Desativa busca online de anos faltantes",
    )

    parser.add_argument(
        "--no-colors",
        action="store_true",
        help="Desativa cores no output",
    )

    parser.add_argument(
        "--log-level",
        choices=["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"],
        default="INFO",
        help="Nível de logging (padrão: INFO)",
    )

    parser.add_argument(
        "--version",
        action="version",
        version="%(prog)s 1.0.0",
    )

    return parser.parse_args()


def main():
    """Função principal."""
    args = parse_arguments()

    # Carrega configuração
    config = Config.from_env()

    # Sobrescreve com argumentos da linha de comando
    if args.path:
        config.base_path = args.path
    if args.no_online:
        config.search_online = False
    if args.no_colors:
        config.use_colors = False
    if args.log_level:
        config.log_level = args.log_level

    # Configura logging
    setup_logger(level=config.log_level)

    # Valida configuração
    try:
        config.validate()
    except ValueError as e:
        print(f"❌ Erro de configuração: {e}")
        sys.exit(1)

    # Verifica se foi fornecido um caminho
    if not config.base_path:
        print("❌ Erro: Você precisa fornecer o caminho da pasta de músicas!")
        print("   Use: python main.py /caminho/para/suas/musicas")
        print("   Ou defina a variável de ambiente MUSIC_BASE_PATH")
        sys.exit(1)

    # Cria o orquestrador
    orchestrator = MusicOrganizerOrchestrator(
        search_online=config.search_online,
        use_colors=config.use_colors,
        user_agent=config.musicbrainz_user_agent,
    )

    # Processa o diretório
    dry_run = not args.execute
    success = orchestrator.process_directory(config.base_path, dry_run=dry_run)

    if success:
        sys.exit(0)
    else:
        sys.exit(1)


if __name__ == "__main__":
    main()
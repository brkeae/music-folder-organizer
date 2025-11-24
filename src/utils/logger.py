"""Configuração de logging para o projeto."""

import logging
import sys
from pathlib import Path


def setup_logger(name: str = "music_folder_organizer", level: str = "INFO") -> logging.Logger:
    """
    Configura e retorna um logger.

    Args:
        name: Nome do logger
        level: Nível de logging (DEBUG, INFO, WARNING, ERROR, CRITICAL)

    Returns:
        Logger configurado
    """
    logger = logging.getLogger(name)
    logger.setLevel(getattr(logging, level.upper()))

    # Remove handlers existentes para evitar duplicação
    logger.handlers.clear()

    # Console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(logging.DEBUG)

    # Formato
    formatter = logging.Formatter(
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )
    console_handler.setFormatter(formatter)

    logger.addHandler(console_handler)

    return logger


def get_logger(name: str) -> logging.Logger:
    """
    Obtém um logger com o nome especificado.

    Args:
        name: Nome do logger

    Returns:
        Logger
    """
    return logging.getLogger(name)
"""Exceções customizadas do aplicativo."""


class MusicOrganizerError(Exception):
    """Exceção base para o Music Folder Organizer."""

    pass


class InvalidPathError(MusicOrganizerError):
    """Erro quando um caminho é inválido."""

    pass


class RenameError(MusicOrganizerError):
    """Erro durante operação de renomeação."""

    pass


class APIError(MusicOrganizerError):
    """Erro ao comunicar com API externa."""

    pass


class ConfigurationError(MusicOrganizerError):
    """Erro de configuração."""

    pass
"""Utilitários para exibição de informações no terminal."""

from typing import List, Optional
from src.core.folder_renamer import RenameOperation


class ConsoleDisplay:
    """Gerencia exibição de informações no console."""

    COLORS = {
        "GREEN": "\033[92m",
        "YELLOW": "\033[93m",
        "RED": "\033[91m",
        "BLUE": "\033[94m",
        "BOLD": "\033[1m",
        "END": "\033[0m",
    }

    def __init__(self, use_colors: bool = True):
        self.use_colors = use_colors

    def _color(self, text: str, color: str) -> str:
        """Adiciona cor ao texto se habilitado."""
        if self.use_colors and color in self.COLORS:
            return f"{self.COLORS[color]}{text}{self.COLORS['END']}"
        return text

    def print_header(self, text: str):
        """Exibe cabeçalho formatado."""
        separator = "=" * 80
        print(f"\n{separator}")
        print(self._color(text, "BOLD"))
        print(separator)

    def print_folder_info(
        self, folder_name: str, artist: str, album: str, year: Optional[str]
    ):
        """Exibe informações de uma pasta."""
        print(f"\n📁 {self._color(folder_name, 'BLUE')}")
        print(f"   Artista: {artist}")
        print(f"   Álbum: {album}")
        print(f"   Ano: {year if year else self._color('Não encontrado', 'YELLOW')}")

    def print_operation_result(self, operation: RenameOperation):
        """Exibe resultado de uma operação."""
        if operation.status == "completed":
            icon = "✓"
            color = "GREEN"
            msg = f"Renomeado: {operation.original_path.name} → {operation.new_path.name}"
        elif operation.status == "simulated":
            icon = "→"
            color = "BLUE"
            msg = f"Simulado: {operation.original_path.name} → {operation.new_path.name}"
        elif operation.status == "skipped":
            icon = "○"
            color = "YELLOW"
            msg = f"Pulado: {operation.original_path.name} ({operation.error_message})"
        else:
            icon = "✗"
            color = "RED"
            msg = f"Erro: {operation.original_path.name} ({operation.error_message})"

        print(f"   {self._color(icon, color)} {msg}")

    def print_summary(self, operations: List[RenameOperation], dry_run: bool):
        """Exibe resumo das operações."""
        completed = sum(1 for op in operations if op.status == "completed")
        simulated = sum(1 for op in operations if op.status == "simulated")
        skipped = sum(1 for op in operations if op.status == "skipped")
        errors = sum(1 for op in operations if op.status == "error")

        self.print_header("RESUMO")

        if dry_run:
            print(f"Modo: {self._color('SIMULAÇÃO', 'YELLOW')}")
            print(f"Operações simuladas: {simulated}")
        else:
            print(f"Modo: {self._color('EXECUÇÃO', 'GREEN')}")
            print(f"Operações completadas: {completed}")

        print(f"Puladas: {skipped}")
        print(f"Erros: {errors}")
        print(f"Total processado: {len(operations)}")

        if dry_run and simulated > 0:
            print(
                f"\n{self._color('ℹ', 'BLUE')} Para executar de verdade, use o parâmetro --execute"
            )
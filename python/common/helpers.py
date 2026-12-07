from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
INPUTS_DIR = REPO_ROOT / "inputs"


def _resolve_input_path(filepath: str | Path) -> Path:
    path = Path(filepath)
    if path.is_absolute():
        return path
    return INPUTS_DIR / path


def read_numbers(filepath: str | Path) -> list[int]:
    with open(_resolve_input_path(filepath), "r", encoding="utf-8") as f:
        return [int(line) for line in f if line.strip()]


def read_grid(filepath: str | Path = "input.txt") -> list[list[str]]:
    with open(_resolve_input_path(filepath), "r", encoding="utf-8") as f:
        return [list(line.strip()) for line in f if line.strip()]


def read_rows(filepath: str | Path) -> list[str]:
    with open(_resolve_input_path(filepath), "r", encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]

"""Input/output helper utilities."""

from pathlib import Path


def read_code_from_file(file_path: str) -> str:
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")
    return path.read_text(encoding="utf-8")


def infer_language(file_path: str | None = None) -> str | None:
    if not file_path:
        return None
    suffix = Path(file_path).suffix.lower()
    mapping = {
        ".py": "python",
        ".js": "javascript",
        ".ts": "typescript",
        ".java": "java",
        ".cpp": "cpp",
        ".c": "c",
        ".go": "go",
        ".rs": "rust",
        ".rb": "ruby",
        ".php": "php",
    }
    return mapping.get(suffix)


def write_output(file_path: str, content: str) -> None:
    Path(file_path).write_text(content, encoding="utf-8")

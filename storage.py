"""Load and save the books in books.json."""

import json
from pathlib import Path

DATA_FILE = Path(__file__).parent / "books.json"


def load_books() -> list[dict]:
    """Return the saved books, or an empty list before the first save."""
    if not DATA_FILE.exists():
        return []
    return json.loads(DATA_FILE.read_text(encoding="utf-8"))


def save_books(books: list[dict]) -> None:
    """Save all the books to books.json."""
    text = json.dumps(books, indent=2, ensure_ascii=False)
    DATA_FILE.write_text(text, encoding="utf-8")

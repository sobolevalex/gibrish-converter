"""Application controller: holds conversion direction and wires convert + clipboard."""

from src.converter import convert

# Supported directions (from_layout -> to_layout) for the six top buttons.
DIRECTIONS = [
    ("he", "ru"),   # he->ru
    ("he", "en"),   # he->en
    ("en", "ru"),   # en->ru
    ("en", "he"),   # en->he
    ("ru", "he"),   # ru->he
    ("ru", "en"),   # ru->en
]


class App:
    """Holds current conversion direction and performs convert/copy actions."""

    def __init__(self) -> None:
        self._from_layout, self._to_layout = DIRECTIONS[0]

    def set_direction(self, from_layout: str, to_layout: str) -> None:
        if (from_layout, to_layout) in DIRECTIONS:
            self._from_layout = from_layout
            self._to_layout = to_layout

    def get_direction(self) -> tuple[str, str]:
        return (self._from_layout, self._to_layout)

    def convert_input(self, text: str) -> str:
        """Return input text converted from current source layout to target layout."""
        return convert(text, self._from_layout, self._to_layout)

    @staticmethod
    def copy_to_clipboard(text: str, clipboard) -> None:
        """Copy text to system clipboard (clipboard is Qt QClipboard from app.clipboard())."""
        clipboard.setText(text)

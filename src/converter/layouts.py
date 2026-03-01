# Key-position layout tables for EN (US QWERTY), RU (Russian JCUKEN), HE (Hebrew).
# Same index = same physical key. Used to convert "gibrish" typed in wrong layout.
# Sources: Russian = Windows JCUKEN (same key positions as QWERTY);
#          Hebrew = Israeli standard (SI 1452) / Windows Hebrew layout.

from typing import Optional

# Each tuple: (en_lower, en_upper, ru_lower, ru_upper, he)
# Hebrew has no case; we use the same char for both.
_KEYS = [
    ("q", "Q", "й", "Й", "/"),
    ("w", "W", "ц", "Ц", "'"),
    ("e", "E", "у", "У", "ק"),
    ("r", "R", "к", "К", "ר"),
    ("t", "T", "е", "Е", "א"),
    ("y", "Y", "н", "Н", "ט"),
    ("u", "U", "г", "Г", "ו"),
    ("i", "I", "ш", "Ш", "ן"),
    ("o", "O", "щ", "Щ", "ם"),
    ("p", "P", "з", "З", "פ"),
    ("[", "{", "х", "Х", "]"),
    ("]", "}", "ъ", "Ъ", "["),
    ("a", "A", "ф", "Ф", "ש"),
    ("s", "S", "ы", "Ы", "ד"),
    ("d", "D", "в", "В", "ג"),
    ("f", "F", "а", "А", "כ"),
    ("g", "G", "п", "П", "ע"),
    ("h", "H", "р", "Р", "י"),
    ("j", "J", "о", "О", "ח"),
    ("k", "K", "л", "Л", "ל"),
    ("l", "L", "д", "Д", "ך"),
    (";", ":", "ж", "Ж", "ף"),
    ("'", '"', "э", "Э", ","),
    ("z", "Z", "я", "Я", "ז"),
    ("x", "X", "ч", "Ч", "ס"),
    ("c", "C", "с", "С", "ב"),
    ("v", "V", "м", "М", "ה"),
    ("b", "B", "и", "И", "נ"),
    ("n", "N", "т", "Т", "מ"),
    ("m", "M", "ь", "Ь", "צ"),
    (",", "<", "б", "Б", "ת"),
    (".", ">", "ю", "Ю", "ץ"),
    ("/", "?", ".", ",", "."),
]

# Build char -> index for each layout (so we can find "g" -> index, then get ru at that index).
# We need from_char -> index, then index -> to_char. So: layout name -> (char_to_index, index_to_char_lower, index_to_char_upper).
# Actually convert() needs: given char in layout A, get index; then get char at index in layout B.
# So we need: for layout X, a dict from character to index. For layout Y, a list (or two for case) from index to character.
# One approach: for each layout, char_to_index dict. And we have a list of (en_lc, en_uc, ru_lc, ru_uc, he) so index_to_char for "en" is (en_lc, en_uc), etc.
# So: get_index(from_layout, char) -> index or None. get_char(to_layout, index, is_upper) -> char.
# We'll expose: LAYOUT_IDS = ("en", "ru", "he"), and get_char_to_index(layout_id), get_index_to_chars(layout_id).

LAYOUT_IDS = ("en", "ru", "he")

# Index -> (lower, upper) for each layout. Hebrew uses same for both.
_INDEX_TO_CHARS = {
    "en": [(row[0], row[1]) for row in _KEYS],
    "ru": [(row[2], row[3]) for row in _KEYS],
    "he": [(row[4], row[4]) for row in _KEYS],
}


def _build_char_to_index(layout_id: str) -> dict[str, int]:
    """Map each character (lower and upper) to its key index for the given layout."""
    result = {}
    for index, (lower, upper) in enumerate(_INDEX_TO_CHARS[layout_id]):
        result[lower] = index
        result[upper] = index
    return result


# Char -> index for each layout (used by convert.py).
CHAR_TO_INDEX = {
    layout_id: _build_char_to_index(layout_id) for layout_id in LAYOUT_IDS
}


def get_char_at_index(layout_id: str, index: int, uppercase: bool) -> Optional[str]:
    """Return the character at the given key index for the layout; uppercase chooses shifted form."""
    if index < 0 or index >= len(_INDEX_TO_CHARS[layout_id]):
        return None
    lower, upper = _INDEX_TO_CHARS[layout_id][index]
    return upper if uppercase else lower


def is_uppercase_in_layout(layout_id: str, index: int, char: str) -> bool:
    """True if char is the uppercase (shifted) form at this key in the given layout."""
    if index < 0 or index >= len(_INDEX_TO_CHARS[layout_id]):
        return False
    lower, upper = _INDEX_TO_CHARS[layout_id][index]
    # Layouts with no case (e.g. Hebrew) have lower == upper; treat as lowercase.
    if lower == upper:
        return False
    return char == upper

"""Convert text between keyboard layouts by key position (e.g. ghbdtn -> привет)."""

from .layouts import CHAR_TO_INDEX, LAYOUT_IDS, get_char_at_index, is_uppercase_in_layout


def convert(text: str, from_layout: str, to_layout: str) -> str:
    """
    Convert text from one keyboard layout to another by key position.
    Unmapped characters are left unchanged.
    """
    if from_layout not in LAYOUT_IDS or to_layout not in LAYOUT_IDS:
        return text

    from_map = CHAR_TO_INDEX[from_layout]
    result = []

    for char in text:
        index = from_map.get(char)
        if index is not None:
            uppercase = is_uppercase_in_layout(from_layout, index, char)
            new_char = get_char_at_index(to_layout, index, uppercase)
            if new_char is not None:
                result.append(new_char)
                continue
        result.append(char)

    return "".join(result)

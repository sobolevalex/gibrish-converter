"""Main window: INPUT/OUTPUT text areas, direction buttons, copy button."""

from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QGridLayout,
    QPushButton,
    QTextEdit,
    QLabel,
    QFrame,
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont

from src.app import DIRECTIONS, App
from src.gui import styles


def build_main_window(app_controller: App, clipboard) -> QWidget:
    """Build the main window layout and wire callbacks. Returns the root widget."""
    root = QWidget()
    root.setWindowTitle("Text Translator & Copy Tool")
    root.setMinimumSize(500, 400)
    root.setStyleSheet(f"background-color: {styles.BG_MAIN};")

    main_layout = QVBoxLayout(root)
    main_layout.setSpacing(styles.PAD_Y)
    main_layout.setContentsMargins(styles.PAD_X, styles.PAD_Y, styles.PAD_X, styles.PAD_Y)

    # Top: six direction buttons in two rows
    from_layout, to_layout = app_controller.get_direction()
    active_index = DIRECTIONS.index((from_layout, to_layout))
    direction_buttons: list[QPushButton] = []

    top_layout = QGridLayout()
    top_layout.setSpacing(4)
    buttons_per_row = 3

    for idx, (from_l, to_l) in enumerate(DIRECTIONS):
        label = f"({from_l}->{to_l})"
        btn = QPushButton(label)
        btn.setCursor(Qt.CursorShape.PointingHandCursor)
        if idx == active_index:
            btn.setStyleSheet(
                f"background-color: {styles.BG_BUTTON_ACTIVE}; color: {styles.FG_BUTTON_ACTIVE}; "
                f"font-size: {styles.FONT_SIZE_BUTTON}pt; padding: {styles.PAD_Y}px {styles.PAD_X}px; border: 1px solid #ccc; border-radius: 4px;"
            )
        else:
            btn.setStyleSheet(
                f"background-color: {styles.BG_BUTTON}; color: {styles.FG_BUTTON}; "
                f"font-size: {styles.FONT_SIZE_BUTTON}pt; padding: {styles.PAD_Y}px {styles.PAD_X}px; border: 1px solid #ccc; border-radius: 4px;"
            )
        direction_buttons.append(btn)
        row, col = idx // buttons_per_row, idx % buttons_per_row
        top_layout.addWidget(btn, row, col)

    main_layout.addLayout(top_layout)

    def _highlight_direction_buttons() -> None:
        from_l, to_l = app_controller.get_direction()
        active = DIRECTIONS.index((from_l, to_l))
        for i, btn in enumerate(direction_buttons):
            if i == active:
                btn.setStyleSheet(
                    f"background-color: {styles.BG_BUTTON_ACTIVE}; color: {styles.FG_BUTTON_ACTIVE}; "
                    f"font-size: {styles.FONT_SIZE_BUTTON}pt; padding: {styles.PAD_Y}px {styles.PAD_X}px; border: 1px solid #ccc; border-radius: 4px;"
                )
            else:
                btn.setStyleSheet(
                    f"background-color: {styles.BG_BUTTON}; color: {styles.FG_BUTTON}; "
                    f"font-size: {styles.FONT_SIZE_BUTTON}pt; padding: {styles.PAD_Y}px {styles.PAD_X}px; border: 1px solid #ccc; border-radius: 4px;"
                )

    # Center: INPUT and OUTPUT text areas
    center_layout = QHBoxLayout()
    center_layout.setSpacing(12)

    text_font = QFont(styles.FONT_FAMILY, styles.FONT_SIZE_TEXT)
    label_font = QFont(styles.FONT_FAMILY, styles.FONT_SIZE_LABEL)
    label_font.setBold(True)

    # Left: INPUT
    left_frame = QFrame()
    left_frame.setStyleSheet(f"background-color: {styles.BG_MAIN};")
    left_layout = QVBoxLayout(left_frame)
    left_layout.setContentsMargins(0, 0, 6, 0)
    input_label = QLabel("INPUT")
    input_label.setFont(label_font)
    input_label.setStyleSheet(f"color: {styles.FG_LABEL}; background-color: {styles.BG_MAIN};")
    left_layout.addWidget(input_label)
    input_text = QTextEdit()
    input_text.setPlaceholderText("")
    input_text.setPlainText("Welcome to the new translation tool. Select your language pair and enter text.")
    input_text.setFont(text_font)
    input_text.setStyleSheet(f"background-color: {styles.BG_TEXT}; border: 1px solid {styles.BORDER_TEXT}; border-radius: 4px; padding: 6px;")
    input_text.setMinimumHeight(200)
    left_layout.addWidget(input_text)
    center_layout.addWidget(left_frame, 1)

    # Right: OUTPUT
    right_frame = QFrame()
    right_frame.setStyleSheet(f"background-color: {styles.BG_MAIN};")
    right_layout = QVBoxLayout(right_frame)
    right_layout.setContentsMargins(6, 0, 0, 0)
    output_label = QLabel("OUTPUT")
    output_label.setFont(label_font)
    output_label.setStyleSheet(f"color: {styles.FG_LABEL}; background-color: {styles.BG_MAIN};")
    right_layout.addWidget(output_label)
    output_text = QTextEdit()
    output_text.setReadOnly(True)
    output_text.setFont(text_font)
    output_text.setStyleSheet(f"background-color: {styles.BG_TEXT}; border: 1px solid {styles.BORDER_TEXT}; border-radius: 4px; padding: 6px;")
    output_text.setMinimumHeight(200)
    right_layout.addWidget(output_text)
    center_layout.addWidget(right_frame, 1)

    main_layout.addLayout(center_layout, 1)

    def _refresh_output() -> None:
        raw = input_text.toPlainText()
        converted = app_controller.convert_input(raw)
        output_text.setPlainText(converted)

    def _on_direction_click(idx: int) -> None:
        from_l, to_l = DIRECTIONS[idx]
        app_controller.set_direction(from_l, to_l)
        _refresh_output()
        _highlight_direction_buttons()

    for idx, btn in enumerate(direction_buttons):
        btn.clicked.connect(lambda checked=False, i=idx: _on_direction_click(i))

    input_text.textChanged.connect(_refresh_output)
    _refresh_output()

    # Bottom: Copy to buffer button
    copy_btn = QPushButton("(copy to buffer)")
    copy_btn.setCursor(Qt.CursorShape.PointingHandCursor)
    copy_btn.setStyleSheet(
        f"background-color: {styles.BG_BUTTON}; color: {styles.FG_BUTTON}; "
        f"font-size: {styles.FONT_SIZE_BUTTON}pt; padding: {styles.PAD_Y}px {styles.PAD_X}px; border: 1px solid #ccc; border-radius: 4px;"
    )

    def on_copy() -> None:
        App.copy_to_clipboard(output_text.toPlainText(), clipboard)

    copy_btn.clicked.connect(on_copy)
    main_layout.addWidget(copy_btn, 0, Qt.AlignmentFlag.AlignHCenter)

    return root

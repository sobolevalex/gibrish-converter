"""Entry point: create application, build UI, run event loop."""

import sys
from pathlib import Path

# When run as 'python src/main.py', project root is not on sys.path; add it.
if __name__ == "__main__":
    _root = Path(__file__).resolve().parent.parent
    if str(_root) not in sys.path:
        sys.path.insert(0, str(_root))

from PySide6.QtWidgets import QApplication

from src.app import App
from src.gui import build_main_window


def main() -> None:
    app = QApplication(sys.argv)
    app_controller = App()
    clipboard = app.clipboard()
    window = build_main_window(app_controller, clipboard)
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()

# Gibrish Converter

A small Python GUI that converts text between keyboard layouts by key position (e.g. you typed in English layout but meant Russian). Converts between **English**, **Russian**, and **Hebrew** layouts.

**Examples:**

- `ghbdtn rfr ltkf` → `привет как дела` (en→ru)
- `руддщ рщц фку нщг` → `hello how are you` (ru→en)

## Requirements

- Python 3.8+
- Dependencies (all installable via pip, no system GUI stack needed):

```bash
pip install -r requirements.txt
```

This installs **PySide6** for the GUI so the app runs on any Python with pip.

## How to run

From the project root, with the venv activated:

```bash
pip install -r requirements.txt
python -m src.main
```

Or:

```bash
python src/main.py
```

## Directions

The app has six conversion directions (buttons at the top):

- **he→ru** — Hebrew to Russian
- **he→en** — Hebrew to English
- **en→ru** — English to Russian
- **en→he** — English to Hebrew
- **ru→he** — Russian to Hebrew
- **ru→en** — Russian to English

Type or paste in **INPUT**; **OUTPUT** updates automatically. Use **(copy to buffer)** to copy the output to the system clipboard.

## Layout sources

- **Russian**: Windows JCUKEN layout (same key positions as US QWERTY).
- **Hebrew**: Israeli standard (SI 1452) / Windows Hebrew QWERTY layout.

To run unit tests (optional; requires `pip install pytest`):

```bash
pytest tests/ -v
```

## Project structure

```
src/
  main.py           # Entry point
  app.py            # App controller (direction, convert, clipboard)
  gui/
    main_window.py  # Window, text areas, buttons
    styles.py       # Colors, fonts
  converter/
    layouts.py      # EN/RU/HE key-position tables
    convert.py      # convert(text, from_layout, to_layout)
tests/
  test_convert.py   # Unit tests for converter
```

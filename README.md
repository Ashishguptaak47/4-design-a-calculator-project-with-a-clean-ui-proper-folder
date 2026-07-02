# Modern Python Calculator

A beautiful, clean, and fully functional desktop calculator built in Python using standard `tkinter`. It features a dark flat design, standard scientific helper features (such as percent and square root calculations), full dynamic window resizing, and physical keyboard mapping bindings.

## Features
- **Clean modern flat design** with color-coded interactive states.
- **Keyboard support**: Map numerical keys, `+`, `-`, `*` (as ×), `/` (as ÷), `Enter` (as `=`), `BackSpace`, and `Escape`.
- **Robust mathematical engine**: Safely parses inputs using custom light sanitization without full raw string execution hazards.
- **Dynamic UI layout**: Perfectly scales when resizing the window.
- **Comprehensive test coverage** for the underlying mathematical operations.

## Structure
- `main.py`: The entry point script launching the calculator application.
- `calculator/`: Internal package directory.
  - `engine.py`: Safe expression evaluation functionality.
  - `ui.py`: Modern responsive layout built with Tkinter.
- `tests/`: Project unit tests verifying arithmetic processing.

## Installation & Run
Ensure you have Python 3.8+ installed.

```bash
# Run the application
python main.py

# Run the test suite
pip install -r requirements.txt
pytest
```

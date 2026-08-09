# File Error Handler

A short Python program that attempts to read the first line of a text file and displays a clear message when the file is missing, inaccessible, or unreadable.

## Concepts Demonstrated

- Functions
- Type hints
- File input with `with open(...)`
- `try` and `except`
- `FileNotFoundError`, `PermissionError`, and `OSError`
- Clear user feedback

## Run

```bash
python file_error_handler.py
```

The included demonstration intentionally requests `missing_file.txt` so the missing-file response can be observed:

```text
ERROR: The file 'missing_file.txt' was not found. Check the name or path and try again.
```

To test a successful read, create a text file and change the filename passed to `read_first_line()` in `main()`.

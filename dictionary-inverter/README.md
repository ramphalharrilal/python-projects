# Dictionary Inverter

This Python program reads item-to-category mappings from `input.txt`, converts them into category-to-item mappings, writes the result to `output.txt`, and displays both dictionaries.

## Example

Input:

```text
apple: red
cherry: red
grapes: black, green
```

Inverted output:

```text
red: apple, cherry
black: grapes
green: grapes
```

## Concepts Demonstrated

- Dictionaries and lists
- File reading and writing
- String parsing
- `enumerate()`
- `setdefault()`
- Functions and type hints
- Exception handling
- Relative project paths with `pathlib`

## Run

```bash
python dictionary_inverter.py
```

Edit `input.txt` to test different items and categories. Each line must use the format `item: category` or `item: category1, category2`.

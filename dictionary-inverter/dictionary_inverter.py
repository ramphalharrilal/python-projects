"""Read a dictionary from a file, invert it, and write the result."""

from pathlib import Path


def read_dictionary(filename: Path) -> dict[str, list[str]]:
    """Read item-to-category mappings from a text file."""
    original: dict[str, list[str]] = {}

    with filename.open("r", encoding="utf-8") as file:
        for line_number, raw_line in enumerate(file, start=1):
            line = raw_line.strip()
            if not line or line.startswith("#"):
                continue

            if ":" not in line:
                raise ValueError(
                    f"Line {line_number} must contain a colon: {line!r}"
                )

            item, category_text = line.split(":", maxsplit=1)
            item = item.strip()
            categories = [
                category.strip()
                for category in category_text.split(",")
                if category.strip()
            ]

            if not item or not categories:
                raise ValueError(
                    f"Line {line_number} must contain an item and category."
                )

            original[item] = categories

    return original


def invert_dictionary(
    original: dict[str, list[str]],
) -> dict[str, list[str]]:
    """Change item-to-category mappings into category-to-item mappings."""
    inverted: dict[str, list[str]] = {}

    for item, categories in original.items():
        for category in categories:
            inverted.setdefault(category, []).append(item)

    return inverted


def write_dictionary(
    filename: Path,
    dictionary: dict[str, list[str]],
) -> None:
    """Write category-to-item mappings to a text file."""
    with filename.open("w", encoding="utf-8") as file:
        for category, items in dictionary.items():
            file.write(f"{category}: {', '.join(items)}\n")


def display_dictionary(
    heading: str,
    dictionary: dict[str, list[str]],
) -> None:
    """Display a dictionary in a readable format."""
    print(f"\n{heading}")
    print("-" * len(heading))
    for key, values in dictionary.items():
        print(f"{key}: {', '.join(values)}")


def main() -> None:
    """Run the dictionary inversion program."""
    project_folder = Path(__file__).resolve().parent
    input_file = project_folder / "input.txt"
    output_file = project_folder / "output.txt"

    try:
        original = read_dictionary(input_file)
        inverted = invert_dictionary(original)
        write_dictionary(output_file, inverted)
    except FileNotFoundError:
        print(f"ERROR: Input file not found: {input_file}")
        return
    except (OSError, ValueError) as error:
        print(f"ERROR: {error}")
        return

    display_dictionary("Original Dictionary", original)
    display_dictionary("Inverted Dictionary", inverted)
    print(f"\nInverted dictionary written to: {output_file.name}")


if __name__ == "__main__":
    main()

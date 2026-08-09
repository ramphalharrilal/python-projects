"""Demonstrate safe file reading with exception handling."""


def read_first_line(filename: str) -> None:
    """Read and print the first line of a text file."""
    try:
        with open(filename, "r", encoding="utf-8") as file:
            first_line = file.readline().rstrip("\n")
        print(f"SUCCESS: First line in '{filename}': {first_line}")
    except FileNotFoundError:
        print(
            f"ERROR: The file '{filename}' was not found. "
            "Check the name or path and try again."
        )
    except PermissionError:
        print(f"ERROR: Permission was denied for '{filename}'.")
    except OSError as error:
        print(f"ERROR: The file could not be read: {error}")


def main() -> None:
    """Run the file-reading demonstration."""
    read_first_line("missing_file.txt")


if __name__ == "__main__":
    main()

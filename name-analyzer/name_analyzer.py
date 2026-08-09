"""Analyze a name using Python string operations."""

VOWELS = set("aeiou")


def get_character_count(name: str) -> int:
    """Ask for and validate the number of starting characters to display."""
    while True:
        raw_value = input(
            f"How many starting characters should be shown (1-{len(name)})? "
        )
        try:
            count = int(raw_value)
        except ValueError:
            print("Please enter a whole number.")
            continue

        if 1 <= count <= len(name):
            return count

        print(f"Enter a number from 1 to {len(name)}.")


def find_vowels(name: str) -> list[str]:
    """Return all vowels found in a name."""
    return [character for character in name if character.lower() in VOWELS]


def main() -> None:
    """Run the interactive name analyzer."""
    print("===== Name Analyzer =====")
    name = input("Enter a name: ").strip()

    if not name:
        print("A name is required.")
        return

    character_count = get_character_count(name)
    vowels = find_vowels(name)

    print("\n===== Analysis =====")
    print(f"Original name: {name}")
    print(f"First {character_count} characters: {name[:character_count]}")
    print(f"Vowels found: {', '.join(vowels) if vowels else 'None'}")
    print(f"Vowel count: {len(vowels)}")
    print(f"Reversed name: {name[::-1]}")


if __name__ == "__main__":
    main()

"""Wi-Fi password punchline entry for the sprint competition.

The module holds a single one-liner joke about a weak Wi-Fi password
and validates it against the competition gate before writing it out:
exactly one line, between 1 and 140 characters, valid UTF-8, and not
just whitespace. The entry text is kept as one constant so the joke
itself is easy to review and impossible to drift by accident.
"""

from pathlib import Path

# The entry text: one line, 105 characters, no trailing newline.
ENTRY_TEXT = (
    "You know your Wi-Fi password is weak when your neighbour's "
    "smart fridge joins before your own phone does."
)

OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"


def validate_entry(text: str) -> str:
    """Check the entry against the competition gate and return it."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be blank or whitespace only")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    encoded = text.encode("utf-8")
    if len(encoded) != len(text):
        raise ValueError("entry must be plain UTF-8 text")
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be between 1 and 140 characters")
    return text


def main() -> None:
    """Validate the entry and write it to /output/entry.txt."""
    text = validate_entry(ENTRY_TEXT)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(text, encoding="utf-8")
    print(f"Wrote {len(text)} characters to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()

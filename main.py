"""Write the fixed bounty entry to /output/entry.txt."""

import os


ENTRY = "I need one more dependency: a 12-byte is-odd package, because writing n % 2 myself would reinvent the wheel — and the wheel has 400 transitive dependencies."

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARACTERS = 200


def validate_entry(entry):
    """Check the entry before it is written."""
    if not entry:
        raise ValueError("entry must not be empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > MAX_CHARACTERS:
        raise ValueError("entry exceeds 200 characters")
    return entry


def write_entry(entry, output_path=OUTPUT_PATH):
    """Write exactly entry bytes with no added trailing newline."""
    output_dir = os.path.dirname(output_path)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as output_file:
        output_file.write(entry)


def main():
    write_entry(validate_entry(ENTRY))


if __name__ == "__main__":
    main()

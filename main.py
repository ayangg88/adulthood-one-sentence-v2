from pathlib import Path
import re


WORD_LIMIT = 25


# Store-review voice: a buyer complains that the chair pile becomes a second wardrobe.
# Entry: Would not recommend: clean laundry goes straight onto the chair, where it ages into a second wardrobe.
ENTRY = "Would not recommend: clean laundry goes straight onto the chair, where it ages into a second wardrobe."


def validate_entry():
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError("Entry must contain 1-160 characters")
    if ENTRY.splitlines() != [ENTRY]:
        raise ValueError("Entry must be one line")
    if "  " in ENTRY:
        raise ValueError("Entry must not contain double spaces")
    if len(ENTRY.split()) > WORD_LIMIT:
        raise ValueError(f"Entry exceeds the {WORD_LIMIT}-word limit")
    if not ENTRY.endswith(".") or ENTRY.count(".") != 1:
        raise ValueError("Entry must end with exactly one period")
    if re.search(r"(?:\b[a-z][a-z0-9+.-]*://|\bwww\.|\bmailto:|\b[\w-]+(?:\.[\w-]+)*\.[a-z]{2,}\b)", ENTRY, re.IGNORECASE):
        raise ValueError("Entry must not contain links")


def write_entry(destination=Path("/output/entry.txt")):
    destination = Path(destination)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    validate_entry()
    write_entry()

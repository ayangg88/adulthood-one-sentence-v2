from pathlib import Path


# Entry: Would not recommend: clean laundry goes straight onto the chair, where it ages into a second wardrobe.
ENTRY = "Would not recommend: clean laundry goes straight onto the chair, where it ages into a second wardrobe."
assert len(ENTRY.split()) <= 25, "Entry exceeds the 25-word limit"
assert 1 <= len(ENTRY) <= 160 and ENTRY.count(".") == 1 and "\n" not in ENTRY


def write_entry(destination=Path("/output/entry.txt")):
    destination = Path(destination)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    write_entry()

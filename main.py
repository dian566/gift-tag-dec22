"""Write one fictional Christmas gift tag (<=120 characters) to /output/entry.txt."""

import os

ENTRY = (
    "To: my brother. From: the last slice of pie. "
    "I hid behind the Brussels sprouts. Come alone. Bring a fork."
)


def validate(entry: str) -> str:
    """Enforce the gate: UTF-8 text, 1-120 characters, not only whitespace."""
    if not entry.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("gift tag must be a single line")
    if not 1 <= len(entry) <= 120:
        raise ValueError(f"entry is {len(entry)} characters; limit is 120")
    entry.encode("utf-8")  # raises if not encodable as UTF-8
    return entry


def main() -> None:
    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(entry)


if __name__ == "__main__":
    main()

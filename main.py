"""Kettle Is Getting Ideas: a 3 p.m. text from an empty mug."""

import os

ENTRY_TEXT = (
    "3:00 p.m. — This is your mug. We've been empty for two hours. "
    "The kettle is getting ideas."
)


def write_entry() -> str:
    # Empty for two hours; the text goes out before the kettle acts.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)
    return ENTRY_TEXT


if __name__ == "__main__":
    message = write_entry()
    print(message)

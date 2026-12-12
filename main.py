#!/usr/bin/env python3
"""Write one funny line: the excuse your Wi-Fi gave for dropping."""

import os
from pathlib import Path

ENTRY = (
    "I didn't drop you; I fainted — the neighbour's microwave "
    "out-screamed my signal, 47 devices grabbed me at once, and my "
    "red light blinked Morse for 'help.'"
)


def validate_entry(entry: str) -> None:
    """Guard the contest rules: one line, at most 200 characters."""
    assert entry == entry.strip(), "entry must not have outer whitespace"
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"
    assert 0 < len(entry) <= 200, f"entry length invalid: {len(entry)}"
    # The joke must stay concrete: a real router detail has to be present.
    assert "microwave" in entry and "red light" in entry
    assert entry.startswith("I didn't drop you"), "router must speak first"


def main() -> None:
    validate_entry(ENTRY)
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()

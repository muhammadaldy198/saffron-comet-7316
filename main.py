"""Deterministic entry writer for the Wi-Fi Password Punchline Sprint.

Writes one single-line joke (max 140 characters) to /output/entry.txt.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

ENTRY_TEXT = (
    "Our Wi-Fi guest network was never for guests. It was for my wife, "
    "so she could forget the real password in peace."
)


def entry_text() -> str:
    assert 1 <= len(ENTRY_TEXT) <= 140
    assert ENTRY_TEXT.strip()
    return ENTRY_TEXT


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()

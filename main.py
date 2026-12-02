"""One-line pitch: sunscreen a vampire would actually buy."""

from os import environ
from pathlib import Path

PITCH = (
    "SPF 50: the only way you'll ever see a sunrise "
    "without becoming one. One bottle, and brunch on a "
    "patio is finally on the menu."
)


def main() -> None:
    size = len(PITCH)
    if size < 1 or size > 199:
        raise ValueError(f"entry must be 1-199 characters, got {size}")
    folder = Path(environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(PITCH + "\n", encoding="utf-8")
    print(PITCH)


if __name__ == "__main__": main()

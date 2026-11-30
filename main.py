"""Defend Your Weirdest Food Combo in One Line.

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output):
a defense of banana fried in butter and splashed with soy sauce.

The gate wants UTF-8 text of 1 to 199 characters, not only whitespace,
so the program checks the line before writing and re-reads the file
after writing to prove the bytes on disk are the line it meant.
"""

import os

LINE = (
    "Fry a banana in butter, splash it with soy sauce, and the "
    "caramelized edges go salty-sweet while the middle stays "
    "custardy \u2014 dessert that forgot it was supposed to behave."
)


def check_line(text: str) -> str:
    """Return the stripped line, or raise if it would fail the gate."""
    text = text.strip()
    if not 1 <= len(text) <= 199:
        raise ValueError(f"line is {len(text)} chars, gate wants 1-199")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    if not text.strip():
        raise ValueError("line must not be only whitespace")
    return text


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    text = check_line(LINE)

    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")

    with open(path, "rb") as f:
        data = f.read()
    if data.decode("utf-8").strip() != text:
        raise ValueError("round-trip mismatch: file is not the line")
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()

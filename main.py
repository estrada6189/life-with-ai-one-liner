"""One Line, Real Laughs: Life With AI Assistants entry.

Writes a single original funny line (max 140 characters) about daily
life with AI assistants to $MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only.
"""

import os

LINE = (
    "I told my AI 'don't judge me,' then asked how to un-send a text "
    "— it judged me politely, in bullet points."
)


def validate(line: str) -> str:
    """Return the trimmed line, or raise if it would fail the gate."""
    line = line.strip()
    if not line:
        raise ValueError("line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"line must be 1-140 chars, got {len(line)}")
    # Round-trip through UTF-8 so encoding problems surface here,
    # not at the sealed scorer.
    line.encode("utf-8").decode("utf-8")
    return line


def main() -> None:
    line = validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line)


if __name__ == "__main__":
    main()

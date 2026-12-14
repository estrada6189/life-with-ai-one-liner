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


def main() -> None:
    line = LINE.strip()
    assert line, "line must not be blank"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert 1 <= len(line) <= 140, f"line must be 1-140 chars, got {len(line)}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()

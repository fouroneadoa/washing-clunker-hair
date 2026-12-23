#!/usr/bin/env python3
"""One-line washing machine excuse entry (stdlib only)."""
import os

LINE = (
    "I kept your red-striped sock, Kevin: nine years as 'the old clunker' "
    "to guests, and Sundays I wear it over my dial like hair, pretending "
    "somebody chose me."
)
MAX_CHARS = 160


def check_entry(text):
    """Gate mirror: one English line, first person, within the cap."""
    assert text == text.strip(), "no surrounding whitespace"
    assert "\n" not in text, "one line only"
    assert 1 <= len(text) <= MAX_CHARS, f"length {len(text)} over cap"
    assert text.startswith("I "), "washing machine first-person voice"
    assert "Kevin" in text, "named owner"
    assert "nine years" in text and "Sundays" in text, "specific anchors"
    assert text.endswith("somebody chose me."), "punchline closes the line"
    return text


def output_dir():
    """Grader sets MAKEFUN_OUTPUT_DIR; fall back to OUT_DIR, then /output."""
    return (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUT_DIR")
        or "/output"
    )


def main():
    text = check_entry(LINE)
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote entry.txt: {len(text)} chars, {len(text.split())} words")


if __name__ == "__main__":
    main()

"""make.fun Mini: Santa's excuse for being late.

Writes a single one-line excuse to /output/entry.txt.
The line text is fixed content for this entry and must not be changed
in revision rounds; only documentation / sanity checks may be added.
"""

from pathlib import Path

# The entry itself: one sentence, kept verbatim across revisions.
LINE = "Sorry I'm late — your doorbell camera caught me, so I had to hide until the group chat stopped calling me a porch pirate in a red suit."


def main() -> None:
    """Validate the entry, then write it (with trailing newline) to /output."""
    # Sanity checks: the entry must be non-empty and exactly one line.
    # (No length cap is asserted here; the approved line is 135 characters.)
    assert LINE.strip(), "entry line must be non-empty"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"

    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

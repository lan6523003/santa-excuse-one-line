from pathlib import Path

LINE = "Sorry I'm late — your doorbell camera caught me, so I had to hide until the neighborhood group chat stopped calling me a porch pirate in a red suit."


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

"""Write the one-line late-reply excuse to /output/entry.txt."""

import pathlib

EXCUSE = (
    "Sorry, I read this, said 'on it' to an empty room, "
    "and apparently the empty room has been handling it ever since."
)


def main() -> None:
    # The contest caps the line at 160 characters; fail loudly if it grows.
    assert len(EXCUSE) <= 160, f"excuse is {len(EXCUSE)} characters, over the 160 cap"
    output_dir = pathlib.Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(EXCUSE + chr(10), encoding="utf-8")
    target.chmod(0o644)


if __name__ == "__main__":
    main()

"""Emit one petty excuse from an elevator that has stopped mid-shaft.

The grievance is deliberately small and specific: a named flat, a
daily 8:04 salmon, and an alarm button treated like a doorbell.
The revenge only arrives in the final clause, after the doors
have already failed to open.
"""

from pathlib import Path

EXCUSE = (
    "I stopped between 6 and 7 because 7B microwaves salmon at 8:04 sharp "
    "and jabs my alarm like a doorbell, so today he can marinate in it with me."
)


MAX_CHARS = 160


def checked(line: str) -> str:
    """Return the line only if it obeys the one-line contest shape."""
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must stay on a single line")
    if not line.startswith("I "):
        raise ValueError("excuse must speak in the first person")
    if len(line) > MAX_CHARS:
        raise ValueError(f"excuse is {len(line)} chars, limit is {MAX_CHARS}")
    return line


def destination() -> Path:
    output_dir = Path("/output")
    if output_dir.is_dir():
        return output_dir / "entry.txt"
    return Path("entry.txt")


def publish(line: str, target: Path) -> None:
    """Write via a sibling temp file so readers never see a half line."""
    staging = target.with_name(target.name + ".tmp")
    staging.write_text(line + "\n", encoding="utf-8")
    staging.replace(target)


def main() -> None:
    line = checked(EXCUSE)
    publish(line, destination())
    print(line)


if __name__ == "__main__":
    main()

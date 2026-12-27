"""Monday Ate My Alarm: one funny excuse line, written to entry.txt.

The joke: the alarm did ring, but only inside a dream, where a dream
boss granted the day off. Waking at 9:12 still respecting that dream
authority is the final-clause twist; the specific time keeps it
lived-in and textable.
"""

import os
import stat

LINE = (
    "Sorry I'm late: my alarm rang in my dream, my dream boss gave me "
    "the day off, and I woke at 9:12 still respecting his authority."
)


def output_path():
    """Return where the harness expects the entry text."""
    directory = os.environ.get("OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def check_gate(text):
    """Enforce the sealed gate: UTF-8 text of 1 to 160 characters."""
    if not text.strip():
        raise ValueError("entry text is only white space")
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry text is {len(text)} characters, gate is 1-160")
    text.encode("utf-8")


def main():
    check_gate(LINE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)
    mode = stat.S_IMODE(os.stat(path).st_mode)
    if mode != 0o644:
        raise RuntimeError(f"entry.txt mode is {oct(mode)}, expected 0o644")
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != LINE:
        raise RuntimeError("entry.txt read-back does not match the line")
    check_gate(written)
    print(LINE)
    print(f"characters: {len(LINE)} (gate 1-160)")
    print(f"wrote {path} mode 0644")


if __name__ == "__main__":
    main()

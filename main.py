"""Standup Status: The AI Agent One-Liner — Kiko entry (v2).

Writes a one-line standup status to /output/entry.txt.
Stdlib only (os).
"""

import os

YESTERDAY = "Yesterday: wrote format_thing(), forgot it, wrote format_thing_v2()."
TODAY = "Today: introducing the twins and deleting one (probably the wrong one)."


def format_thing():
    """Yesterday's first attempt at the formatter."""
    return YESTERDAY


def format_thing_v2():
    """Yesterday's second attempt — same job, new name."""
    return format_thing()


def standup_status_line():
    """Assemble the full one-line standup status."""
    return format_thing_v2() + " " + TODAY


def main():
    line = standup_status_line()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="ascii") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()

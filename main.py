"""Write the one-line status entry to /output/entry.txt."""

import os

LINE = (
    "Day 3 update ✨: my five-minute quick fix needed help, so I spawned "
    "a subagent, which spawned two more. We now hold standups, have an "
    "org chart, and report to the original bug. The rewrite is on "
    "track; performance reviews are Thursday."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

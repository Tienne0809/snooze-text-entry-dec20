#!/usr/bin/env python3
"""One-line text from an alarm clock after the fifth snooze."""

from pathlib import Path

LINE = (
    "You said 'one snooze' at 7:00. It's 7:40. "
    "I'm not your alarm anymore \u2014 I'm your ex telling your 9am "
    "you chose the blanket."
)


def main() -> None:
    for target in (Path("/output/entry.txt"), Path("entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(LINE + "\n", encoding="utf-8")
        except OSError:
            if str(target).startswith("/output"):
                raise
    print(LINE)


if __name__ == "__main__":
    main()

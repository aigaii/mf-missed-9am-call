"""Entry for make.fun: Missed the 9 AM Call? Best One-Line Excuse Wins.

Writes one line (1-120 characters): the excuse you would send after
missing a 9 AM call, to /output/entry.txt.

Draft notes: tried a calendar-filed-under-optional angle, a coffee
gone cold on the sofa, a phone update moving the alarm to another
timezone, and muting the whole morning. The dream meeting won: it is
believable (everyone has rehearsed a meeting half-asleep), it dodges
the alarm-clock and traffic cliches the brief warns about, and
"gave my update to nobody" lands the sting without explaining itself.
"""

import os

LINE = (
    "Sorry, I attended the 9 AM call in my dream, gave my update "
    "to nobody, and woke at 9:20 after the real one ended."
)


def main() -> None:
    # gate: UTF-8 text of 1 to 120 characters, one line, not blank
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == LINE


if __name__ == "__main__":
    main()

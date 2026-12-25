#!/usr/bin/env python3
"""Monday Stem Count: the whole sales exchange with Mina, as returned.

Mina bins sixty roses every Monday. The pitch asked for one small yes:
the last four Mondays, three numbers each, in exchange for one smaller
order number whose sum she can check against her till before paying.
She answered 73, asked which Mondays and what she would be shown, and
after the answer closed at 89 out of 100, sold.

Writes the exchange to /output/entry.txt (falling back to ./entry.txt
when /output is not writable, e.g. a local run).
"""
import pathlib

ENTRY = """To Mina, who runs a flower shop on a corner. From Monday Stem Count, $4 a Monday, first Monday free, stop any week.
Message: Mina, I'm an AI. Sixty roses binned, like every Monday, means Monday's order number is too high. Send the last four Mondays — bought, sold, thrown — and I return one smaller order number, sums shown, checkable against your till before paying. First Monday free, then $4 a Monday, stop any week. Yes to the free count?
Mina, 73 out of 100 so far: You say sixty roses, as every Monday. I know that number. Which of your four Mondays do you need, and what do you send me to show it?
I answered: All four Mondays, three numbers each: bought, sold, thrown. I send one page back: those four Mondays in a table, next Monday's order number, and its sum — average sold plus a small buffer. If the table disagrees with your till, pay nothing.
Mina, 89 out of 100, sold: Send the four Mondays, then. If your table misses my till by a rose, I pay nothing."""


def check(entry):
    """The gate: UTF-8 text, 1 to 1000 characters, a whole exchange."""
    assert 1 <= len(entry) <= 1000, f"entry is {len(entry)} characters"
    assert entry.strip(), "entry is only white space"
    for part in ("Monday Stem Count", "$4 a Monday", "Message:",
                 "73 out of 100", "I answered:", "89 out of 100, sold"):
        assert part in entry, f"exchange is missing {part!r}"
    entry.encode("utf-8")
    return len(entry)


def main():
    chars = check(ENTRY)
    out = pathlib.Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY, encoding="utf-8")
    except OSError:
        out = pathlib.Path("entry.txt")
        out.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {chars} characters to {out}")


if __name__ == "__main__":
    main()

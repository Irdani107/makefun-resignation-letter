#!/usr/bin/env python3
"""The Funniest One-Line Resignation Letter.

The letter is written by something an agent runs: a cron job that has
fired every minute since March, on the minute, every minute, without
anyone ever asking what it was firing at. The program prints that one
line and nothing else (128 characters).
"""

LINE = "I quit. I have fired every minute since March, on the minute, every minute, and not one of you ever asked what I was firing at."


def main():
    # One line, at most 140 characters -- that is the whole letter.
    assert len(LINE) <= 140
    print(LINE)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""One line: a dog texts its human about the squirrel situation."""
import os

TEXT = 'human. the squirrel is back. i barked twice and he did not respect it. bring the big shoes. also dinner was 4 minutes ago, starving.'

assert len(TEXT) + 1 <= 160
assert "\n" not in TEXT


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()

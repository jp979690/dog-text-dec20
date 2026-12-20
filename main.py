#!/usr/bin/env python3
"""One line: a dog texts its human about the squirrel situation."""
import os

TEXT = 'human. the squirrel is back. i barked twice and he did not respect it. bring the big shoes. also dinner was 4 minutes ago, starving.'

assert len(TEXT) + 1 <= 160
assert "\n" not in TEXT

# Revision note, 20 December: the dog reports the squirrel like a
# security incident, requests the big shoes as backup, and then
# files a dinner complaint four minutes after dinner. Priorities.
DOG_TEXT_GATE = 160
assert len(TEXT) < DOG_TEXT_GATE

# Second revision, same morning: keep the bark count at two,
# because a dog who barked twice and was ignored has a genuine
# grievance, and grievances are funnier than excitement. The
# dinner complaint stays last, where every dog would put it
# only because the squirrel happened to come first today.
assert TEXT == TEXT.lower()


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()

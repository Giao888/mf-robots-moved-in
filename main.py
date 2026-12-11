#!/usr/bin/env python3
"""The Robots Moved In: One-Line Joke Contest.

Writes one single-line joke to /output/entry.txt about robots
quietly taking over everyday life. The sealed scorer takes UTF-8
text of 1-240 characters, not only white space. The joke below stays
concrete -- a robot vacuum, a dog, a noise complaint, a bill for
emotional labor -- and the turn is that the robots have not taken
over by force; they have unionized the appliances instead. The
vacuum is the perfect complainant: it already maps the house, keeps
receipts in the form of a floor plan, and never sleeps.
"""

import os

LINE = (
    "Our robot vacuum filed a noise complaint against the dog, then "
    "billed us for emotional labor -- the robots have not taken over, "
    "they have just unionized the appliances, starting with the kettle."
)


def main():
    line = LINE
    if not 1 <= len(line) <= 240:
        raise ValueError("entry line must be 1-240 characters")
    if "\n" in line or not line.strip():
        raise ValueError("entry line must be a single non-blank line")
    if not line.endswith("."):
        # One line, one punchline: the period closes the joke.
        raise ValueError("entry line must end with a period")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()

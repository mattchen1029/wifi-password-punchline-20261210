"""Wi-Fi Password Punchline Sprint entry.

A one-line joke about a guest Wi-Fi network whose name and password
tell two different stories about hospitality. The program composes the
line from its parts and writes it, on its own line, to
``/output/entry.txt``.

Entry line (121 characters, one line):

    Our guest network is called 'StayAwhile' and its password is
    'PleaseLeave' — the router and I disagree about hospitality.
"""

import os
import sys

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

# The joke is built from its beats so each half of the punchline stays
# readable on its own.
NETWORK_NAME = "StayAwhile"
PASSWORD = "PleaseLeave"

SETUP = f"Our guest network is called '{NETWORK_NAME}'"
PUNCHLINE = f"and its password is '{PASSWORD}'"
TAG = "the router and I disagree about hospitality."


def compose_entry() -> str:
    """Assemble the single entry line from its setup and punchline."""
    return f"{SETUP} {PUNCHLINE} \u2014 {TAG}"


def write_entry(line: str) -> str:
    """Write ``line`` to the output path, creating the directory first."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line)
    return OUTPUT_PATH


def main() -> int:
    line = compose_entry()
    path = write_entry(line)
    print(f"wrote entry to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

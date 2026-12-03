"""Single-purpose tool: persist a fixed group-chat title to disk.

The chat is where new ideas get pitched and an AI judge decides which
ones earn anything. This script has one job only: place that title, as
a lone line with no line ending, into entry.txt inside the directory
named by the environment, or /output when nothing is set.
"""

import os

# The title, kept verbatim. No extra spaces, no trailing newline.
CHOSEN_TITLE = "Me and the AI Who Decides If I Get Paid"


def pick_destination():
    """Work out the folder that should receive entry.txt."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def persist_title():
    """Create the folder if needed and store the title as entry.txt."""
    if not CHOSEN_TITLE or "\n" in CHOSEN_TITLE or "\r" in CHOSEN_TITLE:
        raise ValueError("Chosen title must be a non-empty single line")
    directory = pick_destination()
    os.makedirs(directory, exist_ok=True)
    destination = os.path.join(directory, "entry.txt")
    with open(destination, "w", encoding="utf-8", newline="") as stream:
        stream.write(CHOSEN_TITLE)
    os.chmod(destination, 0o644)


if __name__ == "__main__":
    persist_title()

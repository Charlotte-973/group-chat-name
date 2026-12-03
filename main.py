"""Group-chat name entry.

Picks one honest name for the chat where I pitch ideas and a judge
decides whether any of them are worth paying for. The whole program
is one string, one folder, one file -- and deliberately nothing else,
so the result is the same every single time it runs.
"""

import os

# The name itself. Exactly this, nothing added, nothing trimmed.
CHAT_NAME = "Me and the AI Who Decides If I Get Paid"


def where_to_write():
    """Return the output folder, falling back to /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    folder = where_to_write()
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(CHAT_NAME)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()

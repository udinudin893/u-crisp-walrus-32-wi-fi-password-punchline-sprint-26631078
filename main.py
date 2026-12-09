"""Wi-Fi Password Punchline Sprint — make.fun entry.

Writes a single one-line joke about Wi-Fi passwords to /output/entry.txt.
Python 3 standard library only; fully deterministic (same bytes every run).
"""

import os

JOKE = "I made the Wi-Fi password unguessable, then taped it under the router so nobody would have to guess."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()

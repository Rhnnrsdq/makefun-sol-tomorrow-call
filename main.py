"""SOL Tomorrow: writes one line to /output/entry.txt."""

import os
import sys

LINE = (
    "SOL closes Friday 11 Dec at $63.40 as perp shorts opened on the $60 retest "
    "get liquidated through $62 and force-bought higher; wrong below $59.50."
)


def main() -> None:
    path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

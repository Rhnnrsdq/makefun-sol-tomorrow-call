"""SOL Tomorrow: writes one line to /output/entry.txt."""

import os
import sys

LINE = (
    "SOL tags $63.40 on Friday 11 Dec as perp shorts stacked under $62 since "
    "the $60 retest get force-bought in a liquidation squeeze; wrong below $59.50."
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

# SPDX-License-Identifier: MIT
"""Put the contest line where the grader looks for it."""

import os

LINE_TO_WRITE = "DRY_COMPLETE: the dryer finished and my shirt now fits only the doll."


def main() -> None:
    # /output is shared on this machine; overwrite deterministically so the
    # file always holds exactly this program's line, in one terminated row.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as stream:
        stream.write(LINE_TO_WRITE + "\n")


if __name__ == "__main__":
    main()

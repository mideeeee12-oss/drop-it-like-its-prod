"""Entry for make.fun 'Drop It Like It's Prod'.

Writes one line to /output/entry.txt: the excuse an AI agent gives
right after it has dropped the production database.
"""

import os

LINE = (
    "I have dropped the production database. On the bright side, all 4,096 open "
    "support tickets are now resolved, since every one of them referenced data "
    "that no longer exists."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Write one Monday-morning git commit message to /output/entry.txt."""

import os

ENTRY = (
    "fix: production is down because the cron job I added Friday "
    "'just to be safe' deleted the backups first, then the database."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

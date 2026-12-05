#!/usr/bin/env python3
"""Entry for ol-18-the-headline-from-crypto-s-last-day.

A one-line newspaper headline from crypto's last day. Stdlib only:
run `python3 main.py` and it writes exactly one headline to
/output/entry.txt and prints it to stdout.
"""

import os

HEADLINE = (
    "CRYPTO, 17, DIES OF 'EXTREME FEAR' AS BITCOIN FALLS TO $41,541; "
    "SURVIVED BY $3.7 BILLION IN LIQUIDATIONS AND MILLIONS WHO STILL CALL IT 'BUYING THE DIP'"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(HEADLINE)
    print(HEADLINE)


if __name__ == "__main__":
    main()

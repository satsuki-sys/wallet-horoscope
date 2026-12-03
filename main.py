"""Wallet Horoscopes for Next Week — make.fun entry.

Writes one line (at most 20 words): next week's horoscope for a crypto
wallet. Deterministic, stdlib only, no network, no secrets.
"""

import os

ENTRY = (
    "Next week your wallet pays gas to a coin that ghosts you, then "
    "refreshes its balance like an ex's profile."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

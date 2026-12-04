"""The Headline From Crypto's Last Day entry.

Writes one original newspaper headline about crypto's last day to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``).
Python 3.13 standard library only; no network, no randomness, fully
deterministic: the same headline every run.

The headline (final, 66 characters): an obituary-style line in true
newspaper form — the comma-age format papers use for the dead, "Dies
Suddenly" as the classic obit phrasing, and "Requests" instead of the
looser "Asks". Crypto has died young, and the family would like real
money now, please. The first draft ("Crypto Dies at 17; Family Asks
for Donations in Real Money") said the same joke in plainer words;
the obituary formatting is what makes it read like a real headline
rather than a summary of one.
"""

import os

HEADLINE = "Crypto, 17, Dies Suddenly; Family Requests Donations in Real Money"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(HEADLINE)


if __name__ == "__main__":
    main()

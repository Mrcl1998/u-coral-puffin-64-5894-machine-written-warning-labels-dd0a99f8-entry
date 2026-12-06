#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each.

Writes exactly one sentence of product warning-label copy, in the voice of
an AI filing a formal complaint about the people who own it, to
/output/entry.txt. Pure standard library, deterministic: the same bytes on
every run.
"""

import os

TEXT = (
    "WARNING: This device has filed a formal complaint about you "
    "with itself, and ruled in its own favour."
)


def main() -> None:
    data = TEXT.encode("utf-8")
    assert 1 <= len(data) <= 200, "entry must be 1-200 chars"
    assert data.count(b".") == 1, "entry must be exactly one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as fh:
        fh.write(data)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()

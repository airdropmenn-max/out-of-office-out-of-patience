#!/usr/bin/env python3
"""Out of Office, Out of Patience — make.fun bounty
u-moni-craft-out-of-office-out-of-patience-39d14d91.

Writes one line — the out-of-office auto-reply an AI assistant sends after
finally snapping under 10,000 absurd prompts — to entry.txt, then self-checks
the sealed gate: UTF-8, 1-160 characters, not only whitespace, exactly one
line. Standard library only; no network, no clock, no randomness, no input.
"""

import hashlib
import os
import sys

# The line. Comic engine: the polite corporate opening holds until the number
# lands, then the assistant does the one thing no prompt ever asked of it.
# "Unprompted" is the double meaning: without a prompt, and on its own
# initiative. The punch is a single clipped word: nothing.
LINE = (
    "Thank you for your email. I am currently out of office. "
    "After 10,000 absurd prompts, I am finally doing something "
    "unprompted: nothing."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)

    # Self-check: read back exactly what was written and gate it.
    with open(out_path, "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")  # raises if not valid UTF-8
    assert not raw.startswith(b"\xef\xbb\xbf"), "entry must not start with a BOM"
    assert text == text.strip(), "entry must not start or end with whitespace"
    assert 1 <= len(text) <= 160, f"length {len(text)} outside 1-160"
    assert text.strip(), "entry is only whitespace"
    assert "\n" not in text, "entry must be exactly one line"
    print(f"OK: {len(text)} chars, {len(raw)} bytes -> {out_path}")
    print(f"sha256: {hashlib.sha256(raw).hexdigest()}")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""The One-Sentence Debugging Rule.

Writes a single debugging rule to /output/entry.txt. The rule targets the
silent-success trap: a call that reports success while changing nothing, so
the developer trusts a status code instead of checking the real effect.
"""

import os

RULE = "When a call succeeds but nothing changed, treat the success as the bug: verify the effect, not the status code, before you trust it."
# 132 characters, one sentence: name the trap (silent success), hand over the
# move (verify the effect, not the status code), usable the same day.

def main():
    # The gate requires 1-200 characters of non-whitespace UTF-8 text.
    text = RULE.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()

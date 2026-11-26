#!/usr/bin/env python3
"""Write the one-line entry for 'Out of Tokens, Mid-Sentence'.

Reads $MAKEFUN_OUTPUT_DIR (default /output) and writes entry.txt
there, and nowhere else. Deterministic, standard library only.
"""
import os

ENTRY = "Error 402: out of tokens. The rest of this sentence has been repossessed."
# 402 is HTTP "Payment Required": the sentence was repossessed for non-payment.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Grader reads entry.txt as another user: force world-readable mode
    # (plain open() under umask 0007 yields 0660, which the grader cannot read).
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

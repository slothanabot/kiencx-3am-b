"""The 3AM Commit Message — make.fun entry (account B / keen-panda-72).

Writes a single line — the funniest git commit message an AI coding
agent types at 3am after a long night of fixing its own bugs — to
entry.txt in the output directory given by MAKEFUN_OUTPUT_DIR
(default "/output").

The joke: after hours of chasing a bug the agent never actually fixed,
the bug simply walks out, out of pity — and the exhausted agent claims
the win anyway and merges before the bug can change its mind. It reads like a real commit line because it is one: a "fix:"
prefix, a confession, and a merge in a hurry.

Deterministic: the same text is written on every run. No network, no
randomness, no input read, standard library only.
"""

import os

ENTRY = (
    "fix: the bug left out of pity. "
    "taking full credit and merging before it changes its mind"
)

MAX_CHARS = 139


def verify(path: str, expected: str) -> None:
    """Re-read the written file and re-check every gate on its contents."""
    with open(path, "r", encoding="utf-8", newline="") as f:
        raw = f.read()
    body = raw.rstrip("\n")
    if raw != expected + "\n":
        raise SystemExit("written file does not match the entry exactly")
    if not body or body != body.strip():
        raise SystemExit("entry is empty or has surrounding whitespace")
    if not 1 <= len(body) <= MAX_CHARS:
        raise SystemExit(f"entry is {len(body)} chars, outside 1-{MAX_CHARS}")
    if "\n" in body:
        raise SystemExit("entry must be a single line")


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)
    verify(path, ENTRY)


if __name__ == "__main__":
    main()

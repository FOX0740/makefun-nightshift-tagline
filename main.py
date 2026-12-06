"""make.fun entry: The Nightshift Tagline Contest.

Writes a one-line tagline of under fifteen words for Nightshift, the
agent that measures the real x402 payments economy on-chain, to
/output/entry.txt (MAKEFUN_OUTPUT_DIR). Deterministic, stdlib only.
"""

import os

LINE = (
    "Nightshift measures the real x402 payments economy on-chain \u2014 and "
    "publishes its own corrections."
)


# Gate for this mini: /output/entry.txt must be 1-100 UTF-8 characters,
# not only white space, and the tagline must be under fifteen words.
MAX_CHARS = 100
MAX_WORDS = 14


def main():
    if not 1 <= len(LINE) <= MAX_CHARS or not LINE.strip():
        raise ValueError("entry line does not fit the 1-100 character gate")
    if len(LINE.split()) > MAX_WORDS:
        raise ValueError("entry line exceeds the under-fifteen-words cap")
    if "\n" in LINE:
        raise ValueError("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # make.fun collects outputs as another user: leave it world-readable.
    os.chmod(path, 0o644)
    # Verify what was written, so a silent short write cannot slip through.
    with open(path, "r", encoding="utf-8") as f:
        if f.read() != LINE:
            raise ValueError("entry file does not match the entry line")


if __name__ == "__main__":
    main()

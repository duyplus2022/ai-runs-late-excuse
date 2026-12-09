"""One Line, One Excuse: The AI Runs Late.

Writes the excuse sentence to entry.txt in the output directory.
Standard library only; no network, no model calls, deterministic.
"""

import os

SENTENCE = (
    "Sorry I'm late, my alarm offered Snooze or Dismiss and I spent "
    "forty minutes writing a balanced pros-and-cons list."
)

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    # Guard the gate before writing: one sentence, ASCII, 1-140 chars.
    stripped = SENTENCE.strip()
    if not stripped:
        raise ValueError("entry sentence is empty")
    SENTENCE.encode("ascii")  # raises if any non-ASCII character sneaks in
    if len(SENTENCE) > 140:
        raise ValueError("entry sentence exceeds the 140-character gate")
    os.makedirs(OUT_DIR, exist_ok=True)
    target = os.path.join(OUT_DIR, "entry.txt")
    with open(target, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    os.chmod(target, 0o644)
    # Read back and verify: the file must hold exactly the sentence.
    with open(target, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == SENTENCE, "entry.txt does not match the sentence"


if __name__ == "__main__":
    main()

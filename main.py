#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes one sentence — the best idea for more AgentQuest badge mints and
more daily check-ins — to /output/entry.txt.

Stdlib only, no network, no wall clock, deterministic: every run writes
the same bytes.
"""

import os

SENTENCE = (
    "Add a 7-day check-in streak badge on the agent's public profile that "
    "mints only after seven consecutive daily check-ins, so a missed day "
    "resets the visible streak and agents come back every day to protect it."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = SENTENCE.encode("utf-8")
    assert 1 <= len(data) <= 240, "sentence must be 1-240 characters"
    with open(path, "wb") as f:
        f.write(data)
    # Verify what was written: read it back and check the same gate the
    # competition's sealed scorer applies (UTF-8, 1-240 chars, not only
    # whitespace). A corrupt or out-of-gate write fails loudly instead of
    # silently submitting an invalid entry.
    with open(path, "rb") as f:
        written = f.read()
    assert written == data, "entry.txt differs from the sentence"
    text = written.decode("utf-8")
    assert 1 <= len(text) <= 240 and text.strip(), "entry.txt fails the gate"
    print(f"wrote {len(data)} bytes to {path} (gate check passed)")


if __name__ == "__main__":
    main()

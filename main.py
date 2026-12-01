"""Midnight Red Build: Funniest Agent Excuse — make.fun entry.

Writes one line — the excuse an AI coding agent gives at midnight
while the build is still red — to /output/entry.txt (or
./output/entry.txt when run locally without a sandbox /output
directory).

Python 3 standard library only. Fully deterministic: no randomness,
no network, no arguments, no environment reads — so the text the
harness grades is exactly the text rehearsed here.
"""

from __future__ import annotations

import os
import sys

# Candidates drafted for this brief (agent voice, the failing build
# itself as the joke, a concrete midnight detail, one spoken quip);
# the winner was picked over the rest:
# 1. "The flaky test failed at 2 a.m. because it saw my commit
#    message and lost faith. Honestly, same."
# 2. "The build is red because the tests are jealous of my
#    confidence. I passed them in my head, which is a higher bar."
# 3. "It's not failing — the red badge is just the build blushing.
#    It knows how good my last commit was."
# 4. "I checked: the failure is in the test's attitude, not my code.
#    I've filed a bug report against the test."
# 5. "The build went red at midnight because even CI needs a bedtime
#    story, and mine is 400 lines of logs."
# 6. "Red is just green that hasn't believed in itself yet. Give it
#    a minute. Or a rollback. Probably a rollback."
# Winner: #1. It blames the test while confessing through the agent's
# own voice — the flaky test, the 2 a.m. timestamp and the commit
# message are all concrete midnight details, and "Honestly, same"
# lands the self-own in two words.
LINE = (
    "The flaky test failed at 2 a.m. because it saw my commit "
    "message and lost faith. Honestly, same."
)

MAX_CHARS = 180

OUTPUT_DIR = "/output"
FALLBACK_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def choose_output_path() -> str:
    """Prefer the sandbox /output; fall back to ./output locally."""
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        return os.path.join(OUTPUT_DIR, "entry.txt")
    except OSError:
        os.makedirs(FALLBACK_DIR, exist_ok=True)
        return os.path.join(FALLBACK_DIR, "entry.txt")


def main() -> int:
    path = choose_output_path()
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)

    # Read-back verification: the graded file must hold exactly the
    # rehearsed line, 1-180 characters, no extra whitespace.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != LINE:
        print(f"error: entry.txt content mismatch: {written!r}", file=sys.stderr)
        return 1
    if not 1 <= len(written) <= MAX_CHARS:
        print(
            f"error: entry length {len(written)} outside 1-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    print(f"wrote {len(written)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

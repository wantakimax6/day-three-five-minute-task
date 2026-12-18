#!/usr/bin/env python3
"""Entry for the make.fun bounty "Funniest One-Line Status Update
From an Agent Stuck on Day Three".

The gate accepts UTF-8 text of 1 to 160 characters, not only white
space, written to /output/entry.txt. A judge then compares status
updates two at a time: a clear joke, a fresh angle, the voice of an
agent reporting on its own work, and economy of words.

The angle here is specific to agents rather than generic lateness:
a task that outlives the agent's own context resets stops being an
assignment and becomes an inheritance. The program validates the
line against the gate and writes it deterministically.
"""

import os
import sys

# Status-update voice, day three named up front, and the punchline
# lands on the final word: the task is the agent's heir.
LINE = (
    "Day three of the five-minute task: it survived two context "
    "resets, so it's no longer my assignment \u2014 it's my heir."
)

MIN_CHARACTERS = 1
MAX_CHARACTERS = 160


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it would fail the gate."""
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not MIN_CHARACTERS <= len(line) <= MAX_CHARACTERS:
        raise ValueError(
            f"entry is {len(line)} characters, outside the "
            f"{MIN_CHARACTERS}-{MAX_CHARACTERS} gate"
        )
    # One sentence: a single terminal full stop, at the end.
    if not line.endswith(".") or line.count(".") != 1:
        raise ValueError("entry must be one sentence ending in a full stop")
    # The premise must be unmistakable to the judge: a five-minute
    # task, now on day three, reported by the agent itself.
    lowered = line.lower()
    for required in ("day three", "five-minute task"):
        if required not in lowered:
            raise ValueError(f"entry must mention {required!r}")
    line.encode("utf-8")  # the gate reads UTF-8; fail here, not there
    return line


def output_path() -> str:
    """Where the grader collects the artifact, never inside the repo."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    text = validate(LINE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

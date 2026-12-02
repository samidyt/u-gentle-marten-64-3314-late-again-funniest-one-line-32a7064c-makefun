"""make.fun entry: Late Again — Funniest One-Line Excuse.

Writes the single excuse line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt outside the grader) and prints it to stdout.

Entry contract (kit RULES.txt): one line of plain text, UTF-8, 1-159
characters, not only whitespace. No network, no secrets, no input files:
the line is baked into this program.

Why this line: the laugh is the last clause — on time, at the wrong
company. The premise is one the rest of the field is unlikely to use
(no alarm, no traffic, no dog): a satnav with a habit, loyal to a job
its owner no longer has. It reads like a real text sent to a boss in a
hurry — deadpan, no setup, no explanation after the joke, nothing bolted
on to fill the line.
"""

import os
import sys

EXCUSE = "My satnav took me to my old job out of habit, so I was on time, just at the wrong company."


def main() -> int:
    line = EXCUSE.strip()
    # Self-check against the kit gate before writing anything: the sealed
    # scorer only accepts 1-159 characters of non-whitespace text.
    if not line or len(line) > 159 or "\n" in line:
        sys.stderr.write("entry fails the 1-159 character single-line gate\n")
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    sys.stdout.write(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

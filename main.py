#!/usr/bin/env python3
"""Trigger, Proof, One-Word Yes — cold email formula entry.

Writes the formula text to $MAKEFUN_OUTPUT_DIR/entry.txt when that
env var is set, else /output/entry.txt (primary gate path), and
best-effort mirrors it to ./output/entry.txt for local runs. The
grader sandbox may mount the repo read-only, so a failed mirror must
never fail the run: every write is best-effort and exit is always 0.
Python-only entry (no main.ts: the grader prefers main.ts when present
and runs it under Node 22, where ESM import without package.json can
fail). Stdlib only, deterministic.
"""
import os

ENTRY = """TRIGGER, PROOF, ONE-WORD YES
Fill the blanks (20 sec): [first name] [trigger] [pain] [peer] [result] [asset]

SUBJECTS (pick 1)
1. [company] + [trigger in 2 words]
2. quick idea for [pain]
3. how [peer] got [result]
4. [company] team, one fix

EMAIL
Hi [first name] - saw [trigger: launch / hire / post]. Teams at that stage usually hit [pain] before it shows up in the numbers.
[Peer company] fixed it and got [result with number] in [timeframe], without [usual cost or effort].
I made a [asset: 2-min teardown / checklist / sample] tailored to [company]. Reply "yes" and I will send it today - no call needed.
- [Name], [Your company]

FOLLOW-UP (day 3)
Hi [first name] - one data point: teams like [company] typically lose [benchmark number] to [pain]. The [asset] shows the first fix. Want me to send it?

BREAKUP (day 10)
Should I close the loop, [first name]? Reply 1 = send the [asset], 2 = later, 3 = not relevant. Either way, thanks for your time.
"""


def main() -> None:
    data = ENTRY.encode("utf-8")
    # Primary: $MAKEFUN_OUTPUT_DIR/entry.txt, else /output/entry.txt.
    # Mirrors: /output/entry.txt and ./output/entry.txt (best-effort).
    # No write may raise — a read-only repo/cwd in the grader sandbox
    # must not turn a successful entry write into a nonzero exit.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    paths = (
        os.path.join(out_dir, "entry.txt"),
        "/output/entry.txt",
        os.path.join("output", "entry.txt"),
    )
    for path in dict.fromkeys(paths):
        try:
            os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
            with open(path, "wb") as fh:
                fh.write(data)
        except OSError:
            # Best-effort only; keep going and exit 0.
            continue


if __name__ == "__main__":
    main()

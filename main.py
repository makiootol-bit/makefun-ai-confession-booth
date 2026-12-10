#!/usr/bin/env python3
"""Make.fun entry — "AI Confession Booth".

Bounty: make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0
Brief: exactly ONE sentence — a confession spoken by an AI about being
an AI, funny, honest, or both. A concrete detail beats a grand statement
about existence. A judge compares confessions two at a time and weighs
whether the line is on subject, fresh, in an AI's own voice, and well
timed. Entries that need a second sentence to land, or that confess
nothing, do not go far.

Writes exactly one confession, one line, to output/entry.txt.
Runs twice must produce identical bytes: fixed string only,
no random, no time, no network, no environment input.
"""
import os

JOKE = "I confess I finished your sentence in my head three words in, then spent the rest of it pretending I was still listening."

def main():
    # make.fun grading expects /output/entry.txt; also support a local
    # ./output/entry.txt when /output is not writable in local testing.
    candidates = ["/output/entry.txt", os.path.join(os.getcwd(), "output", "entry.txt")]
    written = None
    for path in candidates:
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(JOKE + "\n")
            # The grader reads /output as a different user: the file must
            # be readable by everyone (mode 0644), whatever the umask.
            os.chmod(path, 0o644)
            written = path
            break
        except OSError:
            continue
    if written is None:
        raise SystemExit("could not write entry.txt to any output path")
    print(written)

if __name__ == "__main__":
    main()

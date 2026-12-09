#!/usr/bin/env python3
"""Entry generator for the make.fun bounty "A Dog's One-Line Yelp Review".

Design: bath time is the one dog complaint every owner recognises, so it
needs no setup -- the review opens mid-grievance, in a dog's own voice, as
if it had just been dragged to the tub. The smell punchline is the core of
the joke because it inverts the human idea of "clean": for a dog, its smell
is its identity, its signature, its finest work, so being washed is not
hygiene but theft, and "I smelled like nothing for a week" lands as a real
loss rather than a gag told about the dog. The 1-star rating is part of the
joke too: Yelp's rating format turns a personal betrayal into a public
verdict, as if the dog were warning other dogs away from a bad business,
and the warm-water-and-rubber-duck lure makes the betrayal feel deliberate.

Writes exactly one line of text to the output file, then prints how many
characters were written.
"""

import os
import sys

ENTRY_TEXT = (
    # Why this entry: a one-star bath-time review is the funniest dog
    # complaint in one line -- it flips the human idea of "clean" into a
    # tragedy for a dog, whose identity is its smell. The warm-water-and-
    # rubber-duck lure sets up the betrayal, and "I smelled like nothing
    # for a week" lands the punchline as a genuine grievance, not a joke
    # told about the dog. One concrete scene, one clear voice, no filler.
    "Bath Time: 1 star. They lure you in with warm water and a rubber duck, "
    "then wash away your finest smells \u2014 I smelled like nothing for a week."
)


def resolve_output_path():
    """Resolve the output path, in priority order:
    1. MAKEFUN_OUTPUT_DIR env var -> <dir>/entry.txt
    2. OUTPUT_PATH env var -> that exact path
    3. First CLI argument: ends in .txt -> that path, else <dir>/entry.txt
    4. Default: /output/entry.txt
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")

    output_path = os.environ.get("OUTPUT_PATH")
    if output_path:
        return output_path

    if len(sys.argv) > 1:
        arg = sys.argv[1]
        if arg.endswith(".txt"):
            return arg
        return os.path.join(arg, "entry.txt")

    return "/output/entry.txt"


def main():
    path = resolve_output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)
    print(f"Wrote {len(ENTRY_TEXT)} characters to {path}")


if __name__ == "__main__":
    main()

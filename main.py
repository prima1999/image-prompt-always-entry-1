#!/usr/bin/env python3
"""One reusable image prompt, plus the one detail it forces.

The entry is exactly two lines: a paste-ready prompt with a subject
slot that works for a person, a product, a pet, a room, or a street,
and the single concrete visual detail that prompt always forces.
The whole file stays within the 140-character gate.
"""

import os
import sys

PROMPT_LINE = "[subject], candid 35mm film photo, side daylight, shallow focus, blurred chipped-paint edge at frame left"
DETAIL_LINE = "chipped-paint foreground edge"

SCENE_NOTES = [
    "one subject slot serves a grandmother, a kettle, a cat, or a cafe",
    "candid framing catches the subject mid-life, never posed for a poster",
    "35mm grain softens skin and steel with the same honest texture",
    "daylight from one side carves cheekbones, fur, and bottle glass alike",
    "shallow focus separates the subject from its background",
    "a foreground edge adds depth to portraits and still lifes",
    "the blurred edge sits at frame left so it never hides the subject",
    "chipped paint reads as wear a real place would show",
]

LIGHT_NOTES = [
    "a window, a doorway, or open shade all give the same side light",
    "uneven daylight leaves one corner dim, the way real rooms look",
    "soft shadow under the chin or the rim keeps materials believable",
    "light raking across the foreground makes the chipped paint read",
    "daylight needs no props, so the prompt travels anywhere",
    "the same light works at a kitchen table or a market stall",
]

DETAIL_NOTES = [
    "one forced detail only, so the picture never turns into a prop list",
    "chipped paint gives the model flakes, bare wood, and a hard edge",
    "the detail lives in the foreground and leaves the subject untouched",
    "that small wear implies years of hands passing the same doorway",
    "the second line names the detail in plain words",
    "no quality adjectives are needed when the nouns are concrete",
]


def build_entry():
    """Return the two-line entry text, prompt first, detail second."""
    lines = [PROMPT_LINE, DETAIL_LINE]
    return "\n".join(lines) + "\n"


def check_entry(text):
    """Fail loudly if the entry breaks the gate or the brief."""
    body = text.rstrip("\n")
    lines = body.split("\n")
    if len(lines) != 2:
        raise ValueError("entry must be exactly two lines")
    if len(lines[0]) > 140:
        raise ValueError("prompt line exceeds 140 characters")
    if len(body) > 140:
        raise ValueError("whole entry exceeds 140 characters")
    if not lines[0].strip() or not lines[1].strip():
        raise ValueError("entry lines must not be blank")
    return True


def output_path():
    """The grader reads /output/entry.txt; fall back locally."""
    preferred = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(preferred), exist_ok=True)
        return preferred
    except OSError:
        local = os.path.join(os.getcwd(), "output", "entry.txt")
        os.makedirs(os.path.dirname(local), exist_ok=True)
        return local


def main():
    text = build_entry()
    check_entry(text)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())

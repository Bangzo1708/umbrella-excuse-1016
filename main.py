"""One-line excuse, told by the umbrella that supposedly vanished.

The joke is built from a very ordinary rainy-day scene: a stand full of
nearly identical black umbrellas outside a cafe.  The owner leaves one
there, comes back in a hurry, grabs a similar stranger, and later tells
the story as if the original umbrella had mysteriously disappeared.

Giving the umbrella the last word reverses that story.  It was not lost
at all; it was swapped, and the replacement is described in umbrella
terms -- straighter ribs -- so the accusation of disloyalty lands on the
human instead of on the object that got left behind.
"""

import os


# Three candidate excuses were considered for this entry:
#
# 1. The cafe-stand swap: the owner abandons the umbrella among dozens
#    of identical black umbrellas, takes home a better-looking stranger,
#    and still calls the original one disloyal.  Concrete, visual, and
#    the loyalty reversal gives it a clean final twist.
#
# 2. The wind retirement: after watching a cousin flipped inside out on
#    a street corner, the umbrella hides under a bus seat before its own
#    ribs become modern art.  Funny, but wind fear is an obvious route.
#
# 3. The witness-protection stand: the umbrella claims a new identity
#    after the owner returns to a stand of lookalikes calling every one
#    of them "mine".  Quotable, though the cafe scene is less immediate
#    than the swap and the joke needs more setup to land.
#
# Candidate 1 wins because a reader can picture it instantly, the voice
# is unmistakably the umbrella's, and the last word reframes the whole
# disappearance as the owner's betrayal rather than the umbrella's.

EXCUSE = (
    "You didn't lose me — you left me dripping in a cafe stand with "
    "forty identical black umbrellas, then took home a stranger with "
    "straighter ribs and called me disloyal."
)


def checked_line(text):
    """Return the excuse only if it obeys the one-line contest gate."""
    line = " ".join(text.split())
    if not line:
        raise ValueError("the excuse must not be empty")
    if len(line) > 280:
        raise ValueError("the excuse must fit in 280 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("the excuse must be a single line")
    return line


def output_path():
    """Use /output in the grader, with an override for local checks."""
    directory = os.environ.get("OUTPUT_DIR", "/output")
    if directory != "/output":
        os.makedirs(directory, exist_ok=True)
    return os.path.join(directory, "entry.txt")


def main():
    line = checked_line(EXCUSE)
    with open(output_path(), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()

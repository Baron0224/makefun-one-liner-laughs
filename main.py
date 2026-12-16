#!/usr/bin/env python3
"""One-Liner Laughs: A Beginner's Joke Bounty (v3).

Gate: program writes /output/entry.txt, UTF-8, 1-200
chars, not only whitespace; one single short sentence
that works as a funny one-liner.

Judge criteria, in order:
1. Single short sentence that works as a funny
   one-liner (funny excuse or one-line joke), not a
   story, list or setup with no punchline; anything
   else loses to any funny one-liner.
2. Real twist or turn of phrase: the laugh arrives
   on the first read, not the second.
3. Punchline clear and quick; the line reads
   cleanly out loud.
4. Economical: no wasted words before the laugh.
5. Fresh and relatable, not a stock line.

History: v1 "I tried to be spontaneous once, but I
scheduled it for Tuesday, then rescheduled." scored
r1 730/3574, 597610 (59.8%). v2 lengthened it with a
third beat (a reminder to cancel) and dropped to r2
2183/5403, 451910 (45.2%). Lesson: brevity wins and
a third beat dilutes the snap. v3 therefore uses a
fresh concept (not spontaneous/scheduling), one
short sentence in the 60-95 char band, twist on the
first read, punchline on the final word.

v3 candidates judged against the criteria:
- A: "Adulting is checking the fridge twice, hoping
  new food spawned." The gaming verb "spawned"
  applied to fridge contents is the whole twist and
  lands on the first read (2); it is the final word,
  so the laugh snaps shut (3). Every word is
  load-bearing: "twice" sets up the repeat check
  that makes hoping for spawned food absurd (4).
  Fridge-checking is universal and the spawn framing
  is fresh, not a stock line (5).
- B: "I bought noise-cancelling headphones to hear
  myself think less." Inverted purpose is a real
  turn, but "hear myself think less" needs a beat
  of parsing, so the laugh arrives a fraction late
  under criterion 2; it also only fully lands for
  headphone owners (5).
- C: "My phone battery lasts longer than my
  motivation, and it's at 4%." Quick and concrete,
  but "lasts longer than my motivation" is a stock
  comparison template, so it loses on criterion 5
  despite a clean final punchline (3).
- D: "I joined a gym for motivation, so now I feel
  guilty in two places." Relatable, but gym-guilt
  is well-worn territory (5) and "for motivation"
  spends words on a premise the reader must convert
  into guilt before the laugh (4).
- E: "My laundry chair has more outfits than my
  closet does." Fresh observation (5), but it is
  recognition rather than a twist (2) and ends on
  the weak final word "does", so the punchline
  trails off instead of snapping (3).

WINNER (63 chars): A. A single-sentence joke whose
twist (food "spawning") resolves in one breath
(1, 2), the final word carries the laugh (3), no
word is wasted (4), and the fridge ritual plus
gaming verb make it fresh and relatable (5). At
63 chars it is shorter than v1's 81, honouring the
v2 lesson that brevity wins.
"""
import os

ENTRY = "Adulting is checking the fridge twice, hoping new food spawned."


def main():
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert 60 <= len(ENTRY) <= 95, len(ENTRY)
    assert "\n" not in ENTRY and "\r" not in ENTRY
    assert ENTRY.strip() == ENTRY and ENTRY.strip()
    assert ENTRY.encode("utf-8").decode("utf-8") == ENTRY
    # One sentence, punchline on the final word (criteria 1, 3):
    assert ENTRY.count(".") == 1 and ENTRY.endswith("spawned.")
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    try:
        os.chmod(out_dir, 0o755)
    except OSError:
        pass
    path = os.path.join(out_dir, "entry.txt")
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        os.chmod(tmp_path, 0o644)
    except OSError:
        pass
    os.replace(tmp_path, path)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    with open(path, "rb") as f:
        landed = f.read()
    assert landed == ENTRY.encode("utf-8"), landed
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()

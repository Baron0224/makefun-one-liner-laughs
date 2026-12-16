#!/usr/bin/env python3
"""One-Liner Laughs: A Beginner's Joke Bounty (v2).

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

Candidates judged against the criteria:
- DRAFT A: "My houseplant didn't die, it quit
  without notice and left no forwarding address."
  Charming personification (5), but the laugh
  needs two steps (quit, then address), so the
  twist lands a beat slower under criterion 2.
- DRAFT B: "I tried to be spontaneous once, but I
  scheduled it for Tuesday, then rescheduled."
  The self-contradiction is the whole joke:
  spontaneous vs scheduled resolves on the first
  read (2), every word before the punchline is
  load-bearing (4), and "rescheduled" snaps shut
  as the final word (3). An earlier "planned it
  for Tuesday and cancelled" was flatter;
  "rescheduled" keeps the bureaucracy alive,
  which is funnier.

WINNER (81 chars): DRAFT B. A purer one-sentence
joke than the houseplant line: the excuse
contradicts itself in one breath (1, 2), and the
final word carries the laugh (3).
v2 (round 1: 730/3574, score 597610): v1's two-beat contradiction worked; v2 adds a third bureaucratic beat - a reminder to cancel - so the joke escalates instead of stopping, with the laugh still on the final word (criteria 2, 3, 4).
"""
import os

ENTRY = "I tried to be spontaneous once, but I scheduled it for Tuesday, rescheduled it to Thursday, then set a reminder to cancel."


def main():
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY and "\r" not in ENTRY
    assert ENTRY.strip() == ENTRY and ENTRY.strip()
    assert ENTRY.encode("utf-8").decode("utf-8") == ENTRY
    # One sentence, punchline on the final word (criteria 1, 3):
    assert ENTRY.count(".") == 1 and ENTRY.endswith("reminder to cancel.")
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

#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth — make.fun entry.

Writes one 1-star review of Planet Earth to /output/entry.txt.
The review was written against the judge's brief in order: it
reads as a 1-star review (star rating, "would not stay
again"), the laugh comes from the observation itself, the
complaint is specific and recognisable (71% salt-water floor,
the other 29% moving, shaking or erupting), the wording is
tight with a clear turn, and the angle holds up on a second
read without leaning on vague weather, traffic or Mondays.
"""

import os

ENTRY = (
    "\u2605\u2606\u2606\u2606\u2606 Would not stay again: the floor is 71% salt "
    "water, and the other 29% occasionally moves, shakes, or erupts "
    "without warning."
)


def main() -> None:
    # Gate: 1-159 characters, not only white space. The program
    # fails loudly rather than writing an entry the sealed
    # scorer would refuse: a silent bad write would score zero
    # with no chance to fix it after the run. The length is
    # counted in characters, not bytes, because the gate is
    # stated in characters (each star glyph is one character).
    assert 1 <= len(ENTRY) <= 159, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip() == ENTRY and ENTRY.strip() != ""
    assert "\n" not in ENTRY and "\r" not in ENTRY
    assert all(ord(c) >= 32 for c in ENTRY), "no control characters"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write to a sibling temp file first, then rename into place:
    # the grader only ever sees a complete entry.txt, never a
    # half-written one if the run is cut short mid-write.
    tmp_path = os.path.join(out_dir, ".entry.txt.tmp")
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
        f.flush()
        os.fsync(f.fileno())
    # The grader collects outputs as another user, so the file must
    # stay readable by everyone: mode 0644, never the 0600 that a
    # temp-file helper would leave behind. Set it before the rename
    # so the visible file is never briefly unreadable.
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, path)


if __name__ == "__main__":
    main()

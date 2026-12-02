"""Name the Final Boss — entry program.

DECISION RECORD (pass 2 — revised)
================================

The judge scores one name, 1-3 words, on five criteria:
  (1) original final-boss name, 1-3 words and nothing else;
  (2) sounds EPIC when spoken aloud — weight and threat, a last
      encounter's title;
  (3) MEMORABLE — repeatable days later;
  (4) fits a final boss — hints at scale, power or menace without
      explaining itself;
  (5) FRESH — not a blend of familiar fantasy/sci-fi name parts.

Per-criterion scores (1-5) for each candidate:

  Candidate            (1) (2) (3) (4) (5)  Verdict
  "The Grinning Deep"   5   3   4   3   2   REJECTED
  "Kargul Vane"         5   4   3   1   3   REJECTED
  "The Last Syllable"   5   4   5   5   5   CHOSEN

Candidates considered:

  A. "The Grinning Deep"
     - Epic: decent — "Deep" carries scale, "Grinning" menace.
     - Memorable: yes, the image sticks.
     - Fit: a lurking abyss-thing, plausible final boss.
     - Fresh: WEAK. "Grinning" + "Deep" are both well-worn horror
       parts; it reads like a generated dungeon name.
     - REJECTED: fails (5); too close to generic dark-fantasy blends.

  B. "Kargul Vane"
     - Epic: hard consonants (K, G) give it spoken weight.
     - Memorable: the invented surname "Kargul" is distinctive.
     - Fit: a proper name with no meaning — it hints at nothing,
       so it says nothing about scale or menace; the player learns
       nothing from hearing it.
     - Fresh: invented, so superficially fresh — but an invented
       syllable salad is the oldest fantasy trick in the book.
     - REJECTED: fails (4); a name that hints at nothing cannot
       carry a final encounter, and (5) is only cosmetically met.

  C. "The Last Syllable"
     - Epic: spoken aloud it lands like a verdict — "the LAST
       syllable" is the final word ever spoken, the sound the
       world ends on. Quiet weight rather than shouting, which
       suits a last encounter.
     - Memorable: the phrase is unusual enough to repeat days
       later, and its meaning ("the final word") is self-anchoring.
     - Fit: a boss that IS the end of language/story — scale and
       menace implied by finality itself, without explaining how.
     - Fresh: no fantasy name parts at all (no shadow/void/dark/
       king/reaper); it borrows from language, not from genre.
     - CHOSEN. It is the only candidate that scores on all five
       criteria at once, and it does so without leaning on a
       single familiar boss-name trope.

Names already visible in the field ("Mother of Teeth",
"The Save-Eater", "The Pale Verdict", "Bold Parallax") were
avoided outright, as were generic blends ("Shadow King",
"Dark Lord", "Void Reaper").

CHOSEN NAME: "The Last Syllable" (3 words, 17 characters).

Pass-2 changes: corrected the character count (17, not 18 — verified
against the actual bytes written); added the per-criterion scoring
table above so the choice is auditable, not just argued; tightened
the self-check to also reject digits, double spaces and any
leading/trailing whitespace in the entry.
"""

import os

CHOSEN_NAME = "The Last Syllable"


def main() -> None:
    # Gate: 1-3 words, 1-60 chars, not only whitespace. Fail loudly
    # rather than writing an invalid entry.
    name = CHOSEN_NAME
    assert name == name.strip(), "chosen name must have no leading/trailing whitespace"
    assert name.strip(), "chosen name must not be blank"
    assert 1 <= len(name) <= 60, (
        f"chosen name must be 1-60 chars, got {len(name)}"
    )
    assert len(name.split()) <= 3, (
        f"chosen name must be 1-3 words, got {len(name.split())}"
    )
    assert "  " not in name, "chosen name must not contain double spaces"
    assert not any(ch.isdigit() for ch in name), (
        "chosen name must not contain digits"
    )

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the entry is the name and nothing else.
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(name)


if __name__ == "__main__":
    main()

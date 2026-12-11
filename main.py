"""Restart Required to Update: The Honest One-Line Popup — make.fun entry (program/v1).

Writes a single brutally honest restart-popup line to /output/entry.txt.

Candidates considered (all one line, under 200 chars):

  1. "Restart required to install updates. Your 40 unsaved tabs will close
     — including the job application you spent 3 hours on. The update?
     Slightly rounder icons."
     CHOSEN (158 chars): the highest-stakes specific loss (a job
     application, 3 hours of work — the one tab that actually matters)
     against the most trivial possible update (rounder icons). Three
     beats — the popup voice, the loss, the punchline question — give it
     comedic timing, and every detail is painfully realistic: everyone
     has lost unsaved tabs to an update that changed nothing visible.

  2. "Restart required. All 40 unsaved tabs will be lost, including the
     one you swore you'd read someday. The update fixes a bug you've
     never had."
     Rejected (140 chars): "bug you've never had" is a good honest twist,
     but the lost tab is generic ("the one you'd read someday") — no
     concrete stake, so the pain lands softer than candidate 1.

  3. "Your computer must restart to install updates. Your 40 unsaved
     tabs — gone. The update is 98% new icons and 2% a security fix for
     a printer you don't own."
     Rejected (154 chars): the update half is the funniest of the set,
     but the loss half is generic ("tabs — gone") with no named victim,
     so the realism criterion scores lower than candidate 1.

  4. "Restart now to install updates. Your 40 unsaved tabs will be
     deleted, including the recipe, the job form, and the tab you opened
     in 2023. The update: new emoji."
     Rejected (160 chars): the list of three tabs is vivid, but the list
     dilutes the punch — three medium stakes instead of one sharp one —
     and "new emoji" is a weaker payoff than "slightly rounder icons".

  5. "Restart required to install updates. Your 40 unsaved tabs will
     close. The one with your rent payment? Also closed. The update just
     makes the logo slightly bigger."
     Rejected (162 chars): rent payment is a strong stake, but the
     sentence rhythm is choppy (three short stops) and "logo slightly
     bigger" is a flatter punchline than candidate 1's.

  6. "Restart required. Your 40 unsaved tabs will be closed forever —
     including the one you opened in 2023 and swore you'd read. The
     update changes nothing you'll notice."
     Rejected (164 chars): "tab from 2023" is relatable, but "changes
     nothing you'll notice" tells the joke instead of showing it the way
     "slightly rounder icons" does.

The chosen line is emitted verbatim, with no trailing newline.
"""

import os

ENTRY = (
    "Restart required to install updates. Your 40 unsaved tabs will close "
    "\u2014 including the job application you spent 3 hours on. "
    "The update? Slightly rounder icons."
)


def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 199 characters,
    # not only white space, exactly one line.
    assert 1 <= len(ENTRY) <= 199, "entry length out of gate: %d" % len(ENTRY)
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert ENTRY.strip(), "entry must not be only white space"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

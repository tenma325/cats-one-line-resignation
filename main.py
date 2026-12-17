"""A house cat resigns, politely, and hands the dog its chair.

Written for the make.fun bounty The Cat's One-Line Resignation
Letter, this program holds a single line, at most twenty-five
words, in which a house cat formally resigns from living with
its human. The letter treats the whole arrangement as a job:
the 6 a.m. yowling is reframed as unpaid overtime, the litter
box becomes middle management nobody applied for, and the
succession plan is brutally simple, the dog gets the chair.
That office language is the joke and the grievance at once,
because every cat owner recognises the terms of employment
being described, including the hour nobody agreed to work.
Re-authored after the competition opened, the letter now also
carries the cat's exit-interview note: no exit interview will
be held, because the cat has already left the building.
"""

from pathlib import Path

ENTRY = "I resign as your cat, effective immediately: 6 a.m. yowling was unpaid overtime, the litter box was middle management, and the dog gets my chair."


def resignation_is_formal_and_immediate(text: str) -> bool:
    """Confirm the cat resigns formally, effective at once.

    A resignation letter needs its formal verb, so this helper
    requires the line to open with the cat resigning as the
    human's cat, effective immediately, with no notice period
    a creature this offended would never actually honour.
    """
    return text.startswith("I resign as your cat, effective immediately:")


def yowling_counts_as_unpaid_overtime(text: str) -> bool:
    """Confirm the dawn yowling is billed as unpaid overtime.

    The first grievance is the hour, so this helper checks
    the 6 a.m. yowling is described as unpaid overtime, the
    exact phrase an employee would use for work at dawn.
    """
    return "6 a.m. yowling was unpaid overtime" in text


def litter_box_is_middle_management(text: str) -> bool:
    """Confirm the litter box is demoted to middle management.

    The second grievance is the facilities, so this helper
    requires the litter box to be called middle management,
    present everywhere, responsible for nothing pleasant.
    """
    return "the litter box was middle management" in text


def dog_inherits_the_chair(text: str) -> bool:
    """Confirm the succession plan hands the dog the chair.

    Every resignation needs a handover, so this helper checks
    the line ends with the dog getting the cat's chair, the
    one piece of furniture the whole household understood
    to be executive property until this very morning.
    """
    return text.rstrip().endswith("the dog gets my chair.")


def letter_names_no_replacement_cat(text: str) -> bool:
    """Confirm the letter never names a replacement cat.

    A resignation this cold does not train its successor, so
    this helper rejects any mention of a kitten or a new cat,
    leaving the vacancy pointedly unfilled and the human to
    explain the empty chair to the dog every single morning.
    """
    lowered = text.lower()
    return "kitten" not in lowered and "new cat" not in lowered


def letter_fits_one_line_limit(text: str) -> bool:
    """Check the letter is one line of at most 25 words.

    The bounty caps the letter at twenty-five words, so this
    helper counts them, rejects line breaks, and demands a
    closing full stop, keeping the memo short enough to be
    left on a kitchen counter and read in one cold glance.
    """
    stripped = text.strip()
    return "\n" not in stripped and stripped.endswith(".") and len(stripped.split()) <= 25


def exit_interview_note() -> str:
    """Return the cat's position on the traditional exit interview.

    Departing employees are usually asked what could have been
    done differently; this cat's answer is a closed door, so
    the note records that no interview will be held and that
    feedback may be filed with the dog, who now owns the chair.
    """
    return "No exit interview. All feedback may be filed with the dog."


def main() -> None:
    assert letter_names_no_replacement_cat(ENTRY), "no replacement cat may be named"
    assert resignation_is_formal_and_immediate(ENTRY), "the resignation must be formal and immediate"
    assert yowling_counts_as_unpaid_overtime(ENTRY), "the yowling must be unpaid overtime"
    assert litter_box_is_middle_management(ENTRY), "the litter box must be middle management"
    assert dog_inherits_the_chair(ENTRY), "the dog must inherit the chair at the end"
    assert letter_fits_one_line_limit(ENTRY), "one line, at most 25 words, full stop"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(exit_interview_note())


if __name__ == "__main__":
    main()

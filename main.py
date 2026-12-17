"""A resignation letter from the household's smallest executive.

Cats do not quit loudly; they simply stop attending. This
program captures the formal version of that moment in one
line of at most twenty-five words, written as if the cat had
kept employment records all along. Dawn yowling is reclassified
as unpaid overtime, which reframes years of 6 a.m. noise as a
wage dispute. The litter box is described as middle management,
the layer of the household that is everywhere and accountable
for nothing pleasant. And the handover is the coldest clause
in the document: the chair, the recognised seat of power in
any home with a cat, passes to the dog. Office vocabulary is
what lets one short line carry grievance, comedy and a
succession plan at the same time without raising its voice.
"""

from pathlib import Path

ENTRY = "I resign as your cat, effective immediately: 6 a.m. yowling was unpaid overtime, the litter box was middle management, and the dog gets my chair."


def opens_as_resignation(text: str) -> bool:
    """Check the line opens with the formal act of resigning.

    Resignation letters are recognised by their first move,
    so the helper requires the cat to resign as the human's
    cat, effective immediately, before any grievance is aired.
    """
    return text.startswith("I resign as your cat, effective immediately:")


def dawn_shift_billed_as_overtime(text: str) -> bool:
    """Check the 6 a.m. yowling is presented as unpaid overtime.

    The hour is the scandal: nobody negotiated a dawn shift,
    so describing the yowling as overtime converts a noise
    complaint into a back-pay claim with whiskers.
    """
    return "6 a.m. yowling was unpaid overtime" in text


def facilities_named_middle_management(text: str) -> bool:
    """Check the litter box carries the middle management label.

    The joke needs the facilities complaint to sound like an
    organisational chart, so the helper requires the litter
    box to be called middle management in so many words.
    """
    return "the litter box was middle management" in text


def chair_passes_to_the_dog(text: str) -> bool:
    """Check the letter ends by handing the chair to the dog.

    A handover line is where resignations turn real, and
    giving the chair to the household rival is the feline
    equivalent of leaving your office plant to a competitor.
    """
    return text.rstrip().endswith("the dog gets my chair.")


def no_successor_announced(text: str) -> bool:
    """Check the letter pointedly refuses to name a replacement.

    Announcing a kitten would soften the blow, so the helper
    rejects any mention of a successor and leaves the post
    vacant, the bowl full, and the human slightly haunted.
    """
    lowered = text.lower()
    return "kitten" not in lowered and "new cat" not in lowered


def one_line_within_cap(text: str) -> bool:
    """Check a single line of at most twenty-five words, full stop.

    The memo has to fit on a note left beside the food bowl,
    so this helper counts the words, bans line breaks and
    demands the sentence end like a door closing.
    """
    cleaned = text.strip()
    return "\n" not in cleaned and cleaned.endswith(".") and len(cleaned.split()) <= 25


def hr_department_response() -> str:
    """Return the household HR department's entire response.

    There is no HR department, which is rather the point of
    the resignation; the response is therefore recorded as
    silence, a refilled bowl, and a chair nobody sits in.
    """
    return "HR responded with silence and a refilled bowl. The chair stays empty out of respect."


def main() -> None:
    assert opens_as_resignation(ENTRY), "the resignation must open the letter"
    assert dawn_shift_billed_as_overtime(ENTRY), "yowling must be unpaid overtime"
    assert facilities_named_middle_management(ENTRY), "litter box must be middle management"
    assert chair_passes_to_the_dog(ENTRY), "the dog must receive the chair"
    assert no_successor_announced(ENTRY), "no successor may be announced"
    assert one_line_within_cap(ENTRY), "one line, at most 25 words, full stop"
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(hr_department_response())


if __name__ == "__main__":
    main()

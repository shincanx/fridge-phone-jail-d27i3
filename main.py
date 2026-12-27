"""A fridge complains that its owner turned it into a phone prison.

The chosen angle is deliberately not about spoiled food, forgotten
leftovers, midnight snacking, or the owner staring inside hoping a meal
materialises. Those territories are crowded. Instead, the complaint grows
out of a very modern self-improvement ritual: locking a phone away to cure
doomscrolling. The fridge becomes the unlikely jailer, which gives the line
a fresh job description to complain about.

The joke is built in three beats. First, the owner locks his phone inside
the fridge with good intentions. Second, the cure backfires completely:
he now opens the fridge forty times a day, not for food, but simply to
visit the prisoner. Third, the fridge delivers its verdict on its new
career. It is no longer an appliance. It is a prison with visiting hours.

The final twist, that the inmate is winning, is what makes the complaint
feel human rather than merely clever. The owner has not beaten his habit
at all; he has only given it a colder address and a devoted visitor. The
fridge, meanwhile, has been promoted from keeping milk cold to running a
correctional facility, and it did not volunteer for either job.

Writing the line in the fridge's own exasperated voice keeps it to a
single sentence with a clear setup, an escalation, and a punchline that
lands on the last few words. The programme itself stays trivial on
purpose: it writes exactly one line, plus a trailing newline, into
entry.txt inside the directory named by MAKEFUN_OUTPUT_DIR, falling back
to the current directory when that variable is not set. Nothing else is
printed, imported beyond the standard library, or left behind.
"""

import os
from pathlib import Path

LINE = (
    "He locked his phone in me to cure his doomscrolling, so now he "
    "opens me forty times a day just to visit it — congratulations, "
    "I'm not a fridge anymore, I'm a prison with visiting hours, "
    "and the inmate is winning."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

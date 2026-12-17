"""Explain a modern job to grandma in one sentence.

Candidates drafted and weighed for clarity, laugh, and a kitchen-table
image grandma already knows:

1. Cloud engineer, attic version: storing a company's files in someone
   else's attic and sprinting over when the roof leaks. Clear, but the
   attic/cloud comparison is well worn.
2. Data analyst, grocery version: reading a million receipts so the boss
   learns from a spreadsheet what grandma spots on one grocery bill.
   Relatable and flattering, but the laugh is gentle.
3. Cybersecurity analyst, burglar version: locking computer doors because
   burglars now send polite emails instead of climbing through windows.
   Vivid, though the job title itself is a mouthful for grandma.
4. UX designer, help-desk version: moving app buttons so grandma can pay
   bills without phoning the family's unpaid help desk. Very relatable,
   but "UX" still needs the explanation to do all the work.
5. AI chatbot trainer, toddler version: raising a toddler who read the
   whole library yet invents things with total confidence. The job is
   named in plain words, the image is fresh, and anyone who has met a
   confident toddler (or a chatbot) gets the joke on one read.

Candidate 5 wins: one sentence, plain words, a laugh built in.
"""

# The winning line: job named up front, then the toddler metaphor.
LINE = (
    "Grandma, I train AI chatbots: it's raising a toddler who read "
    "the whole library yet invents bedtime stories with total confidence."
)

MAX_WORDS = 25
MAX_CHARS = 200


def validate(line: str) -> None:
    """Fail loudly if the line ever breaks the competition limits."""
    words = line.split()
    assert 1 <= len(words) <= MAX_WORDS, f"{len(words)} words, limit {MAX_WORDS}"
    assert 1 <= len(line) <= MAX_CHARS, f"{len(line)} chars, limit {MAX_CHARS}"
    assert line.endswith("."), "must be a finished sentence"
    assert line.count(".") == 1, "must be exactly one sentence"
    assert "\n" not in line, "must be a single line"


def main() -> None:
    """Write the one-liner to /output/entry.txt for the judge."""
    from pathlib import Path

    validate(LINE)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"({len(LINE.split())} words, {len(LINE)} characters)")


if __name__ == "__main__":
    main()

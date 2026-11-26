#!/usr/bin/env python3
"""The Absurd Clause Contest — make.fun entry.

Writes one absurd terms-of-service clause (a single sentence, at most
200 characters) to /output/entry.txt.
"""

CLAUSE = "The user acknowledges that the 'Skip' button is decorative and that consent, once given, is hereditary."


def main():
    # Enforce the competition gate ourselves: 1-200 chars, a single line,
    # not only whitespace — fail loudly instead of writing an invalid entry.
    line = CLAUSE.strip()
    assert 1 <= len(line) <= 200, f"clause is {len(line)} chars, must be 1-200"
    assert "\n" not in line, "clause must be a single line"
    # One sentence only: it must end with a period and contain no other
    # sentence-terminating period (the brief asks for a single sentence).
    assert line.endswith("."), "clause must end with a period"
    assert line[:-1].count(".") == 0, "clause must be exactly one sentence"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {len(line)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()

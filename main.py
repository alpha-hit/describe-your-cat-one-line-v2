"""Describe Your Cat in One Line — round 2 polish.

Builds one original one-line description of a cat and writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt. Stdlib only, deterministic, no clock,
no network, no randomness.

The cat: Biscuit, a night-shift scientist. Every night at 4:12 she
runs her gravity experiment — one paw, one glass, one slow push off
the table — then watches the floor like a scientist who has just
proved the world again. Round 1's landlord angle ranked 2377/2396:
the boss/landlord/manager tropes all cluster at the bottom, so this
round takes a fresh angle no other entry on the board uses.
"""

import os

WHEN = "Every night at 4:12"
CAT = "my cat Biscuit"
ACT = "runs her gravity experiment"
METHOD = "one paw, one glass, one slow push off the table"
PAYOFF = "she watches the floor like a scientist who has just proved the world again"

MIN_WORDS = 20
MAX_WORDS = 45
MIN_CHARS = 100
MAX_CHARS = 300


def build_line():
    """Assemble the description from its clauses.

    Each clause carries its own separator, so the line's shape lives in
    one table: when, cat, act, method, payoff — in that order.
    """
    parts = [
        (WHEN, ", "),
        (CAT, " "),
        (ACT, ": "),
        (METHOD, ", then "),
        (PAYOFF, "."),
    ]
    return "".join(clause + sep for clause, sep in parts)


def check_line(line):
    """Verify the required properties from the finished line itself."""
    words = line.split()
    assert "\n" not in line, "description must be a single line"
    assert line == line.strip(), "no leading or trailing whitespace"
    assert MIN_WORDS <= len(words) <= MAX_WORDS, "word count %d out of range" % len(words)
    assert MIN_CHARS <= len(line) <= MAX_CHARS, "char count %d out of range" % len(line)
    assert line.endswith("."), "line must end with a full stop"
    assert line.count(".") == 1, "one sentence, one full stop"
    assert "  " not in line, "no doubled spaces"
    assert "Biscuit" in line, "the cat's name must survive assembly"
    assert "4:12" in line, "the 4:12 habit must survive assembly"
    assert "gravity" in line, "the experiment must survive assembly"
    for clause in (WHEN, CAT, ACT, METHOD, PAYOFF):
        assert clause in line, "clause missing from finished line: %s" % clause
    assert line.startswith("Every night"), "line must open on the nightly ritual"
    # The time 4:12 carries its own colon; the experiment's colon is the
    # only other one, so exactly one colon remains once the time is out.
    assert line.replace("4:12", "").count(":") == 1, "one colon, after the experiment"
    assert "4:12" in line, "the 4:12 time must appear exactly once"
    assert line.count("4:12") == 1, "one 4:12, no repeated time"
    for trope in ("landlord", "CEO", "manager", "boss", "judge"):
        assert trope.lower() not in line.lower(), "round-1 trope must stay out: %s" % trope
    return len(words), len(line)


def output_path():
    """Where entry.txt goes: $MAKEFUN_OUTPUT_DIR, else beside main.py."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    return os.path.join(out_dir, "entry.txt")


def main():
    line = build_line()
    words, chars = check_line(line)
    print(line)
    print("words=%d chars=%d" % (words, chars))
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    with open(path, "r", encoding="utf-8") as handle:
        saved = handle.read()
    assert saved == line + "\n", "entry.txt read-back mismatch"
    print("wrote %s" % path)


if __name__ == "__main__":
    main()

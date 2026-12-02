"""Release Notes From Real Life -- make.fun entry (rank push rewrite).

Writes one changelog line to /output/entry.txt: a release note for an
everyday human habit, judged on wit, specificity and punch, with the
sharpest, most brutally honest line winning. A line plainly about the
habit beats one that drifts off it.

Gate: UTF-8 text of 1 to 160 characters, not only white space.
"""

# Candidates weighed on wit, specificity and punch. Each note names
# where the candidate wins or loses, so the final pick is the one
# whose last phrase re-reads the whole line.
CANDIDATES = [
    (
        "v1.4.0 - Fixed (BUG-88): opening the fridge a fourth time "
        "now reveals new food. Known issue: it does not. It never "
        "did.",
        "A hard final twist and flat, honest tone, but 'new food' "
        "is the only concrete detail. Beaten on specificity.",
    ),
    (
        "v2.0.1 - Fixed: saying 'one more episode' now means one. "
        "Known issue: autoplay has filed a formal objection.",
        "The personified autoplay is witty, but the line admires "
        "its own joke instead of reporting a damning fact. Beaten "
        "on brutal honesty.",
    ),
    (
        "v3.0.2 - Fixed: 'just resting my eyes' no longer triggers "
        "a three-hour nap. Known issue: still triggers it when the "
        "couch is involved.",
        "Concrete, but the couch payoff walks ground the previous "
        "entry already covered. Beaten on freshness.",
    ),
    (
        "v5.1.3 - Fixed (BUG-404): 'I'll remember this' now saves "
        "the thought. Known issue: the thought was 'buy milk'. "
        "Milk not purchased.",
        "Specific, but the joke takes two steps after the fix and "
        "the punch diffuses. Beaten on punch.",
    ),
    (
        "v1.0.9 - Fixed: snooze now snoozes once. Known issue: "
        "user has set a second alarm labelled 'really get up'.",
        "Snooze is the field's most crowded habit; the line "
        "would be judged against a hundred of its cousins. "
        "Beaten on freshness.",
    ),
    (
        "v4.2.0 - Fixed (BUG-31): password reset no longer "
        "accepts the old password. Known issue: new password is "
        "the old password with a 2.",
        "Chosen. Wit: the fix is real and the known issue "
        "instantly defeats it. Specificity: a version, a bug id, "
        "and one exact digit. Punch: 'with a 2' is the final "
        "phrase and re-reads the whole line -- the reset "
        "changed nothing. Tone: flat release-note factual, "
        "unflattering, nothing explained after the punch.",
    ),
]

# The entry: the last candidate above, kept verbatim as one line.
ENTRY = (
    "v4.2.0 - Fixed (BUG-31): password reset no longer accepts "
    "the old password. Known issue: new password is the old "
    "password with a 2."
)

MIN_CHARS = 1
MAX_CHARS = 160


def validate_entry(text):
    """Hold the entry to the sealed gate.

    Raises ValueError with the reason when the text would fail, so a
    bad edit can never silently ship an invalid entry.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry is only white space")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, gate allows "
            f"{MIN_CHARS} to {MAX_CHARS}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def output_path():
    """Where the harness reads the entry from.

    The grader mounts /output; MAKEFUN_OUTPUT_DIR lets a local run
    write the same file somewhere harmless for verification.
    """
    import os

    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def main():
    import os

    text = validate_entry(ENTRY)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    # Byte-exact: the entry and nothing else, no trailing newline, so
    # the judged text is exactly the line above.
    with open(path, "wb") as handle:
        handle.write(text.encode("utf-8"))
    print(f"wrote {len(text)} characters to {path}")


if __name__ == "__main__":
    main()

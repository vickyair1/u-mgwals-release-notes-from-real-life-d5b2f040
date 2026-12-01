"""Release Notes From Real Life - make.fun entry program.

Writes one brutally honest changelog line to /output/entry.txt.
The line is assembled from its changelog parts: a version header,
a fix clause, and a known-issue clause that admits the real behavior.
"""

import os

VERSION = "v2.7.1"
BUG_ID = "BUG-207"

# The claimed fix: the departure text is gated on actual departure prep.
FIX_CLAUSE = f"Fixed ({BUG_ID}): 'on my way' now sends only after shoes are on."

# The honest part: the fix shipped, the behavior did not change.
KNOWN_ISSUE_CLAUSE = "Known issue: user still on couch, one sock missing."

ENTRY = f"{VERSION} - {FIX_CLAUSE} {KNOWN_ISSUE_CLAUSE}"

# Gate: /output/entry.txt must be UTF-8 text of 1 to 160 characters.
assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} characters, gate is 1-160"
assert ENTRY.strip(), "entry must not be only white space"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    # Write the line exactly as judged: no trailing newline, so the
    # file's character count is the line's character count.
    with open(entry_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

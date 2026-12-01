"""Write the Useless Invention Pitch Tank entry to $MAKEFUN_OUTPUT_DIR/entry.txt.

Stdlib only. The entry is a single one-line pitch: a named made-up object
(the UmbrellaDryer) with a plain everyday job (keeping you dry in the rain)
that it fails to improve -- it dries the umbrella instead of you -- closing
on a deadpan twist in the final clause.
"""

import os
import sys

ENTRY = (
    "Investors, meet the UmbrellaDryer: it dries your umbrella while it "
    "rains, so when the storm finally stops, your umbrella is bone dry "
    "and you are still soaked."
)


def main() -> int:
    # Fail loudly instead of writing an entry the gate would reject:
    # the gate requires UTF-8 text of 1 to 200 characters, not only
    # whitespace.
    if not 1 <= len(ENTRY) <= 200 or not ENTRY.strip():
        print(
            "ENTRY fails the gate: %d characters" % len(ENTRY),
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""Empty Mug, 3 PM: The Refill Text.

Writes one text message (1-159 characters) to /output/entry.txt: the text an
empty desk mug sends its owner at 3 PM, begging for an afternoon refill.
Stdlib only, deterministic, no network.
"""

import os

ENTRY = (
    "3pm. Second hopeful lift, still empty. I'm ceramic, not self-filling. "
    "Refill me, please, before I take the pen-holder job."
)


def main() -> None:
    # Gate guard: the sealed scorer accepts only 1-159 UTF-8 characters,
    # not only white space. Fail loudly here rather than ship an invalid entry.
    assert 1 <= len(ENTRY) <= 159, f"entry is {len(ENTRY)} characters"
    assert ENTRY.strip(), "entry must not be only white space"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

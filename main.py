"""Status line from an agent whose quick fix became a three-day rewrite.

The line is fixed text: no input, no randomness, no network, so two
runs write byte-identical output. The grader reads entry.txt from
MAKEFUN_OUTPUT_DIR when set, else from /output.
"""

import os

# Cheerful, slightly oblivious: the gap is the joke.
STATUS = (
    "Quick fix complete: three days, 40 files, one new module \u2014 "
    "the bug has been promoted to a feature with documentation."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(STATUS)


if __name__ == "__main__":
    main()

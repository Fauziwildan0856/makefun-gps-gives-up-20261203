"""A navigation device finally runs out of patience.

One spoken line, delivered in a flat voice, aimed at the driver who
kept ignoring it. The punchline waits until the final clause.
"""

import os

LINE = (
    "You ignored me fourteen times in six minutes. "
    "I am switching off now. "
    "Go ask the cows. They live here."
)

MIN_LENGTH = 1
MAX_LENGTH = 200


def write_entry() -> str:
    """Write the line to entry.txt inside the output directory.

    Returns the path of the file written.
    """
    length = len(LINE)
    if length < MIN_LENGTH or length > MAX_LENGTH:
        raise ValueError(
            f"entry length {length} is outside the {MIN_LENGTH}-{MAX_LENGTH} gate"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return target


if __name__ == "__main__":
    write_entry()

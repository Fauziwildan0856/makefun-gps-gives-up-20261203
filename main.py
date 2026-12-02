"""Where the GPS Finally Gives Up.

Writes the one line a navigation device says out loud at the moment it
gives up on its driver: flat, faintly passive-aggressive, and quietly
blaming the person holding it, with the joke landing in the last clause.
"""

import os

ENTRY = (
    "You ignored me fourteen times in six minutes. "
    "I am switching off now. "
    "Go ask the cows. They live here."
)


def main() -> None:
    # Guard the gate here so a too-long line fails loudly instead of
    # silently producing an entry the scorer would reject.
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError(f"entry is {len(ENTRY)} characters, gate needs 1-200")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

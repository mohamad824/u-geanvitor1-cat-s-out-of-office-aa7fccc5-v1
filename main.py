"""Cat's Out-of-Office entry: one auto-reply line, written by the cat."""

import os

LINE = (
    "My human's on vacation, so I'm covering his inbox the way I cover "
    "the litter box: briefly, judgmentally, then walking away like it "
    "never happened."
)


def write_to(target: str) -> None:
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


def main() -> None:
    try:
        write_to(os.path.join("/output", "entry.txt"))
    except OSError:
        local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        write_to(local)


if __name__ == "__main__":
    main()

"""A benched companion files her review of the hero who forgot her."""

import os

# The sting is the return visit: eighty hours of camp silence, and the
# first question is not how she has been, but what her quest drops.
# Two stars rather than one, because the camp at least had a fire, and
# she is saving the last star for the day he finally brings her along.
REVIEW = (
    "★★☆☆☆ Recruited me for my tragic backstory, left me in camp for "
    "80 hours, then came back only to ask whether my loyalty quest "
    "dropped loot."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    landing = os.path.join(output_dir, "entry.txt")
    with open(landing, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(REVIEW + "\n")


if __name__ == "__main__":
    main()

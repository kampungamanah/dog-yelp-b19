"""One household, reviewed from floor level by its four-legged tenant."""

import os

# Four stars, not five: the bathroom-door betrayal still stings.
REVIEW = (
    "★★★★☆ Walk at six sharp, vacuum monster Tuesdays, and he closes "
    "the bathroom door like I haven't guarded his poops for years; "
    "cheese tax late, but he cries into my neck, so I renew annually."
)


def main() -> None:
    target = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        os.makedirs("output", exist_ok=True)
        target = "output/entry.txt"
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(REVIEW + "\n")
    print(REVIEW)
    print(len(REVIEW), "characters")


if __name__ == "__main__":
    main()

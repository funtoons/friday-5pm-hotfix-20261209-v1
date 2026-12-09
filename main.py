"""Friday 5 PM Hotfix: one commit line naming the break and the fix."""

import os

LINE = "hotfix: stop double-charging cards; my 4:58 cleanup, reverted by 5:07"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

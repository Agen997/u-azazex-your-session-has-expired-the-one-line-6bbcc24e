"""Write the one-line session-expired notice to /output/entry.txt."""

import os

LINE = (
    "Session expired: the 47 unsaved fields you typed for an hour "
    "vanished on Submit. Please log in again to meet their "
    "replacements: all 47, blank."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

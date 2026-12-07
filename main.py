"""GPS arrival announcement for the make.fun Mini.

Final version: writes the one-line entry to /output/entry.txt.
The announcement declares arrival, then admits the house number
never resolved, so every driveway on the street becomes the door.
"""

import os

ENTRY = (
    "You have arrived at 42 Willowbend Drive. "
    "The house number failed to resolve, so every driveway here "
    "is now your front door — the neighbours charge rent."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

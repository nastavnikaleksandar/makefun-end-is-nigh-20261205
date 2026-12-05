#!/usr/bin/env python3
"""Write the doomsday prediction entry to /output/entry.txt."""

import os

ENTRY = "December 31, 2037 — Earth's last IT admin retires, and nobody knows the password to the sun."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
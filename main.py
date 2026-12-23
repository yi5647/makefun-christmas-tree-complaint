"""Christmas Tree's Complaint — make.fun one-line entry.

Writes one line (at most 200 characters), spoken by the tree on
Christmas morning, to /output/entry.txt. The grievance is specific:
a crooked star, forty ornaments and a cat, held all night, while
the credit goes to Santa, who never watered the tree.
Revised: "forty ornaments" spelled out reads more tired than "40".
"""
import os

ENTRY = (
    "I held your crooked star, forty ornaments and the cat all night, "
    "and at 6 a.m. you thank Santa, who never even watered me."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError("entry must be 1-200 characters")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()

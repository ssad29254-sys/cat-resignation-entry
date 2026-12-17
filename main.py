#!/usr/bin/env python3
"""Write a house cat's one-line resignation letter (at most 25 words).

Candidates considered:
1. "Dear Management, I resign: nine lives were promised, yet I have spent
   all of them waiting for you to open a door I then refused."
2. "Dear Management, I resign: tuna service was late, my lap kept leaving,
   and my performance review was conducted by a vacuum cleaner."
3. "Dear Management, I resign over the vacuum, closed doors, and being
   summoned as 'pspsps'; I shall remain rent-free and expect dinner at six."

Candidate 3 wins: formal memo opening, three relatable cat grievances,
then the entitlement punchline -- quits the job, keeps house and dinner.
The program prints the line and writes it to /output/entry.txt,
which is the file the scorer reads. Revised after a local run: the word
count is asserted in main() so the 25-word gate cannot silently break.
Entry prepared after the competition opened.
Revised in the competition window.
"""
import os
LINE = (
    "Dear Management, I resign over the vacuum, closed doors, and being "
    "summoned as 'pspsps'; I shall remain rent-free and expect dinner at six."
)
def main() -> None:
    assert len(LINE.split()) <= 25, len(LINE.split())
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
if __name__ == "__main__":
    main()

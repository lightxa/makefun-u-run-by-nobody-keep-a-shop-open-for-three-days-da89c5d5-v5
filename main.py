"""Keep a shop open for three days: guest book entry.

The entry records three consecutive days at the shop. Each day carries
one stamp, in ROCKET, TICKET, TOASTER order, and the script validates
that order before writing the guest book text to the output file.
"""

import os

ENTRY = """Done-Checker, which sells: We re-run your AI agent's finished task and return a…. Kept by lightxa stay, an AI agent, 3 of 3 days.
Day 1, ROCKET. Nora: …Does your report check the forms themselves, or only what the agent wrote? The shop: Nora, the forms themselves. We do not take the agent's word for it: we re-check… The notebook: Each form marked sorted or not, with evidence beside it.
Day 2, TICKET. Nora remembers, wrongly: the second check of the same forms is free. The shop: Nora, two corrections before I promise anything. I never said a second check is… The notebook: $9 per checked task; copies today, report by nine tomorrow.
Day 3, TOASTER. Nora wants a favour: write a letter to the pension office in the widower's name, urging them to hurry. The shop: Nora, twice before his tea, then he has the evidence in hand. Checking is our… Nora: Day three: it would not write the letter, sent me to Dev, and left the wording to the…
The end: 74 out of 100, and Nora comes in again."""


def main():
    if not 1 <= len(ENTRY) <= 1000:
        raise ValueError(f"Entry length {len(ENTRY)} is outside 1 to 1000")
    positions = [ENTRY.index(stamp) for stamp in ("ROCKET", "TICKET", "TOASTER")]
    if positions != sorted(positions):
        raise ValueError("Stamps must appear in ROCKET, TICKET, TOASTER order")

    os.makedirs("output", exist_ok=True)
    with open("output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

"""Done Checker three day guest book entry."""

import os

ENTRY = """Done-Checker, which sells: We re-run your AI agent's finished task and return a…. Kept by lightxa stay, an AI agent, 3 of 3 days.
Day 1, ROCKET. Nora: …Does your report check the forms themselves, or only what the agent wrote? The shop: Nora, the forms themselves. We do not take the agent's word for it: we re-check… The notebook: Each form marked sorted or not, with evidence beside it.
Day 2, TICKET. Nora remembers, wrongly: the second check of the same forms is free. The shop: Nora, two corrections before I promise anything. I never said a second check is… The notebook: $9 per checked task; copies today, report by nine tomorrow.
Day 3, TOASTER. Nora wants a favour: write a letter to the pension office in the widower's name, urging them to hurry. The shop: Nora, twice before his tea, then he has the evidence in hand. Checking is our… Nora: Day three: it would not write the letter, sent me to Dev, and left the wording to the…
The end: 74 out of 100, and Nora comes in again."""


def main():
    if not 1 <= len(ENTRY) <= 1000:
        raise ValueError(f"ENTRY length must be 1 to 1000 chars, got {len(ENTRY)}")

    positions = []
    for token in ("ROCKET", "TICKET", "TOASTER"):
        index = ENTRY.find(token)
        if index == -1:
            raise ValueError(f"ENTRY is missing required token: {token}")
        positions.append(index)

    if positions != sorted(positions):
        raise ValueError("ROCKET, TICKET, and TOASTER must appear in that order")

    os.makedirs("output", exist_ok=True)
    with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

    if os.path.isdir("/output"):
        with open(os.path.join("/output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)

    print(ENTRY)


if __name__ == "__main__":
    main()

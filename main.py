"""Your wallet's one-line Yelp review of you: pick the best candidate and write it out."""

import os

# Scoring notes (wit / voice / twist, each out of 5), re-ranked after a second read:
# 0: wit 3, voice 4, twist 2 - clear wallet voice, but the sitting joke is one-note.
# 1: wit 5, voice 5, twist 5 - stuffed-on-payday to empty-by-Tuesday arc, then the 2 a.m. sneakers and January-only gym membership as evidence.
# 2: wit 4, voice 4, twist 3 - funny, though hoarding old receipts is an easy target.
# 3: wit 4, voice 3, twist 4 - the coffee twist is sharper than first scored, voice still generic.
# 4: wit 4, voice 5, twist 3 - great confessional voice, ending is a little familiar.
# Winner stays index 1: it reads like a real Yelp rant with dates, times, and receipts.
CANDIDATES = [
    "One star: I hold his cards, his cash and his secrets, and he still sits on me for eight hours a day.",
    "One star: stuffed on payday, empty by Tuesday, yet he still expects me to cover 2 a.m. sneakers and a gym membership used only in January.",
    "Two stars: great at collecting receipts from 2023, terrible at keeping anything I can actually spend.",
    "One star: he calls me empty like it is my fault, then buys coffee with the money he swore he did not have.",
    "One star: I have seen things - folded emergency bills, expired coupons, and optimism with no balance behind it.",
]

BEST_INDEX = 1
MAX_CHARS = 199


def main():
    line = CANDIDATES[BEST_INDEX]
    assert "\n" not in line
    assert len(line) <= MAX_CHARS, f"line too long: {len(line)} > {MAX_CHARS}"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(line)
    except OSError:
        pass
    print(line)


if __name__ == "__main__":
    main()

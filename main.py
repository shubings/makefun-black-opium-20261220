"""DIY perfume recipe inspired by Black Opium's public notes (<=1000 chars).

Construction: a 10.0 g beginner batch whose grams sum exactly, weighted
toward the signature coffee-vanilla heart with jasmine and orange
blossom, pear and pink pepper on top, patchouli and cedar in the base.
Steps follow base-heart-top order, with two weeks' maceration plus a
curing week, and explicit patch-test safety for the irritant oils.
"""

import os

ENTRY = """Midnight Coffee-Flower (10 g batch, inspired-by, not affiliated)
Ingredients (fragrance oils/absolute blends, grams): vanilla 2.2, coffee 1.6, jasmine 1.2, orange blossom 1.0, pear 0.8, patchouli 0.6, cedarwood 0.5, pink pepper 0.3, perfumer's alcohol 1.8 (total 10.0 g).
Steps: 1) Weigh base first (vanilla, patchouli, cedar) into a clean glass vial. 2) Add heart (jasmine, orange blossom), then coffee. 3) Add top notes (pear, pink pepper) last; top up with alcohol. 4) Cap, shake gently 30 seconds.
Maceration: rest in a cool dark place 2 weeks, shaking every other day; then cure 1 more week before wearing. Strain only if cloudy.
Safety: patch-test a drop on inner elbow, wait 24h; stop if red/itchy. Keep away from eyes, flames, children; don't apply to broken skin. Pink pepper/coffee oils can irritate—dilute further if sensitive."""
LIMIT = 1000  # whole recipe text cap, asserted before writing


def main() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit {LIMIT}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    elif os.path.isdir("/output") and os.access("/output", os.W_OK):
        out_dir = "/output"
    else:
        out_dir = "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()

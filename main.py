import os

ENTRY = """Citrus-Cap Coco (inspired-by, 30ml spray)
You need: 30ml spray bottle, funnel, dropper, 26ml perfumer's alcohol, and craft-shop essential/fragrance oils below.
1. Base first, into the bottle: patchouli 5, vetiver 2, vanilla 4, white musk 6 drops. Swirl.
2. Heart: May rose 10, jasmine 6, lychee 6 drops. Swirl again.
3. Top: Sicilian orange 10, FCF bergamot 4 drops. Pour in the alcohol, cap, shake 20 seconds.
4. Rest 2 hours in a dark cupboard. Shake, then add my citrus cap: 4 more bergamot drops. This late sparkle keeps the opening bright, not buried under patchouli.
5. Spray a paper strip; wait 10 minutes. Citrus first, rose-jasmine-lychee next, warm patchouli-musk last. Too sharp? +2 vanilla. Too soft? +2 orange.
Patch-test first; keep away from flame. Ready to wear that evening.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

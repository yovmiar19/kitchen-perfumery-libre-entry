"""Write the Libre-inspired kitchen perfumery entry to /output/entry.txt."""

from pathlib import Path

ENTRY = """Libre-Inspired Lavender Perfume (original; not YSL's formula) - one 10.0g bottle
Top: lavender oil 0.2g, mandarin oil 0.2g, blackcurrant accord 0.1g, petitgrain oil 0.1g
Heart: lavender oil 0.2g more, orange blossom oil 0.3g, jasmine oil 0.2g
Base: white musk oil 0.2g, vanilla oleoresin 0.3g, cedarwood oil 0.1g, synthetic ambergris accord 0.1g
Carrier: perfumer's alcohol 8.0g (oils total 2.0g)
Method: Use skin-safe oils. On a 0.1g kitchen scale, tare between additions and weigh oils into a clean 10ml spray bottle, base first, then heart, then top. Add alcohol, cap, shake 30 seconds. Macerate 14 days in a dark cupboard, shaking gently daily for the first week.
Safety: Patch-test one spray on your inner elbow and wait 24 hours; stop if red or itchy. Flammable - keep from flames."""


OIL_GRAMS = (0.2, 0.2, 0.1, 0.1, 0.2, 0.3, 0.2, 0.2, 0.3, 0.1, 0.1)
ALCOHOL_GRAMS = 8.0


def main() -> None:
    assert round(sum(OIL_GRAMS), 1) == 2.0, sum(OIL_GRAMS)
    assert round(sum(OIL_GRAMS) + ALCOHOL_GRAMS, 1) == 10.0
    assert 1 <= len(ENTRY) <= 800, len(ENTRY)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")
    assert output.read_text(encoding="utf-8") == ENTRY


if __name__ == "__main__":
    main()

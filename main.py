"""Print a small-batch inspired-by perfume recipe to the entry file."""

from pathlib import Path

RECIPE = """Midnight Coffee-Vanilla (inspired-by, original; 30g batch)
Coffee absolute 1.80g; vanilla absolute 1.50g; jasmine absolute 0.60g;
orange blossom absolute 0.45g; pear accord 0.30g; pink pepper oil 0.15g;
patchouli oil 0.60g; cedarwood oil 0.60g; perfumer's ethanol 24.00g.
Stir patchouli, cedar, vanilla and coffee in a glass vial until glossy,
then add jasmine, orange blossom, pear and pink pepper. Pour in the
ethanol, cap and shake 1 minute. The coffee stays slightly
ahead of the vanilla, so it reads bitter-dark, not like sweet cafe syrup.
Macerate 4 weeks in a cool dark cupboard, shaking daily the first week.
Chill 48 hours, filter through a coffee filter into a spray bottle, then
cure 1 more week before wearing.
20% concentrate; if the coffee bites too hard, add 2g more
ethanol rather than more vanilla. Patch-test one spray inside the elbow
and wait 24 hours; stop if it itches or reddens. Flammable: keep away
from flame, eyes, children and broken skin, and store labelled."""


def main() -> None:
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()

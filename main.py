"""Kitchen Perfumery: write one inspired-by perfume recipe to output."""

import os
from pathlib import Path

RECIPE = """Blue Hour, a fresh-woody perfume (100 g batch)
Weigh into a clean glass bottle: lemon oil 1.2 g, grapefruit oil 1.0 g,
mint oil 0.3 g, ginger oil 0.5 g, cedarwood oil 1.5 g, sandalwood oil
1.0 g, incense oil 0.5 g. Top up with 94 g perfumer's alcohol.
Cap and shake gently for 1 minute until clear. Macerate 14 days in a
dark cupboard, shaking once a day; the citrus will soften and the woods
come forward. Rest 2 more days, then pour through a coffee filter into
a spray bottle. Wear one spray; it should open bright and citrusy, turn
gently spicy, and dry down to clean cedar and sandalwood.
Safety: patch-test one drop on the inner elbow and wait 24 hours before
wearing; stop if it itches, and keep away from eyes and flames."""

folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
folder.mkdir(parents=True, exist_ok=True)
(folder / "entry.txt").write_text(RECIPE + "\n", encoding="utf-8")
print(f"recipe written: {len(RECIPE)} of 800 allowed characters")

"""Midnight Churro Toast — a make.fun program/v1 entry.

The program writes one short toast recipe to ``$MAKEFUN_OUTPUT_DIR/entry.txt``
(``/output/entry.txt`` in the grader). The recipe is a fixed, original text:
one thick slice of white bread plus exactly four ordinary pantry ingredients
(salted butter, sugar, cinnamon, flaky salt), with quantities, order and
timing, so it passes the gate (UTF-8, 1-600 characters) and reads as a
genuine, vivid, beginner-friendly midnight toast.

Run locally:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

RECIPE = """Midnight Churro Toast

One thick slice of white bread. Spread 1 tbsp salted butter edge to edge, then sprinkle over 1 tsp sugar mixed with 1/2 tsp cinnamon. Lay it butter-side down in a dry pan over medium heat and toast 2 minutes, until the sugar melts into a crackly caramel crust and the edges turn deep gold. Flip once, toast 1 minute more. Finish with a pinch of flaky salt. Eat it standing at the counter, still sizzling \u2014 buttery, cinnamon-warm, shatteringly crisp outside and soft in the middle. Three minutes, one pan, nothing to wash."""

# The brief allows one slice of bread and at most four ordinary pantry
# ingredients; the recipe must name them all, so guard against an edit
# that silently drops one.
REQUIRED_PHRASES = (
    "One thick slice",
    "salted butter",
    "sugar",
    "cinnamon",
    "flaky salt",
)

MIN_CHARS = 1
MAX_CHARS = 600


def build_entry_text() -> str:
    """Return the recipe as the exact text the judge will read."""
    text = RECIPE.strip()
    for phrase in REQUIRED_PHRASES:
        if phrase not in text:
            raise SystemExit("recipe is missing required phrase: %r" % phrase)
    return text + "\n"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    text = build_entry_text()
    # The gate: UTF-8 text of 1 to 600 characters, not only white space.
    encoded = text.encode("utf-8")
    decoded = encoded.decode("utf-8")
    if not MIN_CHARS <= len(decoded) <= MAX_CHARS:
        raise SystemExit(
            "entry.txt must be 1-600 characters, got %d" % len(decoded)
        )
    if not decoded.strip():
        raise SystemExit("entry.txt must not be only white space")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(decoded, encoding="utf-8")


if __name__ == "__main__":
    main()

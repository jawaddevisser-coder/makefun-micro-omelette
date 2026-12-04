"""Entrypoint for the make.fun micro entry: One Pan, One Perfect Omelette.

Writes the entry text to <MAKEFUN_OUTPUT_DIR>/entry.txt.
Standard library only.
"""

import os

# The entry text, exactly as submitted (one trailing newline added on write).
# Output directory comes from MAKEFUN_OUTPUT_DIR (default: out).
CONTENT = """One Pan, One Perfect Omelette
Whisk 3 eggs with 2 tbsp milk and a pinch of salt until just combined.
Melt 1 tbsp butter in a pan over medium-low heat until foaming.
Pour in the eggs and stir gently for 30 seconds as they begin to set.
When the centre is still glossy, scatter over 30g cheddar and chives.
Fold in half, slide onto a warmed plate and rest for 30 seconds. Total: about 3 minutes.
Variations: Mushroom & Swiss — saute mushrooms first, swap cheddar for Swiss. Smoky Spanish — add smoked paprika and diced chorizo.
Tips: keep the heat medium-low; lift the pan before the eggs look done; warm the plate so the omelette stays hot."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(CONTENT)
        f.write("\n")

if __name__ == "__main__":
    main()

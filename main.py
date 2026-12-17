"""Write one cold brew concentrate recipe to entry.txt."""

import os
import sys
from pathlib import Path

RECIPE = (
    "Jar: 100g coarse coffee (sea-salt size) + 600g cold filtered water (1:6). "
    "Stir once, cover, fridge 16h. Paper-filter; never squeeze grounds. "
    "Serve 1 part:1.5 water over ice."
)


def output_dir():
    if len(sys.argv) > 1 and sys.argv[1]:
        return Path(sys.argv[1])
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir)
    return Path("/output")


REQUIRED = (
    "100g",
    "600g",
    "sea-salt size",
    "fridge 16h",
    "1 part:1.5 water",
    "never squeeze grounds",
)


def check_recipe(text):
    if not 1 <= len(text) <= 180:
        raise ValueError(f"recipe length {len(text)} outside 1-180")
    if not text.strip():
        raise ValueError("recipe is only whitespace")
    missing = [part for part in REQUIRED if part not in text]
    if missing:
        raise ValueError(f"recipe missing required parts: {missing}")
    text.encode("utf-8")


def main():
    check_recipe(RECIPE)
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(RECIPE, encoding="utf-8")
    written = target.read_bytes()
    if written != RECIPE.encode("utf-8"):
        raise ValueError("read-back bytes differ from recipe")
    check_recipe(written.decode("utf-8"))


if __name__ == "__main__":
    main()

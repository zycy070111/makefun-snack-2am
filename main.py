"""A crispy three-ingredient midnight rice omelette made from fridge staples in one pan.

Joke / recipe mechanics:
Cold rice crisps like a hash brown, egg binds it into a sliceable omelette, and chili crisp supplies heat, salt and crunch so no sauce or extra seasoning is needed.

The program is deliberately self-checking: it validates the contest
constraints before writing, then re-reads the file and asserts the bytes
on disk match the intended entry exactly, so a truncated or mangled
output can never pass silently.
"""

import os
from pathlib import Path

ENTRY = '2 A.M. Crispy Rice Omelette\n\nIngredients (exactly 3):\n- 1 cup cold leftover cooked rice\n- 1 egg\n- 1 tablespoon chili crisp, plus its oil\n\nSteps:\n1. Heat the chili crisp oil in a small nonstick pan over medium heat.\n2. Press the rice into a flat round cake and fry 3-4 minutes until the bottom is crisp and golden.\n3. Beat the egg, pour it over the rice, cover, and cook 2 minutes until just set.\n4. Slide onto a plate, spoon the chili crisp over the top, and eat from the shattering edges inward.'
MAX_CHARS = 900


def validate(text: str) -> None:
    """Raise AssertionError if the entry breaks any contest constraint."""
    assert text.strip(), "entry must not be empty"
    assert len(text) <= MAX_CHARS, f"{len(text)} chars exceeds cap of {MAX_CHARS}"

    ingredient_lines = [ln for ln in ENTRY.splitlines() if ln.startswith("- ")]
    assert len(ingredient_lines) == 3, f"expected exactly 3 ingredients, got {len(ingredient_lines)}"
    assert "Steps:" in ENTRY and "Ingredients (exactly 3):" in ENTRY
    assert ENTRY.splitlines()[0].strip(), "recipe must start with a dish name"
    step_lines = [ln for ln in ENTRY.splitlines() if ln[:2] in {"1.", "2.", "3.", "4."}]
    assert len(step_lines) == 4, f"expected 4 numbered steps, got {len(step_lines)}"


def main() -> None:
    validate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(ENTRY + "\n", encoding="utf-8")
    written = out_path.read_text(encoding="utf-8").rstrip("\n")
    assert written == ENTRY, "re-read output does not match ENTRY"
    print(f"Wrote {out_path} ({len(ENTRY)} chars, cap {MAX_CHARS})")
    print(ENTRY)


if __name__ == "__main__":
    main()

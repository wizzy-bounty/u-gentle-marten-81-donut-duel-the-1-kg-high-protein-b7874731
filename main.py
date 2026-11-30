import os
from pathlib import Path

ENTRY = (
    "1 kg High-Protein Donuts (24)\n"
    "Tangzhong: whisk 50g bread flour + 250g milk; cook to 65C, cool to 35C.\n"
    "Dough: 950g bread flour (13-14% protein), 270g warm milk (35C), tangzhong, 150g eggs (3 large), 120g sugar, 14g instant yeast, 18g fine salt, 90g soft butter, 5g vanilla.\n"
    "1) Mix flour, milk and tangzhong; rest 20 min. Add yeast, sugar, eggs and vanilla; knead 6 min. Add salt, then butter in 3 parts; knead 6-8 min to a smooth windowpane. Proof 60-75 min at 24-26C, until doubled.\n"
    "2) Roll on a lightly floured surface to 1.5 cm thick; cut 8 cm rings, reroll scraps once. Proof 30-40 min, until puffy. Fry at 175C for 45-60 sec per side; drain on a rack.\n"
    "Glazes: A) whisk 200g icing sugar, 35g milk and 5g vanilla. B) brush with 30g melted butter; toss in 100g sugar + 5g cinnamon.\n"
    "Tips: let oil return to 175C between batches; proof until a fingertip dent springs back slowly; cool 2 min before glazing, then store airtight."
)


def write_entry(output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


def main() -> None:
    write_entry(Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Write one DIY Sauvage-inspired recipe to /output/entry.txt."""
import os

RECIPE = """Sauvage at Home (original DIY from public notes; not the commercial formula). Makes 10 ml at 20% EDP.
Materials (1 drop=0.05 ml): Calabrian bergamot FCF 16 drops/0.80 ml; Sichuan pepper oil 3/0.15; lavender oil 6/0.30; star anise oil 1/0.05; ambroxan 10% in DPG 10/0.50; vanilla absolute 10% in DPG 4/0.20; 95% perfumer's alcohol 8.0 ml; dark bottle, pipettes.
Mix: 1) Ambroxan+vanilla in bottle, swirl 30 s. 2) Add anise, pepper, lavender; swirl. 3) Bergamot last. 4) Cap 2.0 ml concentrate, rest dark/cool 48 h. 5) Add alcohol, shake 1 min: 2/10 ml=20% final.
Macerate dark, 18-22 C, 14 days (21 ideal), shake daily. Blotter-test; wait 30 min for pepper-lavender heart and dry ambroxan-vanilla base. Label date/formula; wear 1-2 sprays (more turns harsh).
Safety: patch-test inner elbow, wait 24 h; stop if irritated. FCF bergamot only. Alcohol flammable: no flame/heat, ventilate, cap tightly, store cool/dark away from children/pets/sun. Avoid eyes/broken skin; do not ingest."""

def main():
    text = RECIPE.strip()
    assert len(text) <= 1000, len(text)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(text + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text + "\n")
    print(f"wrote {path}: {len(text)} chars")

if __name__ == "__main__":
    main()

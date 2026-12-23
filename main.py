"""Write a concise Santal 33-inspired DIY perfume formula."""

from pathlib import Path

ENTRY = """Santal 33-inspired EDP (10 g concentrate)
Top 1.20 g: bergamot FCF 0.55, cardamom EO 0.35, violet-leaf absolute 10% in DPG 0.30.
Heart 2.30 g: Hedione 0.80, alpha-ionone 0.70, methyl ionone gamma 0.50, linalool 0.30.
Base 6.50 g: sandalwood (S. spicatum) EO 2.60, Iso E Super 1.20, Atlas cedarwood 0.90, ethylene brassylate 0.60, ambroxan 10% 0.60, Javanol 0.40, isobutyl quinoline 1% (leather) 0.20.
Method: on a 0.01 g scale, weigh base, heart, then top into amber glass; swirl, cap, rest 48 h. Dilute 18%: 1.80 g concentrate + 8.20 g perfumer's alcohol. Macerate cool/dark 3-4 weeks, shake weekly; chill, paper-filter only if hazy, rest 48 h. Creamy sandalwood leads; cardamom/violet lift, iris softens, cedar/leather/ambrox give dry smoky depth.
Safety: gloves/ventilation; check supplier/IFRA leave-on limits (pre-dilutions counted above); patch-test inside elbow 24-48 h, stop if irritated; avoid eyes/broken skin. Flammable: label/date, keep from heat/children.
"""


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

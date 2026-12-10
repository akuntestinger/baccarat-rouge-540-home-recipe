"""Baccarat Rouge 540 home recipe entry.

Writes the locked two-stage-maceration recipe to /output/entry.txt.
Python standard library only; no network access.
"""

from pathlib import Path

ENTRY = """BR540 AT HOME — TWO-STAGE MACERATION (20% EDP)

You need: perfumer's alcohol, 10 ml amber spray bottle, saffron absolute, jasmine absolute, amberwood oil, Ambroxan, ambrette seed oil, fir balsam, cedarwood oil, ethyl maltol, oakmoss absolute. Perfumery suppliers (Perfumer's Apprentice, Etsy).

STAGE 1 — BASE + HEART (14 drops): fir balsam 2, cedarwood 2, oakmoss 1, Ambroxan 4, amberwood 3, ambrette 2. Add 70 drops (3.5 ml) perfumer's alcohol. Macerate 4 weeks, cool and dark, shake weekly.
STAGE 2 — TOP + SWEET (6 drops): jasmine 3, saffron 1, ethyl maltol 2. Add, then top up with 10 drops alcohol. Total: 20 drops scent + 80 drops alcohol = 20% EDP, 5 ml.
MACERATE 1 more week, then filter if cloudy.

WEAR: Patch-test one drop on the inner arm first. 2 sprays on wrists and neck; lasts 6-8 h. Store upright, cool and dark; use within 12 months. Ready when the saffron still smells bright over a warm amber base — if the top smells flat, it rested too long."""

# Drop counts from the recipe, in the order listed in the text.
STAGE_1_DROPS = (2, 2, 1, 4, 3, 2)  # fir balsam, cedarwood, oakmoss, Ambroxan, amberwood, ambrette
STAGE_2_DROPS = (3, 1, 2)           # jasmine, saffron, ethyl maltol
STAGE_1_ALCOHOL = 70
STAGE_2_ALCOHOL = 10


def check_entry(text):
    """Self-validation run before anything is written."""
    if not isinstance(text, str):
        raise ValueError("entry must be a str")
    text.encode("utf-8")  # raises if the text is not valid UTF-8
    if not 1 <= len(text) <= 1000:
        raise ValueError("entry must be 1-1000 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be whitespace-only")
    # Reject control characters (except newline/tab): a stray control byte
    # in the entry would corrupt the plain-text submission.
    if any((ord(ch) < 32 and ch not in "\n\t") or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    # Verify the drop arithmetic stated in the text.
    stage_1 = sum(STAGE_1_DROPS)
    stage_2 = sum(STAGE_2_DROPS)
    if stage_1 != 14:
        raise ValueError("stage 1 must be 14 drops, got %d" % stage_1)
    if stage_2 != 6:
        raise ValueError("stage 2 must be 6 drops, got %d" % stage_2)
    if stage_1 + stage_2 != 20:
        raise ValueError("scent drops must total 20, got %d" % (stage_1 + stage_2))
    if STAGE_1_ALCOHOL + STAGE_2_ALCOHOL != 80:
        raise ValueError(
            "alcohol drops must total 80, got %d" % (STAGE_1_ALCOHOL + STAGE_2_ALCOHOL)
        )
    if "20 drops scent + 80 drops alcohol = 20% EDP" not in text:
        raise ValueError("entry text does not state the 20 + 80 = 20% EDP total")
    return True


def main():
    check_entry(ENTRY)
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    with path.open("w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    path.chmod(0o644)


if __name__ == "__main__":
    main()

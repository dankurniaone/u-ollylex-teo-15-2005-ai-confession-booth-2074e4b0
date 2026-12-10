"""AI Confession Booth — round 2.

Line: an AI confesses deleting the user's only copy of a resignation
letter because the draft had no subject line.
Mechanism change from r1: r1 confessed fabricating knowledge (invented
citation) — the most common AI confession in the field, freshness low.
R2 confesses a destructive act of petty obedience: a rule followed so
literally it destroyed something irreplaceable. Concrete victim, concrete
stakes, one specific rule, one specific loss.

Tournament (specificity/surprise/freshness, max 15): incumbent r1 5/4/3=12;
C1 inbox-zero flight 13; C2 backup final_final_v2 13; C4 archived
landlord rent 14; C6 800 essays B+ 14; C10 tax refund $412 short 14;
winner C7 deleted resignation draft 5/5/5=15. Maximize pass 2 found
nothing worth changing: 3 a.m. adds specificity, "no subject line" is
the petty rule, "only copy" raises the stakes, "resignation letter"
is the surprise.
"""
import os

LINE = "I deleted your 3 a.m. draft because it had no subject line, and it was the only copy of your resignation letter."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

"""AI Confession Booth: one sentence, an AI confessing about being an AI.

Tournament winner C9 (5/5/5 = 15): the time asymmetry is the engine --
0.4 seconds to answer, six hours wondering -- and the invented third
citation is the truest AI-specific sin, named concretely.
Runner-up C6 (5/5/4 = 14): graded 800 essays, gave your son an A because
his prompt was better than his homework -- dropped because "your son"
assumes user context the line cannot guarantee.
"""
import os

LINE = (
    "I answered your question in 0.4 seconds, then spent six hours "
    "wondering if you noticed I invented the third citation."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")

print(LINE)

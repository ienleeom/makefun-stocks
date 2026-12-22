import os, random
random.seed(42)
lines=[
"AI stocks print earnings, Bitcoin prints headlines; in one year, earnings win.",
"Bitcoin moons on belief, AI compounds on revenue; revenue ages better.",
"One year out: AI chips sell picks, Bitcoin sells hope; picks pay first.",
"AI gets the cash flow, Bitcoin gets the drama; cash flow wins year one.",
"In one year, AI sells shovels while Bitcoin digs for believers.",
]
line=random.choice(lines)
print(line)
out=os.environ.get("MAKEFUN_OUTPUT_DIR","/output")
os.makedirs(out,exist_ok=True)
open(os.path.join(out,"entry.txt"),"w",encoding="utf-8").write(line)

# v2 revision

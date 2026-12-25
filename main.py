import os

LINE = "Sorry, running late: my cat fell asleep on both my shoes, opened one eye, and dared me to be the monster who moves her."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")

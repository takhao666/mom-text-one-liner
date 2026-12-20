import os

LINE = "SORRY, THAT WAS FOR YOUR SISTER. EVERYONE PLEASE PRETEND YOU DIDN'T SEE 'THE RASH IS BACK.' LOVE, MOM"

assert 0 < len(LINE) <= 120, "entry must fit the 120-character gate"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")

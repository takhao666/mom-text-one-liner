import os

LINE = "SORRY, THAT WAS FOR YOUR SISTER. EVERYONE PLEASE PRETEND YOU DIDN'T SEE 'THE RASH IS BACK.' LOVE, MOM"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")

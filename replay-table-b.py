# Replay of the 2024 -> 2023 carry (Table B, f2023.html second table), read-only.
# Left cell = 2023 credit items; right cell = 2024 week completed. Run: python3 -I replay-table-b.py
ROWS = [  # (2024 completed, 2023 credit items)
    ("Problem Set 0 (Scratch)", ["PS0"]),
    ("Week 1", ["PS1", "Lab1?"]),        # table lists only Mario / Cash-Credit; Lab 1 Population is not named
    ("Week 2", ["PS2", "Lab2"]),         # Scrabble, Readability, Caesar
    ("Week 3", ["PS3", "Lab3"]),         # Sort, Plurality, Tideman
    ("Week 4", ["PS4", "Lab4"]),         # Volume, Filter, Recover
    ("Week 5", ["PS5", "Lab5"]),         # Inheritance, Speller
    ("Week 6", ["PS6", "Lab6?"]),        # Python items, DNA; World Cup (Lab 6) not named
    ("Week 7", ["PS7", "Lab7"]),         # Songs, Fiftyville
    ("Week 8", ["PS8", "Lab8"]),         # Trivia, Homepage
    ("Week 9", ["PS9", "Lab9"]),         # Birthdays, Finance
    ("Final Project", ["FinalProject"]),
]
required = {f"PS{i}" for i in range(10)} | {f"Lab{i}" for i in range(1, 10)} | {"FinalProject"}
named = {c for _, cs in ROWS for c in cs if not c.endswith("?")}
missing = sorted(required - named, key=lambda s: (s[:2], int(''.join(ch for ch in s if ch.isdigit()) or 0)))
print("2023 items not credited by any 2024 row:", missing)
print("Unnamed by the table (not a credit path):", sorted(c for _, cs in ROWS for c in cs if c.endswith('?')))

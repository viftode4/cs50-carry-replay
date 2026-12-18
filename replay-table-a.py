# Replay of the 2022 -> 2023 carry (Table A, f2022.html rows 1-11), read-only.
# Left cell = 2022 items; right cell = 2023 credit. Run: python3 -I replay-table-a.py
ROWS = [  # (2022 completed item, 2023 credit)
    ("Scratch (PS0)", ["PS0"]),
    ("PS1 (Mario, Cash/Credit)", ["PS1", "Lab1"]),
    ("PS2 + Lab 2", ["PS2", "Lab2"]),
    ("PS3 + Lab 3", ["PS3", "Lab3"]),
    ("PS4 + Lab 4", ["PS4", "Lab4"]),
    ("PS5 + Lab 5", ["PS5", "Lab5"]),
    ("PS6 + Lab 6", ["PS6", "Lab6"]),
    ("PS7 + Lab 7", ["PS7", "Lab7"]),
    ("PS8 + Lab 8", ["PS8", "Lab8"]),
    ("PS9 + Lab 9", ["PS9", "Lab9"]),
    ("Final Project", ["FinalProject"]),
]
# 2022 had labs 2-9 (lab 1 URL 404 on 2022/labs/1), so Lab1 has no 2022 source.
credit_2023 = [c for _, cs in ROWS for c in cs]
assert len(credit_2023) == len(set(credit_2023)), "a 2023 item credited twice"
expected = {f"PS{i}" for i in range(10)} | {f"Lab{i}" for i in range(1, 10)} | {"FinalProject"}
assert set(credit_2023) == expected, set(credit_2023) ^ expected
print("2022 completer keeps 2023 credit for", len(set(credit_2023)), "items; none doubled, none lost.")
print("Lab6 (2022 World Cup) -> Lab6 (2023 World Cup):", "Lab6" in credit_2023)
print("Lab1 in 2023 is credited only via 2022 PS1 (no 2022 lab 1).")

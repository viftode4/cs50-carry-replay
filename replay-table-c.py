# Replay of the 2024 FAQ mapping table (2024 -> 2025 resume), read-only.
# Source: f2024 page, "Completed in 2024 | Resume your studies with" table (typed in from the pinned page).
# Reading stated exactly: the 2024 page names only PS0-PS9 and Final Project, no more.
# The 2025 page states a year-level rule (work submitted in 2025 carries; earlier does not) and names no items.
# Run: python3 -I replay-table-c.py
ROWS = [  # (2024 completed, 2025 resume point)
    ("No Problem Sets", "Week 0"),
    ("Problem Set 0", "Week 1"),
    ("Problem Sets 0 - 1", "Week 2"),
    ("Problem Sets 0 - 2", "Week 3"),
    ("Problem Sets 0 - 3", "Week 4"),
    ("Problem Sets 0 - 4", "Week 5"),
    ("Problem Sets 0 - 5", "Week 6"),
    ("Problem Sets 0 - 6", "Week 7"),
    ("Problem Sets 0 - 7", "Week 8"),
    ("Problem Sets 0 - 8", "Week 9"),
    ("Problem Sets 0 - 9", "Week 10 and the Final Project"),
]
named_items = {f"PS{i}" for i in range(10)} | {"FinalProject"}  # what the 2024 page names
credited = {f"PS{i}" for i in range(10)}  # items the 2024 completed cells list
missing = sorted(named_items - credited)
print("2024 page names items:", sorted(named_items))
print("Named items not credited by any 2024 row:", missing)

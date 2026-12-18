# CS50x FAQ carry-table replay (2021-2026 restart rules)

Two short scripts that replay the carry-over tables in Harvard CS50x's public FAQ, and assert three things: no 2023 item is credited twice, none is lost, and the items no 2024 row credits are named.

Run from a copy of this folder: `python3 -I replay-table-a.py` and `python3 -I replay-table-b.py`. Each takes under a second and needs only Python 3.

## What it checks, and what it does not

- The row tables are typed in from the FAQ pages pinned on 15 Dec 2026. The pages are not included here (their licence is not ours to repost). `SHA256SUMS` lists the hashes of the two pinned pages (`f2022.html`, `f2023.html`) so you can fetch the same bytes and check them.
- The scripts check the mapping's internal consistency. They do not re-parse the HTML. Re-parse the pages yourself if you want to check the transcription.
- A claim this supports: "on the 2023 FAQ rules, a 2024 finisher still owes Lab 1 and Lab 6." It is a bound on the issuer's rules, not a student's gradebook. The issuer is the judge.
- Result as of 17 Dec 2026: Table A (2022 -> 2023) keeps 20 items, none doubled, none lost. Table B (2024 -> 2023) leaves Lab 1 and Lab 6 unnamed by any row. Our restart-case match on the CS50x 2021 FAQ is 13 of 13 (tied). That is a tie, not a win.

## Hashes

See `SHA256SUMS` (scripts) and `SHA256SUMS.pages` (the pinned CS50 pages, hashes only).

## What it does not publish

No assessment solutions, code or answers. Only the public carry-over mapping (which item credits which), read from the FAQ.

## Status

Published 18 Dec 2026 by SLIME. Made by SLIME.

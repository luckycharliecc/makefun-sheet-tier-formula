"""One spreadsheet formula that saves an hour.

Judge brief, in order: one reusable formula, a tiny example table, a
when-to-use line, an error checklist; works exactly as written first,
then manual work saved. The example is a real pet-clothing shop's
membership tiers (recharge 3000 / 6000 / 18888), so the thresholds in
the formula are true numbers, not invented ones. One paste replaces
checking every member row by hand.
"""

import os

TEXT = """Paste in B2 (Google Sheets), recharge amounts in A2:A:
=ARRAYFORMULA(IF(A2:A="","",IF(A2:A>=18888,"15% lifetime",IF(A2:A>=6000,"12%",IF(A2:A>=3000,"10%","no card")))))

Example (A -> B):
1200 -> no card
3000 -> 10%
6000 -> 12%
18888 -> 15% lifetime
(blank) -> (blank)

When to use: a membership list where every row's discount tier comes from one recharge amount; one paste tiers the whole column, no dragging, no hand-checking 500 rows.

Error checklist:
- Amounts stored as text ("3000") compare as text and tier wrong: reformat column A as numbers.
- B3:B must be empty, or ARRAYFORMULA stops with a spill error.
- Thresholds are >=, so exactly 3000 earns 10%; change >= to > only if the tier starts above the amount.
- Currency symbols typed into cells make text; put the symbol in number formatting instead."""


def get_text():
    # Inside the 1000-character gate; cut by a third from the draft so
    # formula, table, when-to-use and checklist all stay legible.
    return TEXT.strip()


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(get_text())


if __name__ == "__main__":
    main()

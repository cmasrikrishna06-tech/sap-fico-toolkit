#!/usr/bin/env python3
"""Check that every journal document in a CSV file balances (debits = credits)."""
import csv
import sys
from collections import defaultdict
from decimal import Decimal, InvalidOperation


def check(path):
    totals = defaultdict(Decimal)
    errors = []
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        missing = {"document", "account", "dc", "amount"} - set(reader.fieldnames or [])
        if missing:
            return [f"Missing columns: {', '.join(sorted(missing))}"]
        for row in reader:
            where = f"Line {reader.line_num}"
            doc = (row["document"] or "").strip()
            dc = (row["dc"] or "").strip().upper()
            try:
                amount = Decimal((row["amount"] or "").strip())
            except InvalidOperation:
                amount = None
            if not doc:
                errors.append(f"{where}: document number is empty")
            elif dc not in ("D", "C"):
                errors.append(f"{where}: dc must be D or C")
                totals[doc] += 0
            elif amount is None or not amount.is_finite() or amount <= 0:
                errors.append(f"{where}: amount must be a positive number")
                totals[doc] += 0
            else:
                totals[doc] += amount if dc == "D" else -amount
    errors += [f"Document {d}: out of balance by {t} (debit minus credit)"
               for d, t in totals.items() if t != 0]
    return errors


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 check_journal.py <file.csv>")
    problems = check(sys.argv[1])
    print("\n".join(problems) if problems else "All documents balance.")
    sys.exit(1 if problems else 0)

# SAP FICO Learning Toolkit

A small, new project for people learning finance postings. All data is made up.
It is not affiliated with or endorsed by SAP.

## Common entries (taxes ignored)

| Area | Transaction | Debit | Credit |
|---|---|---|---|
| GL | Salary accrual | Salary expense | Salary payable |
| AP | Vendor invoice | Expense | Vendor payable |
| AP | Vendor payment | Vendor payable | Bank |
| AR | Customer invoice | Customer receivable | Revenue |
| AR | Customer receipt | Bank | Customer receivable |
| Asset | Depreciation | Depreciation expense | Accumulated depreciation |

## Journal checker

Needs Python 3. The CSV needs the columns `document,account,dc,amount`.

    python3 check_journal.py sample_journal.csv

The sample includes one deliberate error: document 1003 is out by 100.00.
Amounts are assumed to be in a single currency per document.

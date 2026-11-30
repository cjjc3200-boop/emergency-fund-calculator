# Emergency Fund Calculator

Works out how many months of expenses you could cover, and how long it takes to get there.

![Emergency fund runway](charts/runway.png)

## What it does

1. Reads your monthly expenses from `data/expenses.csv`.
2. Adds them up and divides your current savings by the total to get your **runway in months**.
3. Shows what a 3-month and 6-month fund would need to be.
4. Shows how much is left to save for each fund and, at your monthly contribution, about how many months it will take.

## The finding

The standard advice is "3 to 6 months of expenses." But that number is meaningless until it is **your** expenses. A household spending $2,400 a month needs **$7,200** for three months and **$14,400** for six. A household spending $6,000 a month needs $18,000 and $36,000 for the same protection. Same advice, very different targets.

Use **essential** expenses only — housing, utilities, food, transport, insurance, minimum debt payments. Leave out the subscriptions you'd cancel in a crisis, or the target is inflated and you never start.

## How to run it

Standard library only:

```bash
python main.py
```

Set your current savings at the top of `main.py`:

```python
CURRENT_SAVINGS = 5000.00
MONTHLY_CONTRIBUTION = 400.00
```

If `matplotlib` is installed, it also saves a chart.

## File format

`data/expenses.csv`:

```
category,monthly_amount,essential
Rent,1650.00,yes
Streaming,45.00,no
```

`essential` accepts `yes`/`no` (or true/false). Only essential rows count toward the target.

## Files

```
emergency-fund-calculator/
├── README.md
├── main.py
├── charts/
│   └── runway.png
└── data/
    └── expenses.csv
```

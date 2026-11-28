#!/usr/bin/env python3
"""How many months of expenses could you cover, and how long to get to 3-6?

Usage:
    python main.py

Reads: data/expenses.csv  (category, monthly_amount, essential)
"""

import csv
import os
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE, "data", "expenses.csv")
CHART_FILE = os.path.join(BASE, "charts", "runway.png")

CURRENT_SAVINGS = 5000.00
MONTHLY_CONTRIBUTION = 400.00
TRUE_WORDS = {"yes", "y", "true", "1"}


def load_expenses(path):
    if not os.path.exists(path):
        print("Data file not found: %s" % path)
        return [], []
    essential, optional = [], []
    with open(path, newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            try:
                amt = float(row["monthly_amount"])
            except (KeyError, TypeError, ValueError):
                continue
            name = (row.get("category") or "?").strip()
            flag = (row.get("essential") or "").strip().lower()
            (essential if flag in TRUE_WORDS else optional).append((name, amt))
    return essential, optional


def months_to_target(current, target, monthly):
    """Months to reach target saving `monthly`. None if it never gets there."""
    if current >= target:
        return 0
    if monthly <= 0:
        return None
    return (target - current) / monthly


def main():
    essential, optional = load_expenses(DATA_FILE)
    if not essential and not optional:
        print("No expense data. The file is empty or unreadable.")
        return 0

    ess_total = sum(v for _, v in essential)
    opt_total = sum(v for _, v in optional)
    if ess_total <= 0:
        print("No essential expenses found -- mark at least one row 'yes'.")
        return 0

    print("Emergency Fund Calculator")
    print("-" * 58)
    print("Essential monthly expenses: $%s" % format(ess_total, ",.2f"))
    print("Optional monthly expenses:  $%s" % format(opt_total, ",.2f"))
    print("Current savings:            $%s" % format(CURRENT_SAVINGS, ",.2f"))

    runway = CURRENT_SAVINGS / ess_total
    print()
    print("Your runway: %.1f months of essential expenses." % runway)

    targets = [("3-month fund", ess_total * 3), ("6-month fund", ess_total * 6)]
    print()
    for label, target in targets:
        gap = target - CURRENT_SAVINGS
        if gap <= 0:
            print("  %-14s $%s  -- already covered" % (label, format(target, ",.2f")))
            continue
        months = months_to_target(CURRENT_SAVINGS, target, MONTHLY_CONTRIBUTION)
        eta = "%.0f months" % months if months is not None else "never at this rate"
        print(
            "  %-14s $%s  -- $%s to go, about %s"
            % (label, format(target, ",.2f"), format(gap, ",.2f"), eta)
        )

    print()
    print("Saved in a bank account, a 6-month fund at 4%% earns about $%s a year."
          % format(ess_total * 6 * 0.04, ",.2f"))

    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        return 0

    labels = ["Your savings", "3-month target", "6-month target"]
    values = [CURRENT_SAVINGS, ess_total * 3, ess_total * 6]
    colors = ["#c1440e", "#14110f", "#14110f"]
    plt.figure(figsize=(9, 6))
    plt.bar(labels, values, color=colors)
    plt.ylabel("Dollars")
    plt.title("Emergency fund: current vs targets (essential expenses only)")
    plt.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    os.makedirs(os.path.dirname(CHART_FILE), exist_ok=True)
    plt.savefig(CHART_FILE, dpi=150)
    print("Chart saved to %s" % CHART_FILE)
    return 0


if __name__ == "__main__":
    sys.exit(main())

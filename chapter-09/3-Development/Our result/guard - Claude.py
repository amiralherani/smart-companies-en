"""The guard: python guard.py sales_file.csv event_calendar.csv alerts.csv"""
import csv
import sys
from collections import defaultdict
from datetime import date, timedelta
from decimal import Decimal

PRICES = {"Desk": 320, "Chair": 145, "Cabinet": 210, "Shelf": 85, "Lamp": 40}
BRANCHES = ["North", "South", "Online shop"]
STORE = "Online shop"  # open on Sundays and on holidays
FEE_RATE = Decimal("0.02")
CENT = Decimal("0.01")
RETURN_LIMIT = Decimal("0.08")
MIN_ORDERS = 30
HEADER = ["type", "date_from", "date_to", "branch", "rows", "affected_amount", "explanation"]


def read_csv(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def daily_alerts(kind, found, note):
    """One line per day and branch. found: a list of (sales row, affected amount)."""
    groups = defaultdict(list)
    for row, amount in found:
        groups[row["Date"], row["Branch"]].append(amount)
    return [[kind, day, day, branch, len(amounts), sum(amounts), note]
            for (day, branch), amounts in sorted(groups.items())]


def duplicates(sales):
    seen, extra = set(), []
    for row in sales:
        if row["Order"] in seen:
            extra.append((row, Decimal(row["Amount"])))
        seen.add(row["Order"])
    return daily_alerts("duplicate", extra, "Extra lines with an order number already seen")


def wrong_prices(sales):
    found = []
    for row in sales:
        diff = Decimal(row["Unit price"]) - PRICES[row["Item"]]
        if diff:
            found.append((row, abs(diff) * Decimal(row["Quantity"])))
    return daily_alerts("price", found, "The unit price is not the approved price")


def wrong_fees(sales):
    found = []
    for row in sales:
        if row["Payment"] == "Card":
            diff = abs(Decimal(row["Card fee"]) - Decimal(row["Amount"]) * FEE_RATE)
            if diff > CENT:
                found.append((row, diff))
    return daily_alerts("fee", found, "The card fee is not 2% of the amount")


def outages(sales, events):
    if not sales:
        return []
    holidays = {date.fromisoformat(e["Date"]) for e in events if e["Event"].startswith("Holiday")}
    sold = {(date.fromisoformat(r["Date"]), r["Branch"]) for r in sales}
    days = [day for day, _ in sold]
    first, last = min(days), max(days)

    alerts = []
    for branch in BRANCHES:
        run = []  # consecutive outage days
        for n in range((last - first).days + 2):  # one extra day, to close the last run
            day = first + timedelta(n)
            closed = branch != STORE and (day.weekday() == 6 or day in holidays)
            if day <= last and not closed and (day, branch) not in sold:
                run.append(day)
            elif run:
                alerts.append(["outage", run[0], run[-1], branch, 0, 0,
                               "No sales on days when the branch should have been open"])
                run = []
    return alerts


def returns(sales):
    batches = defaultdict(list)
    for row in sales:
        if row["Item"] == "Chair" and row["Batch"]:
            batches[row["Batch"]].append(row)

    alerts = []
    for batch, rows in sorted(batches.items()):
        orders = {r["Order"] for r in rows}
        returned = {r["Order"] for r in rows if r["Returned"] == "Yes"}
        if len(orders) >= MIN_ORDERS and Decimal(len(returned)) / len(orders) > RETURN_LIMIT:
            days = [r["Date"] for r in rows]
            branches = " + ".join(sorted({r["Branch"] for r in rows}))
            note = f"Batch {batch}: {len(returned)} returned orders of {len(orders)}"
            alerts.append(["return", min(days), max(days), branches, len(rows), 0, note])
    return alerts


def main():
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    sales_path, events_path, output_path = sys.argv[1:]
    sales, events = read_csv(sales_path), read_csv(events_path)
    alerts = (duplicates(sales) + wrong_prices(sales) + outages(sales, events)
              + wrong_fees(sales) + returns(sales))
    with open(output_path, "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(HEADER)
        writer.writerows(alerts)


if __name__ == "__main__":
    main()

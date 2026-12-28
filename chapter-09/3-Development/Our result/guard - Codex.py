"""Check the sales and write the alerts as CSV."""

import csv
import sys
from collections import defaultdict
from datetime import date, timedelta
from decimal import Decimal


HEADER = "type,date_from,date_to,branch,rows,affected_amount,explanation".split(",")
PRICES = {"Desk": 320, "Chair": 145, "Cabinet": 210, "Shelf": 85, "Lamp": 40}
BRANCHES = ("North", "South", "Online shop")
DAY = timedelta(days=1)


def read_csv(path):
    with open(path, encoding="utf-8-sig", newline="") as source:
        for row in csv.DictReader(source):
            row["Date"] = date.fromisoformat(row["Date"])
            yield row


def outages(first, last, active, holidays):
    for branch in BRANCHES:
        start = None
        for offset in range((last - first).days + 1):
            day = first + offset * DAY
            closed = branch != "Online shop" and (day.weekday() == 6 or day in holidays)
            if not closed and (day, branch) not in active:
                if start is None:
                    start = day
            elif start is not None:
                yield "outage", start, day - DAY, branch, 0, 0, "No sales on working days"
                start = None
        if start is not None:
            yield "outage", start, last, branch, 0, 0, "No sales on working days"


def alerts(rows, holidays):
    if not rows:
        return
    seen = set()
    active = set()
    daily = defaultdict(list)
    batches = defaultdict(list)
    for row in rows:
        day, branch = row["Date"], row["Branch"]
        active.add((day, branch))
        order, item = row["Order"], row["Item"]
        amount = Decimal(row["Amount"])
        if order in seen:
            daily["duplicate", day, branch].append(amount)
        elif item == "Chair" and row["Batch"]:
            batches[row["Batch"]].append(row)
        seen.add(order)

        if item in PRICES:
            difference = abs(Decimal(row["Unit price"]) - PRICES[item])
            if difference:
                daily["price", day, branch].append(difference * Decimal(row["Quantity"]))
        if row["Payment"] == "Card":
            difference = abs(Decimal(row["Card fee"]) - amount * Decimal("0.02"))
            if difference > Decimal("0.01"):
                daily["fee", day, branch].append(difference)

    reasons = {"duplicate": "Extra lines for order numbers already seen",
               "price": "The unit price differs from the approved price",
               "fee": "The card fee is off by more than one cent"}
    for (kind, day, branch), values in daily.items():
        yield kind, day, day, branch, len(values), f"{sum(values):.2f}", reasons[kind]

    yield from outages(rows[0]["Date"], rows[-1]["Date"], active, holidays)
    for batch, chairs in batches.items():
        count = len(chairs)
        returned = sum(row["Returned"] == "Yes" for row in chairs)
        if count >= 30 and returned * 100 > count * 8:
            branches = ", ".join(sorted({row["Branch"] for row in chairs}))
            yield ("return", chairs[0]["Date"], chairs[-1]["Date"], branches,
                   returned, 0, f"Batch {batch}: {returned} returned orders of {count}")


def main(sales, calendar, output):
    rows = sorted(read_csv(sales), key=lambda row: row["Date"])
    holidays = {row["Date"] for row in read_csv(calendar)
                if row["Event"].lstrip().startswith("Holiday")}
    with open(output, "w", encoding="utf-8-sig", newline="") as target:
        writer = csv.writer(target)
        writer.writerow(HEADER)
        writer.writerows(alerts(rows, holidays))


if __name__ == "__main__":
    main(*sys.argv[1:])

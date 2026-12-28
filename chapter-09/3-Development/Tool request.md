# Tool request: the guard
(A made-up company)
We want one Python program called guard.py, with no external libraries and no internet.
It works like this: python guard.py sales_file.csv event_calendar.csv alerts.csv

It reads a sales file with the columns found in “Sample.csv,” and writes the alerts file with these columns:
type,date_from,date_to,branch,rows,affected_amount,explanation

There are five types, and no others:
- duplicate: the same order number appears more than once. One line per day and branch.
- price: the unit price is not the approved price (desk 320, chair 145, cabinet 210, shelf 85, lamp 40).
- outage: a branch sells nothing on a day when it should have been open. Consecutive days go on one line.
- fee: the card fee is not 2% of the amount (allow a difference of one cent).
- return: a batch of chairs with a return rate above 8%, and at least 30 orders in it.

North and South are closed on Sundays. The calendar has holidays on which both branches close and the online shop stays open.
The sale day and the big contract are not faults.
**A healthy week must give a file with only the headings.** A false alert is as much an error as a missed fault.
affected_amount: for a duplicate, the sum of the extra lines; for price and fee, the sum of the difference; otherwise 0.

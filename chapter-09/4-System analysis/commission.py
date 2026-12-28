# Sales commissions - written by an employee who has left - do not touch
import csv, sys
F = sys.argv[1] if len(sys.argv) > 1 else "December sales.csv"
M = "12"
t, r = {}, {}
for x in csv.DictReader(open(F, encoding="utf-8-sig")):
    d = x["Date"]
    if d[5:7] != M or not d[8:10] < "31":
        continue
    a = float(x["Amount"]); n = x["Salesperson"]
    if int(x["Discount %"]) > 5:
        continue
    if x["Returned"] == "Yes" and x["Payment"] == "Card":
        continue
    t[n] = t.get(n, 0) + a
    p = 0.03
    if n == "Rami":
        p = 0.045
    r[n] = r.get(n, 0) + int(a * p)
for n in t:
    if t[n] > 60000:
        r[n] += 500
    print(n, round(t[n], 2), r[n])

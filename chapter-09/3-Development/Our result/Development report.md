# Development report: the guard

The builder wrote `guard.py` in Python, and the tester wrote `test_guard.py` in parallel from the request, without seeing the program. The guard reads the sales and the event calendar, and produces a CSV file of alerts for duplicates, prices, outages, card fees and returns of chair batches. It works without the internet or external libraries.

## Tests and review

All 15 tests passed in the first round, after a permission problem in setting up the test files was dealt with. The reviewer showed that the program stops when it goes past the last date Python supports, and that it misses an outage in both branches if the word “holiday” appears in a description such as “Sale day before the winter holiday.”

The builder fixed both defects. The tester added cases for them and for a sales file with headings only, and checked the number of extra lines for duplicates. **All 18 tests passed in the second and last round.** The attached sample of 338 lines gave only the column headings, with no alerts.

## Open questions

- Is there a fixed monitoring period? At present it checks between the first sale and the last, and does not infer an outage from an empty file.
- Do holiday descriptions always begin with the word “Holiday,” as the program assumes from the attached calendar?
- Is the price difference calculated after the discount? At present the difference in unit price is multiplied by the quantity before the discount.
- How should a batch covering several branches be shown? At present the branch names are listed together, and the number of returned orders goes in the rows column.

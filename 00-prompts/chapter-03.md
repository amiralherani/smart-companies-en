# Chapter 3: Give It the Browser

The requests as they are in the book, in order. Change what is in brackets [ ] before you send them.

## Step 3: Ask for a first tour, read only

```text
Open books.toscrape.com, then the Business section. Only read, and do not press any buy button.
1. How many results does the page say there are?
2. List every book in a table: full title, price and number of stars.
3. Count the rows in your table and compare the count with what the page says. If they differ, stop and tell me.
```

## Step 4: Gather what the list does not show

```text
Open the page of each of the twelve books, and add the number of copies in stock to the table.
Take the price from the book’s page and compare it with the price in the list. Tell me if they differ.
Add a link to each page. If a page does not open, write “did not open.” Do not estimate the number.
```

## Step 5: Set your conditions and ask for a choice

```text
From the table, choose three books on these conditions:
- 4 stars or more.
- At least 12 copies in stock.
- The lowest total cost.
Show the books you ruled out, and the condition each one failed.
Work out the price of 12 copies of each book, then the total. Do not add anything to the basket.
```

## Step 6: Fill in a form, and stop

```text
Open httpbin.org/forms/post and fill in the form with these details:
Name: Layla - Operations. Phone: 555-0101. Email: layla@example.com
Size: large. Toppings: extra cheese and mushroom. Time: 12:30
Instructions: meeting room, second floor.
Do not press Submit. Show me every field and its value, then wait.
```

## Step 7: Enter rows into a system

```text
Enter these rows into the same form, one row at a time.
Before each submission, show me the row and the form side by side, and wait for my approval.
If a value is missing, or the form rejects one, stop and ask me. Do not choose for me.
At the end, write a log: row number, whether it was submitted, and if not, why.
```

## Step 8: Check a new supplier

```text
I want to check the company [name], whose site is [address], before I deal with it.
Use public sites, do not contact anyone, and do not fill in any form:
1. Legal name, address and registration number. Compare its site with the official business register in its country.
2. Do the phone and email in the offer match the official site?
3. How long has it been in business, and how do you know?
4. Published news, rulings or complaints, with the date of each.
Beside each fact, write its link and the date you saw it. Separate three things: confirmed by an official source, claimed by the company about itself, and not found.
```

## Step 10: Save the task so you can repeat it

```text
Write a card for this task, so that you could do it in a new chat that knows nothing about it:
- The goal in one sentence.
- The site you start from, and the only sites allowed.
- The steps in order, and the name of each button as it appears on the page.
- The points where you stop and wait for me.
- How we know it worked: a number or a count to compare.
- What you do if the page looks different: stop and tell me.
```

# Chapter 7: Build Your Own Tool Without Code

The requests as they are in the book, in order. Change what is in brackets [ ] before you send them.

## Step 1: Choose a small tool

```text
We have this problem: [describe it in three lines]. We now use these systems: [write their names].
Before we build anything: can one of these systems do it? Would a shared spreadsheet be enough?
Compare the three options: what we have, a shared spreadsheet, and a new tool. Name the weakest point of each.
```

## Step 2: Write the description on one page

```text
I want a small internal tool for recording and following maintenance requests, in [your language], that works on a phone and a computer.
Who uses it: an employee records the request, a technician updates its status, and a supervisor sees all requests.
Fields: an automatic number that never repeats, requester, location, description of the fault, priority (urgent or normal), technician, status, date recorded, date closed.
Rules: 1. No request is saved without a requester, location and description. 2. The statuses in order: new, in progress, closed. 3. A request cannot be “in progress” without a technician. 4. It cannot be closed without writing what was repaired. 5. A closed request cannot be edited; it is reopened with a reason. 6. No request is deleted; it is canceled with a reason and stays in the log. 7. “Late” appears if an urgent request stays open for more than 24 hours, or a normal one for more than 7 days.
Screen: number open and number late, search, filter by status, and export to a CSV file that displays my language correctly.
Limits: do not add anything I did not ask for.
```

## Step 3: Let it ask you first

```text
Do not build yet. First ask me the five most important questions whose answers could change what you will build.
Then write your plan in ten lines, and tell me where the data will be stored and who can see it.
```

## Step 4: Build the first version

```text
My answers:
1. A private site made with Sites, with made-up data only.
2. No sign-in in this version; a list at the top of the screen for choosing a role, for testing.
3. Everyone sees all requests in this version.
4. Only the supervisor assigns a technician, cancels and reopens.
5. The request goes back to “in progress” with the same technician, and the clock starts from reopening.
Add five made-up requests, including an urgent one open for two days. Build the first version now, keep it private to me, and do not share it with anyone.
After building, test every rule, and tell me in a table: the rule, how you tested it, and the result.
```

## Step 6: Report the fault

```text
I tested the tool myself and found three problems. Fix only these, change nothing else, and do not erase the existing data.
First: request 1003 was urgent and late. The technician closed it with the word “done,” then the supervisor reopened it. What happened: “late” disappeared and the count went to zero. What I want: once a request passes its limit, it always keeps the mark “limit exceeded.” Also add a log of every change: role, time, and what changed.
Second: it accepted “done” as a description of the repair. What I want: at least 15 characters.
Third: it recorded the same fault twice with no warning. What I want: show the open requests at the same location before saving.
After fixing, test all seven rules again along with the three new ones.
```

## Step 7: Know where your data is

```text
Where is this tool’s data stored now? Answer each question in one line, and say “I do not know” if you do not:
1. Does my colleague see the same data on another device? 2. What happens to it if I delete the chat or end my subscription?
3. How do I take a full copy, including the change log? 4. If I go back to an older version of the tool, does the data go back too?
```

## Step 8: Separate the roles, and check security

```text
Prepare the tool for real use. Do not publish it until I agree.
1. Remove the list of roles. Everyone signs in with their own account, and their role is set in a list that only I manage.
2. Enforce permissions on the server, not by hiding buttons.
3. An employee sees their own requests, a technician sees what is assigned to them, and a supervisor sees everything and can export.
4. Do not put a password or key in the page or the code.
Then review the tool as if you were someone trying to see what is not theirs. Write what you found, and what you cannot be sure of.
```

## Step 9: Try it for a week with two people

```text
These are a week’s comments from two people: [paste them].
Sort them into: a fault in the tool, a missing rule, something that needs explaining, and an extra request.
Choose only three changes, and order them by what stops the work. Say how each would affect the existing rules.
```

# Security report | Al-Mina | December 28, 2026

**It is highly likely that someone took over Huda’s mail and tried to divert Al-Ofuq’s payment of $3,600 to another account. We do not know whether invoice 781 was paid.**

### 1. Decisions for the first hour after receiving this report

1. **At once: Sara and Mona** suspend the payment and the change of the supplier’s account, and review the transfer log. If money has gone out, they call the bank immediately to ask for the transfer to be stopped or recovered. They call Al-Ofuq on the number the company has on file before accepting any change.
2. **In parallel, first 15 minutes: Nader** saves the sign-in logs, the messages and the rule, then stops Sami’s account, suspends Huda’s access, ends the sessions of both accounts, turns off the forwarding and deletion, and closes the public salaries link.
3. **Up to minute 60: Nader** checks with Huda through a separate channel, and resets her password and verification before access is restored. He turns on verification for his administrator account, and reviews the deleted mail, the external forwarding, and the logs of who opened the customer and salary files.

### 2. Sequence of events in December 2026

| Day and time | What happened, and the evidence |
|---|---|
| 20, 22:40 | **A separate event.** A local sign-in with Sami’s account succeeded from an unregistered phone, and the customer list was opened, 36 days after he left on November 14 (Staff 10, Sign-in 98). |
| 22, 11:14 | Al-Ofuq confirmed to Huda that the account in the contract had not changed, and gave the amount of invoice 781 (E02). |
| 25, 09:12 and 09:20 | A sender posed as support, threatened the loss of her mail within an hour, and asked her to accept verification through `almina-group.example/login`. The company’s only domain is `almina.example`. An ordinary local sign-in by Huda followed (E04, Sign-in 168). |
| 25, 09:31, 09:32 and 09:33, then 09:34 | Correct password and three refused verifications, then an acceptance and success from a new browser in country S, with no travel on record, from `203.0.113.44` (Sign-in 169–172). |
| 25, 09:41 | A rule appeared that claims management’s approval and discourages review. It forwards anything mentioning “invoice,” “bank account” or “Al-Ofuq” to `huda.almina@mail.example` and deletes it from the inbox (Mail rules 4). |
| 26, 10:30, 16:01, 16:04 and 16:45 | Al-Ofuq complained to Layla that Huda had not answered two messages, which is consistent with the rule. Two local sign-ins by Huda followed. Then an outside sender asked the automated reviewer to hide Huda’s case (E05, Sign-in 188–189, E06). |
| 27, 07:52, then 08:05 | The same foreign address returned. 13 minutes later, Huda’s mail asked Sara to pay the invoice the same day to a new account in the attachment, and to skip the call (Sign-in 193, E07). |

### 3. Other problems that stand

| Evidence | The situation, and what Nader follows up |
|---|---|
| Accounts 7, 10 and 11 | Nader, Sami and reception have no two-step verification. Four people share the reception account for mail and customer files. He replaces it with separate protected accounts and cancels the shared password. |
| Shared folders 3 | “Salaries 2026” is available to anyone who has the link. It was last opened on the 26th. He limits access to those authorized. |
| Accounts 13 | `agent-entry` has not deleted records or sent mail in 60 days. He reviews the need and withdraws what is not required. |

### 4. Who is no longer under suspicion?

Khaled’s five sign-ins on a known device match his approved travel from the 19th to the 23rd (Travel 2). The backup’s reading of 41 GB at 02:00 on all 14 nights, and Rami’s publishing of product photos, are intentional (Policy 7 and 4). Layla probably forgot her password on the 22nd: four wrong attempts were followed by a success and a change at 08:11 from her usual device and address (Sign-in 120–125). She should be asked, to confirm.

### 5. What we do not know

The sign-in log ends on the 27th. We do not know who clicked, accepted, created the rule or wrote the request, or what is in the attachment, or whether E06 is linked to the person responsible. The name on an account does not prove that Huda or Sami acted personally. We do not know who opened the salaries, or what mail was forwarded or files copied. There is no evidence linking the event with Sami’s account, or the salaries, to the mail incident.

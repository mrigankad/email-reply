# Phrases and markers

This file lists what the checker reads and the plain replacements to use. It also explains the two markers and how the keyword check decides a question is answered.

## Banned openers (checker FAIL)

These fail the draft when they open the reply, and they also fail anywhere in the draft.

| Banned phrase | Plain replacement |
|---|---|
| I hope this email finds you well | (delete, and start with the answer) |
| I hope this finds you well | (delete) |
| I hope you are doing well | (delete) |
| I hope you're doing well | (delete) |
| I hope you are well | (delete) |
| I trust this email finds you well | (delete) |
| Hope you had a great weekend | (delete) |

## Soft openers (checker WARN)

These are not banned, but they push the answer down. Replace them with the answer or delete them.

| Soft phrase | Plain replacement |
|---|---|
| Thanks for reaching out | (delete, or one line after the answer) |
| Thank you for reaching out | (delete, or one line after the answer) |
| Thank you for your email | (delete) |
| Thanks for your email | (delete) |
| Thanks for your patience | (delete, or say what you are doing) |
| I wanted to circle back | (state the point directly) |
| Just following up | (state what you need and by when) |
| Just checking in | (state what you need and by when) |
| As per my last email | (quote the point, or restate it in one line) |
| Per my previous email | (restate it in one line) |

## Commitment words (checker FAIL without a decision marker)

The checker reads these as commitments. A match fails the draft unless a `[DECIDE: ...]` marker is present, and a match after "no", "not", "without", "never" or "nothing" within the same 25 characters is ignored.

- waive, waived, waiving
- guarantee
- agree to, we agree, I agree
- we can offer, I can offer, we will offer, I will offer
- approve, approved
- refund
- no charge, free of charge
- credit note
- "NN percent off" or "NN percent discount" (with a number)
- give, offer, apply or take, followed by a discount or credit

Write commitments only when the user has made them. Otherwise mark them.

## Markers

Two markers are used in drafts. Both are removed before sending.

**Decision marker**

```
[DECIDE: what must be decided, by whom]
```

Example: `[DECIDE: year two rate, approve with finance before replying]`

The checker warns on each one. A draft with a decision marker is not sent until the marker is gone.

**Missing-fact marker**

```
[MISSING: the fact the draft needs]
```

Example: `[MISSING: date the sheet is ready]`

The checker does not read `[MISSING]` markers as errors, but the skill's output lists them so the user fills them in. Keep one fact per marker.

## Next-step words

The checker looks for one of these with a date to count a next step as complete: next step, I will, I'll, we will, we'll, I can, send you, will send, will share, will confirm, will come back, book, schedule, call, meet, by, before, until, no later than.

A date is one of: a weekday name, a month with a day, a day with a month, an ISO date, a time with am or pm, today, tomorrow, tonight, this week, next week, or end of day, week or month.

## How the keyword check works

For each question or request in the incoming email:

1. Split the email into sentences. A sentence is a question if it ends in a question mark, starts with a question word such as what, when, can or does, or contains a request word such as please, let me know, confirm or send.
2. Take the content words of the question: words of four letters or more, minus a stop list of common words such as "about", "would" and "please".
3. Compare the first five letters of each content word with the first five letters of every word in the draft. The five-letter prefix lets "extension" match "extend" and "pricing" match "priced".
4. Coverage is matched words divided by content words. At 0.5 or more the question is addressed. From 0.25 to below 0.5 the checker warns and asks for a reading by hand. Below 0.25 it fails.

The method is crude. A short answer such as "Yes, Tuesday works" to "Can we meet on Tuesday?" can score low because "meet" is missing. That is why a WARN asks for a reading by hand, and why a FAIL should always be read before the draft is discarded.

## Numbers check

Every number in the draft (digits, with optional decimal point or comma) must appear in the incoming email. Numbers that do not are listed as a WARN so the user can confirm each one. Dates the user proposes are numbers too, so they appear in the list.

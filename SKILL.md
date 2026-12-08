---
name: email-reply
description: |
  Drafts a reply to an email in the user's own voice, learned from a sample of their past emails: answers every question asked, leads with the answer, states the next step and its date, and stays short.
  Flags anything that needs a decision as a [DECIDE: ...] marker instead of guessing, and runs a checker that compares the draft with the incoming email.
  Use when someone says "reply to this email", "draft a reply", "answer this email", "write back to", "respond to this message", or pastes an email and asks what to say.
metadata:
  version: "1.0.0"
---

# Email reply

## Why it exists
Replies go wrong in three ways. The reply skips one of the three questions in the email, so the sender writes again. The reply opens with thanks and a preamble, so the answer sits in the fourth paragraph. The reply promises a price, a date or a concession that the sender has no authority to give, and the sender holds the user to it. A draft that answers every question first, names one next step with a date, and marks every open decision keeps all three problems out.

Two things separate a good reply from a polite one:
- **Every question answered.** The checker matches each question in the incoming email against the draft, so a missed question shows up before the reply is sent.
- **Decisions marked, not guessed.** Price, terms, exceptions and approvals are the user's to make. The draft shows where a decision is needed, so the user makes it before sending.

## Working rules
- The reply is a draft for the user to send. Never send, schedule or file it. Return the text.
- Write in the user's voice, using the sample they give. Match greeting, sentence length, sign-off and how direct they are. If no sample is given, write plain short sentences and say the voice is unverified.
- Answer first. The first line of the reply is the answer to the first question, or the decision that is needed.
- Do not invent facts, numbers, dates, prices, names or commitments. Every number in the draft must come from the incoming email or the user's notes. Anything else goes in a `[DECIDE: ...]` marker or a `[MISSING: ...]` marker.
- One next step, with a date or a clear trigger. "I will send the order by Wednesday" is a next step. "We will be in touch" is not.
- Plain words. No em or en dashes in the draft. No preamble such as "Thanks for reaching out" or "I hope this email finds you well".
- Keep it short. 150 words is the default limit. A longer reply is a sign that the questions need to be answered in a document, with a link.
- Commitments the user has not yet checked stay in their notes. The draft carries the answer and the marker, and the user decides whether to make the promise.
- A reply to a thread the user did not start needs the facts it relies on confirmed by the user first. Mark each one `[MISSING: confirm ...]` rather than assuming it is current.
- Replies in the same thread keep the sender's subject line and quote nothing the sender already has. The draft is what the user sends, so it must stand on its own.
- Do not mirror the sender's tone if it is hostile. Answer the questions in the user's usual voice, plainly.
- A short reply is still a complete reply: every question answered, one next step, nothing else.

## How to work
1. **Read the incoming email twice.** First for the content. Second for every question, every request and every deadline. List them in order, one per line. A request such as "please confirm" counts as a question.
2. **Read the voice sample** if one is given. Note the greeting, the sign-off, the average sentence length, and whether the writer opens with the answer. Use `references/voice-from-samples.md`.
3. **Collect the facts** the answers need from the user's notes. If a fact is missing, mark it `[MISSING: ...]` and do not fill it in.
4. **Decide the shape** of the reply: yes or no answers, options to choose between, a deadline, or a decision the user must make. Use the patterns in `references/reply-patterns.md`.
5. **Write the draft** with the answer first, the other answers in question order, one next step with a date, and the sign-off from the voice sample.
6. **Mark every decision.** Any price, discount, waiver, refund, exception, contract term or approval goes in `[DECIDE: what must be decided, by whom]`. Never write a commitment the user has not made.
7. **Check and fix.** Save the incoming email as `incoming.txt` and the draft as `draft.txt`. Optionally save a voice sample as `voice.txt`. Run `python -I scripts/check_reply.py --incoming incoming.txt --draft draft.txt --voice voice.txt`. Fix every FAIL. Decide each WARN and write down why you kept it. Run again until there are no FAILs and the score is at least 90.
8. **Return the draft** with the checker output, and the list of `[DECIDE]` and `[MISSING]` markers the user must clear before sending.

## Output spec
- The reply text, plain, ready to paste. No headings, no bullets unless the incoming email used them.
- Greeting and sign-off in the voice sample's style, or a plain greeting if none is given.
- Above the draft, two short lists: decisions the user must make (with the marker text), and facts the draft still needs (the `[MISSING]` markers).
- Checker output: score and any WARN kept, with one sentence each on why.

## Worked example
Incoming email: three questions (can the extension start on 1 March, what is the second-year price, does the security review need to finish first) and a request for an answer by Friday.

Draft (answer first, one next step with a date):

> Hello,
>
> Yes, the extension can start on 1 March.
>
> The second-year price is on the attached options sheet, under option B. It is the same per-depot rate as year one, with no pilot discount.
>
> Your security review does not need to finish first. We can start on the reviewed sites and add the rest as the review closes.
>
> Next step: I will send the signed extension order by Wednesday next week, so crew training can start on time. Reply to confirm and I will book the kickoff call.
>
> Regards

The checker finds every question addressed, no preamble, a next step with a date, no commitment without a decision, and no numbers that are not in the incoming email. The files are `scripts/examples/incoming.sample.txt`, `draft.sample.txt` and `voice.sample.txt`. The sample scores 100.

The bad draft in the same folder, `draft.bad.txt`, opens with a banned phrase, answers none of the price or deadline questions, offers a 15 percent discount with no decision marker, and scores 41.

## 1. Answer first
Before: "Thanks for your email and for the proposal. We have looked at your questions and there is a lot to say about the timing."
After: "Yes, the extension can start on 1 March."
The first line answers the first question or names the decision. A thank-you is fine after the answer, or not at all.

## 2. Every question gets an answer
Before: a reply that answers the timing question and skips the price question.
After: one short paragraph per question, in the order the sender asked. The checker matches the keywords of each question against the draft and fails any question with no overlap.

## 3. A request is a question
"Please let me know by Friday" is a question that needs an answer. "Can you confirm" is a question. The reply confirms, declines or gives the date it will confirm.

## 4. Leave out the banned openers
Before: "I hope this email finds you well."
After: "Yes, the extension can start on 1 March."
The checker fails the draft if the banned opener appears. It warns on soft openers such as "Thanks for reaching out" and "I wanted to circle back."

## 5. One next step, with a date
Before: "We will be in touch soon."
After: "Next step: I will send the signed order by Wednesday next week."
A next step with no date is a WARN. No next step at all is a FAIL.

## 6. Decisions become markers
Before: "We can give you 15 percent off for the pilot."
After: "[DECIDE: 15 percent discount for the pilot extension, approve with finance before replying]"
Any price, discount, waiver, refund, exception or approval is the user's decision. The checker fails a draft that commits to one without a marker.

## 7. Do not guess a fact
Before: "The sheet will be ready on the 14th." (the 14th is invented)
After: "The sheet will be ready [MISSING: date the sheet is ready]."
Every number in the draft must appear in the incoming email. A new number is a WARN, so the user can confirm it.

## 8. Keep it short
Before: four paragraphs of background and a summary of the email.
After: three or four short paragraphs, each answering one question, plus the next step.
The default limit is 150 words. Above that the checker warns, and above 225 it fails.

## 9. Match the voice sample
If the user's own emails use short sentences and open with "Yes," then the draft does too. Match greeting, sign-off and sentence length. The checker warns when the draft's average sentence is much longer than the sample's.

## 10. Do not thank for the email at the top
Before: "Thanks for getting in touch about this."
After: start with the answer. If gratitude is part of the user's voice, put it at the close, in one line.

## 11. Say what you cannot answer
If the sender asks for something outside the user's knowledge, say so in one line and name who will answer. "I will check the second-year rate with finance and confirm by Thursday" is honest. Silence is not.

## 12. Do not promise what the user has not decided
"We will waive the fee" is a promise. "[DECIDE: waive the installation fee, yes or no]" is the honest draft until the user decides.

## 13. Answer the sender's own words
Use the sender's terms: if they say "extension", say "extension", not "renewal". The keyword check depends on it, and the sender finds the answer faster.

## 14. Use the sample for format, not content
A voice sample shows how the user writes. It is not a source of facts. Do not copy a number, date or price from a sample email into the draft.

## 15. Short is a finished draft, not a shortened one
Cutting a long reply down by removing answers is the wrong fix. Cut background, repeated thanks and hedging, and keep each answer.

## When not to act
- The incoming email is legal, a formal notice, a complaint with a deadline, or a demand for payment. Draft a holding reply with a `[DECIDE: ...]` marker, and recommend the user reads it with counsel or the relevant lead first.
- The user asks you to send, schedule or file the reply. Return the draft and stop. The user sends it.
- The incoming email is from a stranger asking for personal details, login codes or payment. Do not draft a reply that gives any of them. Say what the email asks for and stop.
- The sample is from a different person or role. Use the sample for format only and say the voice is unverified.
- The email is a group thread with many senders and no clear question for the user. Ask which person the reply is for.
- The user wants a reply in a language the sample is not written in. Say the voice is unverified and ask for a sample in that language.

## What to return
- The reply text, ready to paste.
- The checker score, for example "Score: 100/100", and each WARN kept with one sentence on why.
- The `[DECIDE]` list: each decision the user must make before sending.
- The `[MISSING]` list: each fact the draft still needs.
- One line naming the next step and its date.
- The word count of the draft, so the user knows whether it fits a phone screen without scrolling.

## References
- `references/reply-patterns.md`: shapes for yes or no answers, options, deadlines, requests for documents, and replies that need a decision.
- `references/voice-from-samples.md`: how to read a voice sample for greeting, sign-off, sentence length and openers, with a worked example.
- `references/phrases-and-markers.md`: banned and soft openers with plain replacements, the commitment words the checker reads, the marker format, and how the keyword check works.
- `scripts/check_reply.py`: dependency-free checker. Run `python -I scripts/check_reply.py --incoming incoming.txt --draft draft.txt --voice voice.txt`. Samples are in `scripts/examples/`.

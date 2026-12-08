# Voice from samples

A voice sample is two or three of the user's own emails, pasted in plain text. Read them for form, not content. The goal is a draft the user recognises as theirs, with no facts carried over from the samples.

## What to read

| Feature | What to note | Example reading |
|---|---|---|
| Greeting | the exact opening word | "Hi," or "Hello," or none |
| Sign-off | the closing word and whether a name follows | "Thanks" then nothing, or "Regards" |
| Sentence length | average words per sentence | 8 to 10 is short, 15 or more is long |
| Opening | whether the reply starts with the answer | "Yes, that works for me." |
| Hedging | words the user uses to soften | "might", "I think", "probably" |
| Formatting | lists, bold, numbered answers, or none | plain paragraphs only |
| Address | how the user names the reader | first name, "you", or "team" |
| Closing offer | whether they offer a call or a meeting | "Let me know if the date moves." |

Count only what the samples show. Do not guess a habit from one email.

## How to write the draft in that voice

1. Use the same greeting word and the same sign-off word.
2. Keep sentences near the sample's average. If the sample averages 8 words, most sentences should sit between 5 and 12.
3. Open with the answer, even if the sample does not. The checker and the sender both need the answer first.
4. Use the user's plain words. If the sample says "sort", do not write "resolve".
5. Keep formatting to what the samples use. If the samples are plain paragraphs, do not add bullets.

## Worked example

Voice sample (two emails, shortened):

> Hi,
>
> Yes, that works for me, and I will send the signed order on Monday morning. Let me know if the date moves at all, since the crew schedule depends on it.
>
> Thanks

Readings:
- Greeting: "Hi,"
- Sign-off: "Thanks", no name
- Average sentence: about 8 words, with a short closing line
- Opening: the answer first
- Closing offer: a line asking to be told if something changes

Applied to a new question ("Can we move the call to Thursday?"):

> Hi,
>
> Yes, Thursday works for me, and I will send the updated invite by end of day. Let me know if that time does not suit the crew.
>
> Thanks

The new draft keeps the greeting, the sign-off, the answer-first habit and the short sentences. It introduces no new facts. "Thursday" comes from the incoming email, so the numbers check passes.

## When the sample is thin

- One email is not enough to read a voice. Say so, and use plain short sentences with the greeting and sign-off the user's notes give.
- If the samples disagree, use the most recent one and say which one was used.
- If the samples come from a different role (a formal legal letter, a sales email), use them only for the features that carry across, such as greeting and sentence length.

## Checker use

Pass the sample to the checker with `--voice`. The checker compares average sentence length, which is a rough guide only. It warns when the draft averages more than 1.6 times the sample, and when the sample opens with a greeting the draft lacks. Read the draft against the sample yourself as well.

## What to leave out of the voice

- Facts, figures, dates and names from the samples. They belong to other emails.
- Jokes, sign-offs with personal lines, and personal references the sender would not share.
- Phrases the user only uses with one person.

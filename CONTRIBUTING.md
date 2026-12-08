# Contributing

## Adding a banned or soft opener
1. Add the phrase, lower case, to `BANNED_OPENERS` or `SOFT_OPENERS` in `scripts/check_reply.py`.
2. Add a row to `references/phrases-and-markers.md` with a plain replacement.
3. Run the checker on `scripts/examples/draft.bad.txt`. It must still fail.

## Adding a commitment word
Add the pattern to `COMMITMENT` in `scripts/check_reply.py`. Keep it anchored with word boundaries, and keep a negation check in mind: a phrase such as "no pilot discount" must not match. Test it on a negated sentence and a real offer before saving.

## Changing the keyword check
The threshold for "addressed" is 0.5 and for "partly addressed" is 0.25. Change them in `check` only, and update the method section in `references/phrases-and-markers.md`.

## Testing the checker
```sh
python -I scripts/check_reply.py --incoming scripts/examples/incoming.sample.txt --draft scripts/examples/draft.sample.txt --voice scripts/examples/voice.sample.txt
python -I scripts/check_reply.py --incoming scripts/examples/incoming.sample.txt --draft scripts/examples/draft.bad.txt --voice scripts/examples/voice.sample.txt
```

The good draft must score 100. The bad draft must score below 50.

## Samples
Sample emails are invented and use no real names or companies. Keep real correspondence out of `scripts/examples/`.

## Style
Plain words. No em or en dashes. Examples use roles, not personal names.

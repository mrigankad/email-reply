<p align="center"><img src="assets/logo.png" width="88" alt="email-reply logo"></p>
<h1 align="center">email-reply</h1>
<p align="center">Drafts email replies in your voice that answer every question, lead with the answer, and end with a dated next step.</p>
<p align="center"><a href="https://github.com/mrigankad/email-reply/releases"><img src="https://img.shields.io/github/v/release/mrigankad/email-reply?color=111111&label=release" alt="release"></a> <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-111111" alt="MIT"></a> <img src="https://img.shields.io/badge/python-3.8%2B-111111?logo=python&logoColor=white" alt="python"> <img src="https://img.shields.io/badge/Claude%20Code-skill-111111?logo=anthropic&logoColor=white" alt="Claude Code skill"></p>
<p align="center"><img src="assets/hero.png" alt="email-reply"></p>
## What it does
Drafts a reply to an email in the user's own voice, learned from a sample of their past emails: answers every question asked, leads with the answer, states the next step and its date, and stays short. Flags anything that needs a decision as a [DECIDE: ...] marker instead of guessing, and runs a checker that compares the draft with the incoming email. Use when someone says "reply to this email", "draft a reply", "answer this email", "write back to", "respond to this message", or pastes an email and asks what to say.

## How it works
1. **Read the incoming email twice.** First for the content. Second for every question, every request and every deadline. List them in order, one per line. A request such as "please confirm" counts as a question.
2. **Read the voice sample** if one is given. Note the greeting, the sign-off, the average sentence length, and whether the writer opens with the answer. Use `references/voice-from-samples.md`.
3. **Collect the facts** the answers need from the user's notes. If a fact is missing, mark it `[MISSING: ...]` and do not fill it in.
4. **Decide the shape** of the reply: yes or no answers, options to choose between, a deadline, or a decision the user must make. Use the patterns in `references/reply-patterns.md`.
5. **Write the draft** with the answer first, the other answers in question order, one next step with a date, and the sign-off from the voice sample.
6. **Mark every decision.** Any price, discount, waiver, refund, exception, contract term or approval goes in `[DECIDE: what must be decided, by whom]`. Never write a commitment the user has not made.
7. **Check and fix.** Save the incoming email as `incoming.txt` and the draft as `draft.txt`. Optionally save a voice sample as `voice.txt`. Run `python -I scripts/check_reply.py --incoming incoming.txt --draft draft.txt --voice voice.txt`. Fix every FAIL. Decide each WARN and write down why you kept it. Run again until there are no FAILs and the score is at least 90.
8. **Return the draft** with the checker output, and the list of `[DECIDE]` and `[MISSING]` markers the user must clear before sending.

## Install
```sh
git clone https://github.com/mrigankad/email-reply ~/.claude/skills/email-reply
```
Restart Claude Code, then ask for it by name or run `/email-reply`.

## Check the output
Every run ends with a checker pass. You can also run it yourself, no dependencies:
```sh
python scripts/check_reply.py scripts/examples/draft.bad.txt
```

## The rules (15)
| # | Rule |
|---|---|
| 1 | Answer first |
| 2 | Every question gets an answer |
| 3 | A request is a question |
| 4 | Leave out the banned openers |
| 5 | One next step, with a date |
| 6 | Decisions become markers |
| 7 | Do not guess a fact |
| 8 | Keep it short |
| 9 | Match the voice sample |
| 10 | Do not thank for the email at the top |
| 11 | Say what you cannot answer |
| 12 | Do not promise what the user has not decided |
| 13 | Answer the sender's own words |
| 14 | Use the sample for format, not content |
| 15 | Short is a finished draft, not a shortened one |

Full rules with examples are in [SKILL.md](SKILL.md).

## Repo layout
| Path | What |
|---|---|
| `SKILL.md` | the skill Claude loads |
| `references/phrases-and-markers.md` | phrases and markers |
| `references/reply-patterns.md` | reply patterns |
| `references/voice-from-samples.md` | voice from samples |
| `scripts/check_reply.py` | output checker |

## Part of a set
One of a family of Claude Code skills that ship with a checker and a designed README. See also [humanize](https://github.com/mrigankad/humanize).

## Contributing
See [CONTRIBUTING.md](CONTRIBUTING.md).

## License
[MIT](LICENSE)

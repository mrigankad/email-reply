#!/usr/bin/env python3
"""Lint a draft email reply against the email it answers.

Usage:
    python check_reply.py --incoming incoming.txt --draft draft.txt
    python check_reply.py --incoming incoming.txt --draft draft.txt --voice sample.txt
    python check_reply.py --incoming incoming.txt --draft draft.txt --max-words 120

Checks: every question or request in the incoming email is addressed by the
draft (keyword overlap), the draft leads with an answer, no banned opener,
length against a word limit, a next step with a date, decision words flagged
as [DECIDE: ...] markers, numbers in the draft that are not in the incoming
email, and sentence length against a voice sample when one is given.

Exit code is always 0. The report prints OK, WARN and FAIL lines and a score.
Score: OK counts 1, WARN counts 0.5, FAIL counts 0, divided by all checks.
"""
import argparse
import re

BANNED_OPENERS = [
    "i hope this email finds you well",
    "i hope this finds you well",
    "i hope you are doing well",
    "i hope you're doing well",
    "i hope you are well",
    "i hope you're well",
    "hope you are doing well",
    "hope you had a great",
    "i trust this email finds you well",
]
SOFT_OPENERS = [
    "thanks for reaching out",
    "thank you for reaching out",
    "thank you for your email",
    "thanks for your email",
    "thanks for your patience",
    "i wanted to circle back",
    "just following up",
    "just checking in",
    "as per my last email",
    "per my previous email",
]
GREETING = re.compile(r"^(hi|hello|hey|dear|good (morning|afternoon|evening))\b", re.I)
QUESTION_START = re.compile(
    r"^(what|when|where|which|who|whom|whose|why|how|do|does|did|can|could|would|"
    r"will|is|are|should|may|shall|have|has|was|were)\b", re.I)
REQUEST = re.compile(
    r"(please|let me know|can you|could you|would you|will you|confirm|send|share|"
    r"tell me|tell us|need you|need your|respond|reply|propose|suggest|provide|revert)", re.I)
COMMITMENT = re.compile(
    r"(?i)(\bwaive[ds]?\b|\bwaiving\b|\bguarantee\b|\bagree to\b|\bwe agree\b|\bi agree\b|"
    r"\b(we|i) (can|will) offer\b|\bapprove[ds]?\b|\brefund\b|\bno charge\b|"
    r"\bfree of charge\b|\bcredit note\b|\b\d+(\.\d+)? ?(%|percent) (off|discount)\b|"
    r"\b(give|offer|apply|take) (you |a |an |the |\d+ )*(discount|credit)\b)")
NEGATION = re.compile(r"(?i)\b(no|not|without|never|nothing)\b")
NEXT_STEP = re.compile(
    r"(?i)\b(next step|i will|i'll|we will|we'll|i can|send you|will send|will share|"
    r"will confirm|will come back|book|schedule|call|meet|by|before|until|no later than)\b")
DATE = re.compile(
    r"(?i)(\b(mon|tue|tues|wed|thu|thur|thurs|fri|sat|sun)[a-z]*\b"
    r"|\b(jan|feb|mar|apr|may|jun|jul|aug|sep|sept|oct|nov|dec)[a-z]*\.?\s+\d{1,2}\b"
    r"|\b\d{1,2}(st|nd|rd|th)?\s+(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\b"
    r"|\b\d{4}-\d{2}-\d{2}\b|\b\d{1,2}(:\d{2})?\s?(am|pm)\b"
    r"|\b(today|tomorrow|tonight|this week|next week|end of (the )?(day|week|month))\b)")
STOP = set("""about above after again against also another because been before being
below between both could doing down during each from further have having here into
itself just more most must only other over same should some such than that their
them then there these they this those through under until very were what when where
which while will with would your yours please thanks thank hello hope like want need
know make sure can does done been also email reply regards best team there""".split())


class Report:
    def __init__(self):
        self.rows = []

    def add(self, status, msg):
        self.rows.append((status, msg))

    def score(self):
        total = len(self.rows)
        if not total:
            return 0
        ok = sum(1 for s, _ in self.rows if s == "OK")
        warn = sum(1 for s, _ in self.rows if s == "WARN")
        return round(100 * (ok + 0.5 * warn) / total)


def sentences(text):
    parts = re.split(r"(?<=[.?!])\s+|\n+", text)
    return [p.strip() for p in parts if p and p.strip()]


def words(text):
    return re.findall(r"[a-z][a-z'\-]*", text.lower())


def keywords(text):
    return [w for w in words(text) if len(w) >= 4 and w not in STOP]


def incoming_questions(text):
    out = []
    for s in sentences(text):
        low = s.lower()
        if GREETING.match(s) or len(s) < 3:
            continue
        if s.endswith("?") or QUESTION_START.match(low) or REQUEST.search(low):
            out.append(s)
    return out


def first_sentence(text):
    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    body = [ln for ln in lines if not GREETING.match(ln) or len(ln.split()) > 4]
    return body[0] if body else ""


def check(incoming, draft, voice, max_words, rep):
    if not draft.strip():
        rep.add("FAIL", "draft is empty")
        return

    # 1. Every question or request is addressed.
    questions = incoming_questions(incoming)
    if not questions:
        rep.add("OK", "incoming email has no question or request")
    draft_prefixes = {w[:5] for w in words(draft)}
    for q in questions:
        kws = keywords(q)
        if not kws:
            rep.add("WARN", f"cannot check by keyword, read it yourself: '{q[:60]}'")
            continue
        hit = sum(1 for w in kws if w[:5] in draft_prefixes)
        cover = hit / len(kws)
        label = f"'{q[:60]}'"
        if cover >= 0.5:
            rep.add("OK", f"question addressed ({hit}/{len(kws)} keywords): {label}")
        elif cover >= 0.25:
            rep.add("WARN", f"question partly addressed ({hit}/{len(kws)} keywords), check by hand: {label}")
        else:
            rep.add("FAIL", f"question not addressed ({hit}/{len(kws)} keywords): {label}")

    # 2. Leads with the answer.
    lead = first_sentence(draft)
    low_lead = lead.lower()
    if any(low_lead.startswith(o) for o in BANNED_OPENERS):
        rep.add("FAIL", f"banned opener: '{lead[:60]}'")
    elif any(o in low_lead for o in SOFT_OPENERS) or re.match(r"(?i)^(thanks|thank you)\b", lead):
        rep.add("WARN", f"first line is a preamble, lead with the answer: '{lead[:60]}'")
    else:
        rep.add("OK", "first line leads with content, not a preamble")
    low = draft.lower()
    for o in BANNED_OPENERS:
        if o in low and not low_lead.startswith(o):
            rep.add("FAIL", f"banned phrase in draft: '{o}'")
    for o in SOFT_OPENERS:
        if o in low and o not in low_lead:
            rep.add("WARN", f"soft filler in draft: '{o}'")

    # 3. Length.
    n = len(words(draft))
    if n > max_words * 1.5:
        rep.add("FAIL", f"draft is {n} words, limit is {max_words}")
    elif n > max_words:
        rep.add("WARN", f"draft is {n} words, limit is {max_words}")
    else:
        rep.add("OK", f"draft is {n} words (limit {max_words})")

    # 4. Next step with a date.
    has_step = bool(NEXT_STEP.search(draft))
    has_date = bool(DATE.search(draft))
    if has_step and has_date:
        rep.add("OK", "next step with a date")
    elif has_step:
        rep.add("WARN", "next step has no date")
    else:
        rep.add("FAIL", "no next step: say what happens next and by when")

    # 5. Commitments on price or terms need a decision, not a guess.
    markers = re.findall(r"\[DECIDE[^\]]*\]", draft, flags=re.I)
    for m in markers:
        rep.add("WARN", f"unresolved decision, resolve before sending: {m[:70]}")
    commits = []
    for m in COMMITMENT.finditer(draft):
        before = draft[max(0, m.start() - 25):m.start()]
        if not NEGATION.search(before):
            commits.append(m.group(0))
    if commits and not markers:
        rep.add("FAIL", f"draft commits to terms that need a decision ({commits[0]}), wrap it in [DECIDE: ...]")
    elif not commits:
        rep.add("OK", "no commitment on price or terms without a decision")

    # 6. Numbers not in the incoming email.
    src_nums = set(re.findall(r"\d+(?:[.,]\d+)?", incoming))
    new_nums = sorted({x for x in re.findall(r"\d+(?:[.,]\d+)?", draft) if x not in src_nums})
    if new_nums:
        rep.add("WARN", f"numbers in the draft not in the incoming email, confirm each: {', '.join(new_nums[:8])}")
    else:
        rep.add("OK", "every number in the draft appears in the incoming email")

    # 7. Voice match against a sample, when given.
    if voice is not None:
        vs = [len(words(s)) for s in sentences(voice) if words(s)]
        ds = [len(words(s)) for s in sentences(draft) if words(s)]
        if vs and ds:
            v_avg = sum(vs) / len(vs)
            d_avg = sum(ds) / len(ds)
            if d_avg > 1.6 * v_avg:
                rep.add("WARN", f"sentences average {d_avg:.0f} words, the voice sample averages {v_avg:.0f}")
            else:
                rep.add("OK", f"sentence length {d_avg:.0f} words, voice sample {v_avg:.0f}")
        if GREETING.match(voice.strip()) and not GREETING.match(draft.strip()):
            rep.add("WARN", "the voice sample opens with a greeting, the draft does not")


def read(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def main():
    ap = argparse.ArgumentParser(description="Lint a draft email reply against the incoming email.")
    ap.add_argument("--incoming", required=True, help="text file with the email being answered")
    ap.add_argument("--draft", required=True, help="text file with the draft reply")
    ap.add_argument("--voice", default=None, help="optional text file with a sample of the user's own email")
    ap.add_argument("--max-words", type=int, default=150, help="word limit for the draft (default 150)")
    try:
        args = ap.parse_args()
    except SystemExit:
        return 0

    rep = Report()
    try:
        incoming = read(args.incoming)
        draft = read(args.draft)
        voice = read(args.voice) if args.voice else None
        check(incoming, draft, voice, args.max_words, rep)
    except OSError as exc:
        rep.add("FAIL", f"cannot read input: {exc}")

    for status, msg in rep.rows:
        print(f"{status:<4} {msg}")
    counts = {k: sum(1 for s, _ in rep.rows if s == k) for k in ("OK", "WARN", "FAIL")}
    print(f"\nScore: {rep.score()}/100 (OK {counts['OK']}, WARN {counts['WARN']}, FAIL {counts['FAIL']})")
    return 0


if __name__ == "__main__":
    main()

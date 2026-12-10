"""Assemble mock papers to the 7262 Component 1 structure, the way AQA prints the paper:

  Section A (25 marks): one essay question for every List A play – the candidate answers one.
  Section B (30 marks): one three-part extract question (3 x 10) for every List B play – the candidate answers one.
  Section C (25 marks): four live-theatre questions on different production elements – the candidate answers one.

The candidate answers three questions for 80 marks.  Each set takes the least-used question for every play (ties broken
by a seeded shuffle), so sets differ and are reproducible."""
import random
from collections import Counter
from bank.topics import BY_SLUG, PAPERS, SECTIONS, LIST_A, LIST_B, LIVE

SEC = {s["n"]: s for s in SECTIONS}


def sec(q):
    return BY_SLUG[q.topic]["module"]


def eligible(q, paper):
    return sec(q) in PAPERS[paper]["sections"]


def units(questions):
    return list(questions)


def least_used(pool, used, rng):
    if not pool:
        return None
    pool = pool[:]
    rng.shuffle(pool)
    return min(pool, key=lambda q: used[q.id])


def assemble(paper, n, questions, used, option=None, seed=0):
    rng = random.Random(7262 + 100 * paper + n + seed)
    qs, sections, ok = [], [], True
    sa = [least_used([q for q in questions if q.kind == "a" and q.topic == t], used, rng) for t in LIST_A]
    sb = [least_used([q for q in questions if q.kind == "b" and q.topic == t], used, rng) for t in LIST_B]
    sc, seen = [], set()
    for q in sorted([q for q in questions if q.kind == "c"], key=lambda q: (used[q.id], rng.random())):
        if q.topic not in seen and len(sc) < 4:
            sc.append(q)
            seen.add(q.topic)
    sc.sort(key=lambda q: LIVE.index(q.topic))
    for head, sel in (("Section A: Drama through the ages – answer one question", sa),
                      ("Section B: 20th and 21st century drama – answer all three parts of one question", sb),
                      ("Section C: Live theatre production – answer one question", sc)):
        sel = [q for q in sel if q]
        if not sel:
            ok = False
        sections.append((head, len(qs)))
        qs += sel
    for x in qs:
        used[x.id] += 1
    printed = sum(q.marks for q in qs)
    d = round(sum(q.d for q in qs) / max(1, len(qs)))
    topics = sorted({q.topic for q in qs}, key=lambda t: BY_SLUG[t]["order"])
    return {"id": f"P{paper}-{n:02d}", "paper": paper, "n": n, "questions": qs, "mcqs": [], "essays": [], "skeleton": None,
            "marks": PAPERS[paper]["marks"] if ok else 0, "printed": printed, "sections": sections,
            "option": None, "d": max(1, min(5, d)), "topics": topics, "ok": ok}

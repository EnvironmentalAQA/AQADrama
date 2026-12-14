"""Static HTML site generator.  All interactivity (progress, quick checks, filters, exam timer, quick-fire, search,
paper builder) is in site/app.js; state lives in localStorage, so the site works from plain files with no server.
Maths is typeset in the browser by KaTeX (auto-render on \\( \\) and \\[ \\])."""
import html as H, json, re
from bank.topics import TOPICS, BY_SLUG, SECTIONS, PAPERS, OPTION_NAME, OPTION_GROUP
from . import markup, figures
from .model import T, C, P, Q, M, Note
from .pdf import split_ms, mark_label, graded

DL = {1: "Foundation", 2: "Core", 3: "Standard", 4: "Hard", 5: "Stretch"}
DG = {1: "grade E–D", 2: "grade C", 3: "grade B", 4: "grade A", 5: "grade A*"}
FAVICON = '<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 32 32%22%3E%3Crect width=%2232%22 height=%2232%22 rx=%227%22 fill=%22%238e2c48%22/%3E%3Cg transform=%22translate(4 4)%22 fill=%22none%22 stroke=%22%23fff%22 stroke-width=%222.1%22 stroke-linecap=%22round%22 stroke-linejoin=%22round%22%3E%3Cpath d=%22M2.8 3.5h9.4v6.6a4.7 4.7 0 0 1-9.4 0z%22/%3E%3Cpath d=%22M5.4 7.4h.01M9.6 7.4h.01%22 stroke-width=%222.4%22/%3E%3Cpath d=%22M5.6 10.6c.9 1 2.3 1 3.2 0%22/%3E%3Cpath d=%22M14.6 9.6h6.6v6.4a4.7 4.7 0 0 1-9.4 0v-1.4%22/%3E%3Cpath d=%22M15.4 13.2h.01M18.6 13.2h.01%22 stroke-width=%222.4%22/%3E%3Cpath d=%22M15.4 17.4c.9-1 2.3-1 3.2 0%22/%3E%3C/g%3E%3C/svg%3E">'
LOGO = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M2.8 3.5h9.4v6.6a4.7 4.7 0 0 1-9.4 0z"/><path d="M5.4 7.4h.01M9.6 7.4h.01" stroke-width="2.4"/><path d="M5.6 10.6c.9 1 2.3 1 3.2 0"/><path d="M14.6 9.6h6.6v6.4a4.7 4.7 0 0 1-9.4 0v-1.4"/><path d="M15.4 13.2h.01M18.6 13.2h.01" stroke-width="2.4"/><path d="M15.4 17.4c.9-1 2.3-1 3.2 0"/></svg>'  # subject icon, shared with the Stanley Studying Section hub
SERIES_ORDER = ["JUN25", "JUN24", "JUN23", "JUN22", "NOV21", "NOV20", "JUN19", "JUN18", "JUN17", "SPEC2", "SPEC"]
PAPER_NAME = {"1": "Component 1"}
KATEX = ('<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css">'
         '<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>'
         '<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js"></script>')


def esc(s):
    return H.escape(s or "", quote=True)


def fmt(s):
    return markup.html(s)


def series_name(s):
    if s.startswith("SPEC"):
        return "Specimen" + (" (set 2)" if s == "SPEC2" else "")
    return {"JUN": "June ", "NOV": "November "}[s[:3]] + "20" + s[3:]


def diff(d, label=True):
    dots = "".join(f'<i class="{"on" if i <= d else ""}"></i>' for i in range(1, 6))
    return f'<span class="diff d{d}" title="Difficulty {d}/5 – {DL[d]} ({DG[d]})">{dots}' + (f" {DL[d]}" if label else "") + "</span>"


def ppills(papers):
    return "".join(f'<span class="ppill p{p}">P{p}</span>' for p in papers)


def page(title, body, depth=0, active="", hero="", extra_head=""):
    r = "../" * depth
    nav = [("index.html", "Topics", "topics"), ("notes.html", "Notes", "notes"), ("past.html", "Past papers", "past"), ("mocks.html", "Mock papers", "mocks"),
           ("builder.html", "Build a paper", "builder"), ("component2.html", "Component 2", "c2"), ("component3.html", "Component 3", "c3"),
           ("technique.html", "Exam technique", "technique"),
           ("practice.html", "Quick-fire", "practice"), ("search.html", "Search", "search"), ("spec.html", "Specification", "spec")]
    links = "".join(f'<a href="{r}{u}" class="{"on" if k == active else ""}">{t}</a>' for u, t, k in nav)
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8">{FAVICON}<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)} · AQA A-level Drama and Theatre</title><link rel="stylesheet" href="{r}style.css">{KATEX}{extra_head}<script src="{r}app.js"></script><script src="{r}automark.js" data-subject="AQA A-level Drama and Theatre" defer></script><script src="/StanleyStudyingSection/account.js" defer></script></head>
<body><header class="top"><div class="wrap"><a class="brand" href="{r}index.html">{LOGO}<span>AQA Drama and Theatre · 7262</span></a>
<nav class="main">{links}<button class="tbtn" id="themebtn" title="Light / dark">◐</button></nav></div></header>
{hero}<main><div class="wrap">{body}</div></main>
<footer><div class="wrap">Revision site for AQA A-level Drama and Theatre (7262). Practice questions, notes, mock papers and mark schemes on this site are original,
written to the AQA specification; they are not AQA material, and no set-play text is reproduced (use your own clean copy of each play). Real past papers, mark schemes and examiners' reports are © AQA and are linked for
private revision; the originals are free at <a href="https://www.aqa.org.uk/subjects/drama/a-level/drama-and-theatre-7262/assessment-resources">aqa.org.uk</a>.
Difficulty ratings are estimates.</div></footer></body></html>"""


def hero(title, sub, crumbs=None, pills=""):
    cr = ('<div class="crumbs">' + " / ".join(f'<a href="{u}">{esc(t)}</a>' for u, t in crumbs) + "</div>") if crumbs else ""
    return f'<section class="hero small"><div class="wrap">{cr}<h1>{title}</h1><p>{sub}</p>{pills}</div></section>'


# ----------------------------------------------------------------------------- figures
def fig_html(f, r):
    if isinstance(f, T):
        head = "".join(f"<th>{fmt(h)}</th>" for h in f.header)
        rows = "".join("<tr>" + "".join(f'<td class="{"blank" if f.blank and not c else ""}">{fmt(c)}</td>' for c in row) + "</tr>" for row in f.rows)
        cap = f"<figcaption>{fmt(f.caption)}</figcaption>" if f.caption else ""
        return f'<figure>{cap}<table class="dt"><tr>{head}</tr>{rows}</table></figure>'
    rr = figures.render(f)
    cap = f"<figcaption>{fmt(f.caption)}</figcaption>" if f.caption else ""
    return f'<figure>{cap}<span class="paperbg"><img src="{r}fig/{rr["svg"]}" width="{min(rr["w"], 620)}" alt="graph" loading="lazy"></span></figure>'


def figs_html(figs, r):
    return "".join(fig_html(f, r) for f in figs)


# ----------------------------------------------------------------------------- bank questions
def part_html(p: P, r):
    ext = '<span class="ext" title="Extended response">extended response</span>' if p.ext else ""
    mk = f'<span class="mk">[{p.marks} mark{"s" if p.marks != 1 else ""}]</span>'
    out = f'<div>{mk}{fmt(p.text)}{ext}<span class="pd">{diff(p.d, False)}</span></div>' + figs_html(p.figs, r)
    if p.after:
        out += f"<div>{fmt(p.after)}</div>"
    if p.unit is not None:
        out += f'<div class="ansline calc"><span></span><span>{fmt(p.unit)}</span></div>'
    return out


def lab(n, j=None):
    return f"{n:02d}" + (f".{j}" if j is not None else "")


def parts_html(q: Q, r, n=1):
    one = len(q.parts) == 1
    return "".join(f'<div class="part"><div class="lab">{lab(n, None if one else j)}</div><div>{part_html(p, r)}</div></div>' for j, p in enumerate(q.parts, 1))


def ms_part(label, p: P):
    from .model import split_levels
    levels, content, other = split_levels(p.ms)
    if levels:
        lv_rows = "".join(f'<div class="lvl"><b>Level {n} ({lo}–{hi})</b> {fmt(t)}</div>' for n, lo, hi, t in levels)
        cont = "".join(f'<div class="pt"><span class="tk">AO{ao}</span><span>{fmt(t)}</span></div>' for ao, t in content)
        cells = f'<div class="anyn">Marked by levels: choose the level that best fits the whole answer, then the mark within it.</div>{lv_rows}'
        if cont:
            cells += f'<div class="anyn" style="margin-top:6px">Possible content:</div>{cont}'
        g = "".join(f"<div>{fmt(x)}</div>" for x in other)
        return f'<tr><td class="ql">{label}</td><td>{cells}</td><td class="mk">{p.marks}</td><td class="guide">{g}</td></tr>'
    pts, guide = split_ms(p.ms)
    cells = []
    if p.answer:
        cells.append(f'<div class="anyn">Correct answer: {fmt(p.answer)} → {p.marks} mark{"s" if p.marks > 1 else ""}</div>')
        pts = pts[1:] if p.marks > 1 else []
        if pts:
            cells.append('<div class="anyn">Otherwise, credit working:</div>')
    elif len(pts) > p.marks and not graded(p):
        cells.append(f'<div class="anyn">Any {p.marks} from:</div>')
    cells += [f'<div class="pt"><span class="tk">✓</span><span>{fmt(s)}</span></div>' for s in pts]
    g = "".join(f"<div>{fmt(x)}</div>" for x in guide)
    return f'<tr><td class="ql">{label}</td><td>{"".join(cells)}</td><td class="mk">{mark_label(p)}</td><td class="guide">{g}</td></tr>'


def ms_html(q: Q, n=1):
    rows = "".join(ms_part(lab(n, None if len(q.parts) == 1 else j), p) for j, p in enumerate(q.parts, 1))
    return (f'<details class="ms"><summary>Mark scheme</summary><table class="mst"><tr><th>Question</th><th>Answers (click a point to tick it)</th>'
            f'<th>Mark</th><th>Comments</th></tr>{rows}<tr><td></td><td><b>Total</b></td><td class="mk">{q.marks}</td><td></td></tr></table></details>')


def qtypes(q: Q):
    ty = {"structured"}
    if any(p.unit is not None or p.answer for p in q.parts):
        ty.add("calc")
    if q.ext_marks:
        ty.add("ext")
    if q.kind:
        ty.add(q.kind)
    return " ".join(sorted(ty))


def question_html(q: Q, label, r, n=None, exam=False, link=True):
    topics = [q.topic] + q.also
    tags = "".join(f'<a class="tagt" href="{r}topic/{t}.html">{BY_SLUG[t]["code"]} {esc(BY_SLUG[t]["name"])}</a>' for t in topics) if link else ""
    st = ('<span class="stbtns"><button data-v="1" title="Needs more work">Needs work</button><button data-v="2" title="I can do this">Secure</button></span>'
          if not exam else "")
    title = f" – {esc(q.title)}" if q.title else ""
    kn = {"a": "Section A · 25-mark essay", "b": "Section B · extract question", "c": "Section C · live theatre"}.get(q.kind)
    kind = f' <span class="ext">{kn}</span>' if kn else ""
    intro = f"<div>{fmt(q.intro)}</div>" if q.intro else ""
    num = n or 1
    markin = f'<div class="markin">Marks awarded <input type="number" min="0" max="{q.marks}" data-q="{esc(q.id)}"> / {q.marks}</div>' if exam else ""
    return (f'<article class="q" id="{esc(q.id)}" data-id="{esc(q.id)}" data-d="{q.d}" data-ty="{qtypes(q)}">'
            f'<div class="qh"><div><span class="num">{label}{title}</span>{kind} <span class="meta">{q.marks} marks · {esc(q.id)}</span></div>'
            f'<div class="right">{diff(q.d)}{st}</div></div>{tags and f"<div>{tags}</div>"}{intro}{figs_html(q.figs, r)}'
            f'{parts_html(q, r, num)}{ms_html(q, num)}{markin}</article>')


def mcq_html(m: M, label, r, exam=False):
    opts = "".join(f'<button class="opt" data-l="{L}"><b>{L}</b><span>{fmt(o)}</span></button>' for L, o in zip("ABCD", m.options))
    st = "" if exam else '<span class="stbtns"><button data-v="1">Needs work</button><button data-v="2">Secure</button></span>'
    return (f'<article class="q mcq" id="{esc(m.id)}" data-id="{esc(m.id)}" data-d="{m.d}" data-ans="{m.answer}" data-ty="mcq">'
            f'<div class="qh"><div><span class="num">{label}</span> <span class="meta">1 mark · {esc(m.id)}</span></div>'
            f'<div class="right">{diff(m.d)}{st}</div></div>'
            f'<div>{fmt(m.stem)}</div>{figs_html(m.figs, r)}<div class="opts">{opts}</div><div class="fb"><b>Answer: {m.answer}.</b> {fmt(m.why)}</div></article>')


# ----------------------------------------------------------------------------- real AQA questions
def _doc(r, n):
    """Link to an official PDF: copied ones live in official/, old-specification ones link to their source."""
    return n if str(n).startswith("http") else f"{r}official/{n}"


def past_label(it):
    if it.get("legacy"):
        return it["legacy"]
    opt = f" · Topic: {it['option']}" if it.get("option") else ""
    return f"{series_name(it['series'])} · {PAPER_NAME[it['paper']]}{opt} · Question {it['q']:02d}"


def past_html(it, r, show_topics=True):
    tags = "".join(f'<a class="tagt" href="{r}topic/{t}.html">{BY_SLUG[t]["code"]} {esc(BY_SLUG[t]["name"])}</a>' for t in it["topics"]) if show_topics else ""
    parts = ""
    pt = [(s["part"], s.get("topic")) for s in it["subs"] if s.get("part") is not None]
    if pt and show_topics:
        parts = '<div class="partlist">' + " · ".join(f"{it['q']:02d}.{p} {BY_SLUG[t]['code'] if t else '–'}" for p, t in pt) + "</div>"
    ms_link = f'<a class="btn ghost sm" href="{_doc(r, it["ms"])}#page={it.get("ms_page") or 1}" target="_blank">MS PDF p.{it.get("ms_page") or 1}</a>' if it.get("ms") else ""
    er_link = f'<a class="btn ghost sm" href="{r}official/{it["er"]}" target="_blank">Examiners\' report</a>' if it.get("er") else ""
    if it.get("key"):
        msb = '<button class="btn sm showms-btn">Show answer</button>'
        msimg = f'<div class="msimg keyans">Answer: <b>{it["key"]}</b> (1 mark)</div>'
    else:
        msb = '<button class="btn sm showms-btn">Mark scheme</button>' if it.get("ms_img") else ""
        msimg = f'<div class="msimg crop"><img data-src="{r}past/{it["ms_img"]}" alt="mark scheme"></div>' if it.get("ms_img") else ""
    img = f'<div class="crop"><img src="{r}past/{it["img"]}" alt="{esc(past_label(it))}" loading="lazy"></div>' if it.get("img") else ""
    kind = ' <span class="ext">multiple choice</span>' if it.get("key") else ""
    return (f'<article class="q past" id="{esc(it["id"])}" data-id="{esc(it["id"])}" data-d="{it["diff"]}" data-ty="past{" mcq" if it.get("key") else ""}">'
            f'<div class="qh"><div><span class="num">{esc(past_label(it))}</span>{kind} <span class="meta">{it["marks"]} mark{"s" if it["marks"] != 1 else ""}</span></div>'
            f'<div class="right">{diff(it["diff"])}<span class="stbtns"><button data-v="1">Needs work</button><button data-v="2">Secure</button></span></div></div>'
            f'{tags and f"<div>{tags}</div>"}{parts}{img}<div class="acts">{msb}'
            f'<a class="btn ghost sm" href="{_doc(r, it["qp"])}#page={it["page"]}" target="_blank">Question paper p.{it["page"]}</a>{ms_link}{er_link}</div>{msimg}</article>')


# ----------------------------------------------------------------------------- shared bits
def filters(scope, types=True):
    ds = "".join(f'<label><input type="checkbox" name="d" value="{d}" checked>{diff(d, False)} {DL[d]}</label>' for d in range(1, 6))
    ty = ('<select name="ty"><option value="">All types</option><option value="a">Section A essays</option><option value="b">Section B extract questions</option><option value="c">Section C live theatre</option>'
          '<option value="mcq">Multiple choice</option></select>') if types else ""
    return (f'<div class="filters" data-scope="{scope}"><div class="grp"><b>Difficulty</b>{ds}</div><div class="grp">{ty}'
            '<select name="st"><option value="">Any status</option><option value="0">Not tried</option><option value="1">Needs work</option><option value="2">Secure</option></select>'
            '<input type="search" placeholder="Filter by keyword"> <span class="count muted small"></span></div></div>')


def notes_html(n: Note):
    if not n:
        return '<p class="muted">Notes for this topic are being written.</p>'
    out = '<div class="notes">'
    for head, bullets in n.sections:
        out += f"<h3>{fmt(head)}</h3><ul>" + "".join(f"<li>{fmt(b)}</li>" for b in bullets) + "</ul>"
    if n.keys:
        out += '<h3>Key equations and terms</h3><div class="keys">' + "".join(f"<div><b>{fmt(k)}</b>{fmt(v)}</div>" for k, v in n.keys) + "</div>"
    for qtext, steps in n.examples:
        out += (f'<div class="worked"><div class="wq"><b>Worked example.</b> {fmt(qtext)}</div><details><summary>Solution</summary><ol>'
                + "".join(f"<li>{fmt(s)}</li>" for s in steps) + "</ol></details></div>")
    if n.mistakes:
        out += '<div class="mist"><b>Where marks are lost</b><ul>' + "".join(f"<li>{fmt(x)}</li>" for x in n.mistakes) + "</ul></div>"
    return out + "</div>"


# ----------------------------------------------------------------------------- pages
def topic_page(t, qs, ms, past, note, pdfs):
    r = "../"
    pills = f'<span class="pill">Component 1 · Section {esc(SECTIONS[t["module"]]["letter"])}</span>' if t["module"] < 3 else '<span class="pill">Component 1 · every section</span>'
    hero_ = hero(f'{t["code"]} {esc(t["name"])}', esc(t["section"]), [(r + "index.html", "Topics")], pills)
    ids = [q.id for q in qs] + [m.id for m in ms] + [it["id"] for it in past]
    spec = f'<div class="card mod mod-{t["module"]}"><b>What the specification requires</b><p style="margin:6px 0 0">{fmt(t["summary"])}</p></div>'
    dl = ('<p class="small" style="margin-top:12px">Printable: ' + " · ".join(f'<a href="{r}{u}">{esc(nm)}</a>' for nm, u in pdfs) + " · " if pdfs else '<p class="small" style="margin-top:12px">')
    dl += f'<a href="{r}practice.html?topic={t["slug"]}">Quick-fire this topic</a></p>'
    prog = f'<div data-ids="{" ".join(ids)}" style="margin-top:8px"><span class="prog small muted"></span><div class="bar"><i></i></div></div>'
    tabs = (f'<div class="tabs"><button data-p="tn" class="on">Notes</button><button data-p="tq">Practice questions<span class="n">{len(qs)}</span></button>'
            f'<button data-p="tm">Quick checks<span class="n">{len(ms)}</span></button>'
            f'<button data-p="tp">Real AQA questions<span class="n">{len(past)}</span></button></div>')
    p1 = filters("tq") + "".join(question_html(q, f"Question {i}", r) for i, q in enumerate(qs, 1)) if qs else '<p class="muted">No practice questions yet.</p>'
    p2 = filters("tm", types=False) + "".join(mcq_html(m, f"Check {i}", r) for i, m in enumerate(ms, 1)) if ms else '<p class="muted">No multiple-choice questions yet.</p>'
    p3 = (filters("tp", types=True) + '<p class="small muted">Every AQA 7262 question on this topic (the specimen paper and November 2020 to June 2025), '
          'newest first. Difficulty comes from what the examiners\' report says about how '
          'students did, together with the demand of the question.</p>' + "".join(past_html(it, r) for it in past)) \
        if past else '<p class="muted">No AQA question in the papers indexed has its main focus here.</p>'
    body = (spec + dl + prog + tabs + f'<div class="panel on" id="tn">{notes_html(note)}</div><div class="panel" id="tq">{p1}</div>'
            f'<div class="panel" id="tm">{p2}</div><div class="panel" id="tp">{p3}</div>')
    return page(f'{t["code"]} {t["name"]}', body, 1, "topics", hero_)


def index_page(counts, per_topic):
    hero_ = ('<section class="hero"><div class="wrap"><h1>AQA A-level Drama and Theatre</h1>'
             '<p>The 7262 written exam organised by set play – all seven List A plays (Section A), all eight List B plays (Section B) and live theatre '
             '(Section C) – with revision notes, exam-style practice questions with level-based mark schemes, every real AQA question sorted by play with '
             'its mark scheme, and full mock papers printed the way AQA prints the paper. Guidance pages cover the two practical components. No play text '
             'is reproduced: work from your own clean copy of each play.</p>'
             f'<span class="pill">{counts["q"]} practice questions</span><span class="pill">{counts["m"]} quick checks</span>'
             f'<span class="pill">{counts["past"]} real AQA questions</span>' + (f'<span class="pill">{counts["old"]} old-spec questions</span>' if counts.get("old") else '') + f'<span class="pill">{counts["mocks"]} mock papers</span></div></section>')
    info = PAPERS[1]
    cards = [f'<div class="card"><span class="ppill p1">Component 1</span><h3 style="margin-top:6px">{info["code"]} · {esc(info["long"])}</h3>'
             f'<p>{info["marks"]} marks · {info["time"]} · {info["pct"]}% of A-level<br><span class="small">{esc(info["layout"])}</span></p><a class="btn sm" href="mocks.html">Mock papers</a> '
             f'<a class="btn ghost sm" href="past.html">Past papers</a></div>',
             '<div class="card"><span class="ppill p2">Component 2</span><h3 style="margin-top:6px">Creating original drama (practical)</h3>'
             '<p>60 marks · 30% of A-level<br><span class="small">A devised piece influenced by a prescribed practitioner: Working notebook (40) and '
             'devised performance (20). Marked by your teacher, moderated by AQA.</span></p><a class="btn sm" href="component2.html">Component 2 guide</a></div>',
             '<div class="card"><span class="ppill p3">Component 3</span><h3 style="margin-top:6px">Making theatre (practical)</h3>'
             '<p>60 marks · 30% of A-level<br><span class="small">Three extracts from three plays; Extract 3 performed (40) with a second practitioner\'s '
             'methods; Reflective report (20). Marked by AQA.</span></p><a class="btn sm" href="component3.html">Component 3 guide</a></div>']
    body = f'<div class="grid g3">{"".join(cards)}</div>'
    body += ('<div class="note" style="margin-top:10px"><b>Rules to remember</b>: answer one question from each section; you must not answer on both '
             '<i>Jerusalem</i> and <i>Brontë</i>; Section C must be on a different play from Sections A and B. The exam is open book – clean, unannotated '
             'copies of your set plays. <b>Difficulty ratings</b>: ' + " · ".join(f"{diff(d)} ≈ {DG[d]}" for d in range(1, 6)) + '.</div>')
    for sec in SECTIONS:
        ts = [t for t in TOPICS if t["module"] == sec["n"]]
        rows = []
        for t in ts:
            c = per_topic[t["slug"]]
            rows.append(f'<a class="trow mod-{sec["n"] * 3 % 13}" href="topic/{t["slug"]}.html" data-ids="{" ".join(c["ids"])}"><span class="code">{t["code"]}</span>'
                        f'<div style="flex:1"><div class="nm">{esc(t["name"])}</div><div class="meta">{c["q"]} questions · {c["m"]} checks · {c["past"]} AQA'
                        f'{" · notes" if c["notes"] else ""} <span class="prog"></span></div><div class="bar"><i></i></div></div></a>')
        body += (f'<div class="modhead mod-{sec["n"] * 3 % 13}"><span class="tag">{esc(sec["letter"])}</span><h2>{esc(sec["name"])}</h2>'
                 f'<span class="pp"></span></div><div class="tlist">{"".join(rows)}</div>')
    return page("Topics", body, 0, "topics", hero_)


PAST_ROWS = {1: [("1", "")]}
DOCS = (("QP", "Question paper"), ("INS", "Insert (extracts)"), ("MS", "Mark scheme"), ("ER", "Examiners' report"))


def past_page(counts_series, files):
    hero_ = hero("Real AQA past papers", "Every public 7262 Component 1 paper – the specimen paper and November 2020 to June 2025 – with its Insert of "
                 "Section B extracts, mark scheme and examiners' report. Open a paper question by question to see each question's play, difficulty and "
                 "mark scheme.")
    body = f'<h2 class="sec" id="p1"><span class="ppill p1">Component 1</span> {PAPERS[1]["code"]} · {esc(PAPERS[1]["long"])}</h2>'
    rows = []
    for s in SERIES_ORDER:
        fs = files.get(("1", s), {})
        if not fs:
            continue
        links = " · ".join(f'<a href="official/{fs[k]}" target="_blank">{n}</a>' for k, n in DOCS if k in fs)
        n = counts_series.get(("1", s), 0)
        rows.append(f'<tr><td><b>{series_name(s)}</b></td><td>{links}</td><td>{f'<a href="paper/1-{s}.html">By question ({n} questions)</a>' if n else '<span class="muted">PDF only</span>'}</td></tr>')
    body += f'<table class="list"><tr><th>Series</th><th>Documents</th><th>Browse</th></tr>{"".join(rows)}</table>'
    body += '<h2 class="sec">Components 2 and 3</h2><table class="list"><tr><th>Series</th><th>Examiners\' reports</th></tr>'
    for s in SERIES_ORDER:
        cells = [f'<a href="official/{files[(c, s)]["ER"]}" target="_blank">Component {c}</a>' for c in ("2", "3") if "ER" in files.get((c, s), {})]
        if cells:
            body += f'<tr><td><b>{series_name(s)}</b></td><td>{" · ".join(cells)}</td></tr>'
    body += "</table>"
    body += ('<p class="note" style="margin-top:18px">June 2020 papers were sat in November 2020 and June 2021 papers in November 2021. AQA publishes '
             'papers from November 2020. Each paper prints a question for every set play; you answer three. The set plays have changed over time – '
             '<i>Jerusalem</i>, <i>Three Sisters</i> and <i>The Convert</i> are newer additions – so older papers have fewer questions. '
             '<a href="official/AQA-7262-SETPLAYS.pdf" target="_blank">AQA\'s set-play notes</a> list the editions questions are set from; the '
             '<a href="official/AQA-7262-SPEC.pdf" target="_blank">specification</a> has the full subject content.</p>')
    return page("Past papers", body, 0, "past", hero_)


def paper_page(items, code, s):
    r = "../"
    title = f"{series_name(s)} · {PAPER_NAME[code]}"
    hero_ = hero(title, "Question by question, with the play, difficulty and mark scheme. Section B extracts are in the Insert linked from the Past papers page.",
                 [(r + "past.html", "Past papers")])
    body = f'<p class="muted">{len(items)} questions printed · you answer one from each section (80 marks)</p>' + filters("pp", True) + '<div id="pp">' + "".join(past_html(it, r) for it in items) + "</div>"
    return page(title, body, 1, "past", hero_)


def mocks_page(mocks):
    hero_ = hero("Mock papers", "Full practice papers printed the way AQA prints Component 1: a Section A question for every List A play, a three-part "
                 "Section B question for every List B play, and four Section C questions. Answer one from each section – 80 marks in 3 hours. "
                 "Section B questions name the extract by act and scene: use your own copy of the play.")
    rows = []
    for mk in mocks:
        rows.append(f'<tr><td><b>Set {mk["n"]:02d}</b></td><td><a href="mock/{mk["id"]}.html">Sit online</a></td>'
                    f'<td><a href="pdf/mock/{mk["id"]}-QP.pdf">Question paper</a> · <a href="pdf/mock/{mk["id"]}-MS.pdf">Mark scheme</a></td>'
                    f'<td>{diff(mk["d"])}</td><td class="small muted">{len(mk["questions"])} questions printed · answer 3 · 80 marks</td>'
                    f'<td class="small" data-score="{mk["id"]}"></td></tr>')
    if not rows:
        rows = ['<tr><td colspan="6" class="muted">The question bank cannot fill this paper yet.</td></tr>']
    body = (f'<h2 class="sec" id="p1"><span class="ppill p1">Component 1</span> {PAPERS[1]["code"]} · {esc(PAPERS[1]["long"])}</h2>'
            f'<table class="list"><tr><th>Set</th><th>Online</th><th>PDF</th><th>Difficulty</th><th>Contents</th><th>Your score</th></tr>{"".join(rows)}</table>')
    body += """<script>document.addEventListener('DOMContentLoaded',()=>document.querySelectorAll('[data-score]').forEach(td=>{const s=LS.get('score:'+td.dataset.score,null);if(s!==null)td.textContent=s+' marks'}))</script>"""
    return page("Mock papers", body, 0, "mocks", hero_)


def mock_page(mk):
    r = "../"
    info = PAPERS[1]
    hero_ = hero(f'Component 1 · Set {mk["n"]:02d}', f'{info["code"]} · {esc(info["long"])} · {info["marks"]} marks · {info["time"]}', [(r + "mocks.html", "Mock papers")])
    bar = (f'<div class="timer"><span class="clock" id="clock"></span><span><button class="btn sm" id="go">Start</button> '
           f'<button class="btn ghost sm" id="reset">Reset</button></span><span class="score" id="score"></span>'
           f'<span><a class="btn ghost sm" href="{r}pdf/mock/{mk["id"]}-QP.pdf">PDF</a> <a class="btn ghost sm" href="{r}pdf/mock/{mk["id"]}-MS.pdf">MS PDF</a></span></div>')
    how = ("Answer three questions: one from Section A, all three parts of one question in Section B, and one from Section C. You must not answer on both "
           "Jerusalem and Brontë; Section C must be on a different play. Write in continuous prose, with sketches where they help. Advised timing: "
           "Section A about 55 minutes, Section B about 1 hour 10 minutes, Section C about 55 minutes.")
    body = bar + (f'<p class="muted" style="text-align:center;margin-top:14px">{how} Open the mark schemes when you finish and enter your marks for the three answers.</p>')
    heads = dict((i, h) for h, i in mk.get("sections", []))
    n = 1
    for i, q in enumerate(mk["questions"]):
        if i in heads:
            body += f'<p class="sechead">{esc(heads[i])}</p>'
        body += question_html(q, f"Question {n:02d}", r, n=n, exam=True)
        n += 1
    body += '<p style="display:none"><button id="revealmcq"></button></p><p class="sechead">END OF QUESTIONS</p>'
    return page(f'Component 1 Set {mk["n"]:02d}', f'<div class="exam" data-id="{mk["id"]}" data-secs="{info["minutes"] * 60}" data-total="{info["marks"]}">{body}</div>',
                1, "mocks", hero_)


def _er_list(c):
    return "".join(f'<li><a href="official/AQA-7262-{c}-ER-{s}.pdf" target="_blank">{series_name(s)} Component {c} examiners\' report</a></li>'
                   for s in ("JUN25", "JUN24", "JUN23", "JUN22"))


def comp2_page():
    hero_ = hero("Component 2: Creating original drama", "Practical, 30% of the A-level, 60 marks, marked by your teacher and moderated by AQA. "
                 '<a style="color:#fff" href="official/AQA-7262-COMP2.pdf" target="_blank">AQA\'s Component 2 guidance (PDF)</a>.')
    body = ('<div class="card"><h3>What you do</h3><p>In a group, you devise an original piece of drama influenced by the work and methods of <b>one prescribed '
            'practitioner</b> (a different one from Component 3), and contribute to it as a performer, designer (lighting, sound, set, costume, puppets) or '
            'director. You document the process in an individual <b>Working notebook</b>.</p></div>')
    body += ('<h2 class="sec">How the 60 marks are split</h2><table class="list"><tr><th>Part</th><th>Marks</th><th>What gets credit</th></tr>'
             '<tr><td><b>Working notebook, Section 1: Rationale and research</b></td><td>20</td><td><ul><li>Your starting point and intentions, and how the '
             'research (the stimulus, the practitioner, live theatre you have seen) shaped them.</li><li>How you applied the practitioner\'s methodology '
             'in early devising.</li></ul></td></tr>'
             '<tr><td><b>Working notebook, Section 2: Development and refinement</b></td><td>20</td><td><ul><li>How the piece developed in rehearsal: '
             'decisions, changes and why they were made.</li><li>A comparison of the final performance with your initial aims.</li></ul></td></tr>'
             '<tr><td><b>Devised performance</b></td><td>20</td><td><ul><li>Your practical contribution in performance: skills, creativity, and how well '
             'the practitioner\'s influence and your intentions come across to the audience.</li></ul></td></tr></table>')
    body += ('<h2 class="sec">The Working notebook</h2><div class="card"><ul><li>Entirely written: 800–1,200 words per section, no more than 3,000 words in total.</li>'
             '<li>Or written with annotated photographs, sketches or cue sheets (up to 20 sides of A4), or with audio/visual recordings, within AQA\'s limits.</li>'
             '<li>Make connections between theory and practice throughout: what you tried, what happened, what you changed and why.</li></ul></div>')
    body += ('<h2 class="sec">Choosing a practitioner</h2><div class="card"><p>Choose from AQA\'s list of prescribed practitioners (specification section 3.5), '
             'which includes, for example, Stanislavski, Brecht, Artaud, Berkoff, Boal, Complicite, DV8, Punchdrunk, Shared Experience, Splendid Productions, '
             'The Paper Birds and 1927, as well as directors and designers. You must study their context, purpose, intentions, working methods and '
             'conventions, and use them visibly in your piece.</p></div>')
    body += ('<h2 class="sec">Doing well</h2><div class="card"><ul><li>Make the practitioner\'s influence visible in the performance, not only described in the notebook.</li>'
             '<li>Record decisions as you go (rehearsal notes, photos, cue sheets) – the notebook is about process.</li>'
             '<li>Designers: your design is assessed, not its construction; make sure it is realised and supports the performers.</li>'
             '<li>Evaluate honestly: what worked, what changed and why.</li></ul></div>')
    body += f'<h2 class="sec">AQA reports</h2><div class="card"><ul>{_er_list(2)}<li><a href="official/AQA-7262-2-EXEMPLAR.pdf" target="_blank">Exemplar Working notebook material</a></li></ul></div>'
    body += '<p class="small muted">Summary written for this site from AQA\'s specification (section 3.2 and the Component 2 guidance). Always follow your school\'s deadlines and AQA\'s current documents.</p>'
    return page("Component 2", body, 0, "c2", hero_)


def comp3_page():
    hero_ = hero("Component 3: Making theatre", "Practical, 30% of the A-level, 60 marks, marked by an AQA visiting examiner. "
                 '<a style="color:#fff" href="official/AQA-7262-COMP3.pdf" target="_blank">AQA\'s Component 3 guidance (PDF)</a>.')
    body = ('<div class="card"><h3>What you do</h3><p>You explore and interpret three extracts (Extract 1, 2 and 3), each from a different play. The methodology '
            'of a prescribed practitioner (different from Component 2) must be applied to <b>Extract 3</b>, which you perform as the final assessed piece as '
            'a performer, designer or director. You write a <b>Reflective report</b> on your interpretation of all three extracts.</p></div>')
    body += ('<h2 class="sec">How the 60 marks are split</h2><table class="list"><tr><th>Part</th><th>Marks</th><th>What gets credit</th></tr>'
             '<tr><td><b>Performance of Extract 3</b></td><td>40</td><td><ul><li>Practical skills as performer, designer or director.</li><li>Interpretation '
             'of the extract that shows the practitioner\'s methodology and communicates your intentions to the audience.</li></ul></td></tr>'
             '<tr><td><b>Reflective report</b></td><td>20</td><td><ul><li>Analysis and evaluation of your interpretations of all three extracts in workshops '
             'and rehearsal: how they were shaped by the genre and style of each play, its social, cultural and historical context and (for Extract 3) the '
             'practitioner.</li><li>How successful the interpretations were in meeting your aims.</li></ul></td></tr></table>')
    body += ('<h2 class="sec">The Reflective report</h2><div class="card"><ul><li>Written: 2,000–2,500 words suggested, 3,000 words at most.</li>'
             '<li>Completed before the final performance of Extract 3 – it reflects on workshopped interpretations, not on the final performance.</li>'
             '<li>Refer to particular moments, lines and choices; explain the reasons and evaluate the results.</li></ul></div>')
    body += ('<h2 class="sec">Doing well</h2><div class="card"><ul><li>Choose extracts with contrasting styles and periods so your interpretations show range.</li>'
             '<li>Apply the practitioner\'s methods in rehearsal and let them shape the final staging of Extract 3.</li>'
             '<li>Know the whole play each extract comes from, so your interpretation fits it.</li>'
             '<li>Designers and directors: make your contribution visible to the examiner in performance.</li></ul></div>')
    body += f'<h2 class="sec">AQA reports</h2><div class="card"><ul>{_er_list(3)}</ul></div>'
    body += '<p class="small muted">Summary written for this site from AQA\'s specification (section 3.3 and the Component 3 guidance). Always follow your school\'s deadlines and AQA\'s current documents.</p>'
    return page("Component 3", body, 0, "c3", hero_)


def technique_page():
    hero_ = hero("Exam technique", "How the 7262 written exam is marked and how to reach the top level.")
    body = ('<div class="card"><h3>Assessment objectives in the written exam</h3><ul>'
            '<li><b>AO3</b> (Sections A and B) – demonstrate knowledge and understanding of how drama and theatre is developed and performed: practical, '
            'creative ideas as a director, performer or designer, informed by context.</li>'
            '<li><b>AO4</b> (Section C) – analyse and evaluate the work of others: the live production you saw.</li></ul></div>')
    body += ('<h2 class="sec">Section A (25 marks, about 55 minutes)</h2><div class="card"><ul>'
             '<li>Answer the question in the role it names (director, performer or designer) and about the number of sections it asks for.</li>'
             '<li>Give a creative overview first – your interpretation of the play and what you want the audience to feel – then specific, practical ideas.</li>'
             '<li>Choose sections that show contrast or development; refer to precise moments (you have a clean copy of the play).</li>'
             '<li>Use context to shape the ideas (for example, the Chorus in an amphitheatre, Ibsen\'s box set, commedia\'s lazzi), not as a separate paragraph.</li></ul></div>')
    body += ('<h2 class="sec">Section B (30 marks, about 70 minutes)</h2><div class="card"><ul>'
             '<li>Three 10-mark parts, each about 20–25 minutes: direct, perform, design.</li>'
             '<li>Work line by line through the lines named in the question; quote line numbers rather than copying text.</li>'
             '<li>Explain <i>and justify</i>: every idea needs a reason – the effect you want on the audience.</li>'
             '<li>Keep ideas consistent with the play as a whole and with your chosen setting and context.</li></ul></div>')
    body += ('<h2 class="sec">Section C (25 marks, about 55 minutes)</h2><div class="card"><ul>'
             '<li>Start with the production details (title, company/director, date, venue, medium).</li>'
             '<li>"Briefly explain" means a short set-up; the marks are in the analysis and evaluation.</li>'
             '<li>Pick three or four precise moments and describe them vividly (what you saw and heard), then analyse the effect and evaluate the '
             'contribution to the production as a whole.</li>'
             '<li>Revise one or two productions in detail: notes on performers, set, lighting, sound, costume and key moments, with sketches.</li></ul></div>')
    body += ('<h2 class="sec">Levels of response</h2><div class="card"><p>Each question is marked on a five-level grid. 25 marks: 21–25, 16–20, 11–15, 6–10, '
             '1–5. 10 marks: 9–10, 7–8, 5–6, 3–4, 1–2. The top level is "assured and perceptive": creative, practical ideas precisely tied to the play '
             'and its context (A and B), or detailed, insightful analysis and evaluation (C).</p></div>')
    return page("Exam technique", body, 0, "technique", hero_)


def spec_page(per_topic):
    hero_ = hero("Specification", 'AQA A-level Drama and Theatre (7262). <a style="color:#fff" href="official/AQA-7262-SPEC.pdf" target="_blank">Open the full specification (PDF)</a>.')
    info = PAPERS[1]
    body = ('<div class="grid g3">'
            f'<div class="card"><span class="ppill p1">Component 1</span><h3 style="margin-top:6px">{info["code"]}</h3><p>{esc(info["long"])}<br>{info["marks"]} marks · '
            f'{info["time"]} · {info["pct"]}% of A-level<br><span class="small">{esc(info["layout"])}</span></p></div>'
            '<div class="card"><span class="ppill p2">Component 2</span><h3 style="margin-top:6px">Creating original drama</h3><p>Working notebook 40 + devised '
            'performance 20 = 60 marks · 30%</p><a href="component2.html">Component 2 guide</a></div>'
            '<div class="card"><span class="ppill p3">Component 3</span><h3 style="margin-top:6px">Making theatre</h3><p>Extract 3 performance 40 + Reflective '
            'report 20 = 60 marks · 30%</p><a href="component3.html">Component 3 guide</a></div></div>')
    for sec in SECTIONS:
        rows = "".join(f'<tr><td><a href="topic/{t["slug"]}.html">{t["code"]}</a></td><td><b>{esc(t["name"])}</b><div class="small muted">{fmt(t["summary"])}</div></td>'
                       f'<td class="small">{per_topic[t["slug"]]["q"]} Q · {per_topic[t["slug"]]["m"]} checks · {per_topic[t["slug"]]["past"]} AQA</td></tr>'
                       for t in TOPICS if t["module"] == sec["n"])
        body += (f'<div class="modhead mod-{sec["n"] * 3 % 12}"><span class="tag">{esc(sec["letter"])}</span><h2>{esc(sec["name"])}</h2><span class="pp"></span></div>'
                 f'<table class="list">{rows}</table>')
    return page("Specification", body, 0, "spec", hero_)


def practice_page():
    hero_ = hero("Quick-fire practice", "One random question at a time from the whole bank – practice questions, quick checks and real AQA questions. "
                 "Questions you mark <i>Needs work</i> come up three times as often; secure ones rarely. Keys: N or space for the next question.")
    topts = "".join(f'<option value="{t["slug"]}">{t["code"]} {esc(t["name"])}</option>' for t in TOPICS)
    body = (f'<div class="filters"><select id="fpaper" style="display:none"><option value="">All papers</option></select>'
            f'<select id="ftopic"><option value="">All topics</option>{topts}</select><select id="fsrc"><option value="">All sources</option><option value="q">Practice questions</option>'
            f'<option value="m">Quick checks</option><option value="past">Real AQA questions</option></select><select id="fdiff"><option value="">Any difficulty</option>'
            + "".join(f'<option value="{d}">{d} – {DL[d]}</option>' for d in range(1, 6)) +
            '</select><button class="btn sm" id="qfnext">Next question</button><span class="muted small" id="qfn"></span></div><div id="qf"></div>')
    return page("Quick-fire", body, 0, "practice", hero_, '<script src="data.js"></script>')


def search_page():
    hero_ = hero("Search", "Search every practice question, multiple-choice question and real AQA question by words in the question.")
    body = '<input type="search" id="srch" placeholder="e.g. Chorus, Truffaldino, lighting, multi-roling, Brecht, Liz Morden" style="width:100%;font-size:1.1rem"><div id="res" style="display:grid;gap:8px;margin-top:12px"></div>'
    return page("Search", body, 0, "search", hero_, '<script src="data.js"></script>')


def builder_page(per_topic):
    hero_ = hero("Build your own paper", "Pick any topics – your two set plays and live theatre, or single topics – choose how many marks, "
                 "and get a paper that adds up exactly, mixing real AQA questions with questions written for this site. "
                 "Every paper has a link, so you can come back to the same one or share it.")
    secs = ""
    for sec in SECTIONS:
        ts = [t for t in TOPICS if t["module"] == sec["n"]]
        rows = "".join(f'<label class="bt"><input type="checkbox" name="t" value="{t["slug"]}"><span class="code">{t["code"]}</span> {esc(t["name"])}'
                       f'<span class="muted small"> · {per_topic[t["slug"]]["past"]} AQA · {per_topic[t["slug"]]["q"]} ours</span></label>' for t in ts)
        secs += (f'<details class="bsec mod-{sec["n"]}"><summary><label onclick="event.stopPropagation()"><input type="checkbox" class="secall" data-sec="{sec["n"]}">'
                 f' <b>{esc(sec["name"])}</b></label> <span class="muted small">({len(ts)} topics · {ppills(sec["papers"])})</span></summary>'
                 f'<div class="btopics" data-sec="{sec["n"]}">{rows}</div></details>')
    form = f"""<div class="card builder" id="bform">
<h3>1. Topics</h3><p class="small muted">Tick a section to take all of it, or open it to choose single topics. You can mix topics from different sections and papers.</p>
<div class="bsecs">{secs}</div>
<div class="small" id="bsel" style="margin-top:6px"></div>
<h3 style="margin-top:16px">2. Size and mix</h3>
<div class="brow"><label>Total marks <input type="number" id="btotal" min="5" max="250" value="60"></label>
<label>Split <select id="bsplit"><option value="0.5">Half real AQA, half generated</option><option value="0.67">Two thirds real AQA</option>
<option value="0.33">One third real AQA</option><option value="1">Real AQA questions only</option><option value="0">Generated questions only</option></select></label>
<span class="small muted" id="bsplitout"></span></div>
<div class="brow"><label>Difficulty from <select id="bdmin">{"".join(f'<option value="{d}">{d} – {DL[d]}</option>' for d in range(1, 6))}</select></label>
<label>to <select id="bdmax">{"".join(f'<option value="{d}"{" selected" if d == 5 else ""}>{d} – {DL[d]}</option>' for d in range(1, 6))}</select></label></div>
<div class="brow"><label><input type="checkbox" id="bstrict" checked> Real questions must be mostly on my topics (at least half their marks)</label></div>
<div class="brow"><label>Old-specification questions <select id="bold"><option value="1">Current papers first, old ones fill the gaps</option><option value="2">Mix old and current papers freely</option><option value="0">Leave old-specification questions out</option><option value="3">Old-specification questions only</option></select></label></div>
<div class="brow"><label><input type="checkbox" id="bsecure"> Leave out questions I have marked <i>Secure</i></label>
<label><input type="checkbox" id="bfresh"> Prefer questions I have not tried yet</label></div>
<div class="brow"><button class="btn" id="bgo">Build my paper</button><span class="small muted" id="bpool"></span></div>
</div>
<div id="bpaper"></div>"""
    return page("Build a paper", form, 0, "builder", hero_, '<script src="data.js"></script>')


def data_js(items):
    return "window.QDATA=" + json.dumps({"items": items}, ensure_ascii=False, separators=(",", ":")) + ";"


# ----------------------------------------------------------------------------- notes section
def notes_index_page(notes):
    """Top-level Notes section: every topic that has notes, grouped under the specification's own headings."""
    hero_ = hero("Revision notes", "Exam-focused notes for every topic in the specification: the content you need, how to word it for the marks, "
                 "key terms, worked examples and where marks are lost.", None, f'<span class="pill">{len(notes)} topics</span>')
    body, cur = "", None
    for t in TOPICS:
        n = notes.get(t["slug"])
        if not n:
            continue
        if t["section"] != cur:
            if cur is not None:
                body += "</div>"
            cur = t["section"]
            body += f'<h2 class="nsec">{esc(cur)}</h2><div class="notes-grid">'
        extra = len(getattr(n, "examples", []) or [])
        meta = f'{len(n.sections)} sections' + (f' · {extra} worked example{"s" if extra != 1 else ""}' if extra else "") + (f' · {len(n.keys)} key terms' if n.keys else "")
        body += f'<a class="ncard" href="notes/{t["slug"]}.html"><b>{esc(t["code"])} {esc(t["name"])}</b><span>{meta}</span></a>'
    if cur is not None:
        body += "</div>"
    return page("Revision notes", body, 0, "notes", hero_)


def notes_topic_page(t, note):
    r = "../"
    hero_ = hero(f'{esc(t["code"])} {esc(t["name"])}', "Revision notes · " + esc(t["section"]), [(r + "index.html", "Topics"), (r + "notes.html", "Notes")])
    toc = '<div class="ntoc"><b>Contents:</b> ' + " ".join(f'<a href="#n{i}">{fmt(h)}</a>' for i, (h, _) in enumerate(note.sections, 1)) + "</div>"
    html_ = notes_html(note)
    i = [0]
    def anchor(m):
        i[0] += 1
        return f'<h3 id="n{i[0]}">' if i[0] <= len(note.sections) else m.group(0)
    html_ = re.sub(r"<h3>", anchor, html_)
    links = (f'<p class="small nlinks"><a href="{r}topic/{t["slug"]}.html">Practice questions on this topic</a> · '
             f'<a href="{r}practice.html?topic={t["slug"]}">Quick-fire this topic</a></p>')
    return page(f'Notes: {t["name"]}', links + toc + html_, 1, "notes", hero_)

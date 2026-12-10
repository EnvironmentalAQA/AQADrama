"""Data model for the AQA A-level Drama and Theatre (7262) question bank.

Program code: ```python ... ``` blocks and `inline` code (gen/markup.py).

Text markup (gen/markup.py): <b>, <i>, <br>; maths (research methods) in $...$ (LaTeX that both KaTeX and
matplotlib mathtext accept).

Extended answers (6 marks or more, and every 'Discuss' / 'Outline and evaluate' question) are marked by levels, as
AQA does: give the level descriptors with `lv(marks, kind)` (or write "Level n (a–b): ..." lines yourself), then the
indicative content as lines starting "AO1:", "AO2:" or "AO3:".  Short answers use one marking point per mark.

Difficulty d: 1 Foundation (E-D) · 2 Core (C) · 3 Standard (B) · 4 Hard (A) · 5 Stretch (A*).

Mark schemes (P.ms) follow AQA's layout: one marking point per mark (✓); more points than marks means "max n".
Lines beginning "Accept", "Reject", "Ignore", "Note", "Allow", "Condone", "Do not accept" or "ECF" go in the
Comments column and earn nothing themselves.  For a calculation give `answer` (the final value with unit);
the first marking point then restates it.
"""
from dataclasses import dataclass, field
from typing import List, Optional, Tuple, Union
import re

LEVEL = re.compile(r"^Level\s+(\d)\s*\((\d+)\s*[–-]\s*(\d+)\)\s*:\s*")
CONTENT = re.compile(r"^AO([1-4])\s*:\s*")

_LV_TEXT = {
    # Section A and B: AO3 (knowledge and understanding of how drama is developed and performed); Section C: AO4 (analyse and
    # evaluate the work of others).  Paraphrased from the shape of AQA's five-level grids.
    "a": [
        "Assured and perceptive: a creative, coherent overview of the play in performance; practical ideas that are highly appropriate to the "
        "role chosen (director, performer or designer) and precisely tied to well-chosen sections; context is integrated into the "
        "interpretation; subject terminology is accurate and fluent.",
        "Focused and considered: practical, mostly well-justified ideas for the chosen role and sections; context is used to inform the ideas; "
        "good textual detail and appropriate terminology.",
        "Straightforward and reasonable: workable ideas with some justification and some reference to the sections; context is mentioned but "
        "not always connected to the ideas; some terminology.",
        "Generalised: ideas are partly relevant, thinly linked to the play or the role, with little justification; context is superficial or "
        "inaccurate.",
        "Little relevance: few practical ideas, little understanding of the play or the question; context absent."],
    "b": [
        "Assured and perceptive: precise, creative and highly practical ideas closely tied to the lines and moments of the extract, fully justified "
        "by the intended effect and consistent with the play as a whole and its context; fluent terminology.",
        "Focused and considered: well-chosen practical ideas with clear justification and good reference to the extract and context.",
        "Straightforward: workable ideas with some justification and some reference to the extract; context mentioned.",
        "Generalised: limited or generic ideas, loosely linked to the extract, with little justification.",
        "Little relevance: very few appropriate ideas; little sense of the extract or the play."],
    "c": [
        "Assured and perceptive analysis and evaluation: precise, vivid detail of particular moments; the effect on the audience is analysed "
        "and evaluated with insight against the production's intentions and its total dramatic effectiveness; fluent terminology.",
        "Focused and considered: detailed description of well-chosen moments with clear analysis and a developed evaluation of their contribution "
        "to the production.",
        "Straightforward: some relevant description of moments, with some analysis and a simple evaluation; terminology is used but not always "
        "precisely.",
        "Generalised: mostly description or narrative, with little analysis or evaluation; moments are not specific.",
        "Little relevance: little accurate recall of the production and almost no analysis."],
}


def lv(marks, kind="a"):
    """AQA Drama's five-level grid: 25 marks -> 21–25, 16–20, 11–15, 6–10, 1–5; 10 marks -> 9–10, 7–8, 5–6, 3–4, 1–2.
    Returns "Level n (a–b): ..." lines, highest first, ending with the 0-mark line."""
    n = 5
    size = marks // n
    out = []
    for i in range(n):
        lo, hi = marks - size * (i + 1) + 1, marks - size * i
        out.append(f"Level {n - i} ({max(1, lo)}–{hi}): {_LV_TEXT[kind][i]}")
    out.append("Note: 0 marks – nothing worthy of credit.")
    return out


def split_levels(ms):
    """(levels [(n, lo, hi, text)], content [(ao, text)], other lines)"""
    levels, content, other = [], [], []
    for s in ms:
        m = LEVEL.match(s)
        c = CONTENT.match(s)
        if m:
            levels.append((int(m.group(1)), int(m.group(2)), int(m.group(3)), s[m.end():]))
        elif c:
            content.append((int(c.group(1)), s[c.end():]))
        else:
            other.append(s)
    return levels, content, other


@dataclass
class T:
    """Table.  blank=True: a table the candidate completes ('' cells are left blank)."""
    header: List[str]
    rows: List[List[str]]
    caption: str = ""
    blank: bool = False
    widths: Optional[List[float]] = None


@dataclass
class C:
    """Graph on graph paper.  series: {label: [(x, y) or (x, y, error), ...]}.
    style 'line' joins points, 'curve' a smooth curve, 'points' crosses only, 'bars' a bar chart, 'blank' empty axes."""
    x_label: str
    y_label: str
    series: dict
    style: str = "line"
    caption: str = ""
    xlim: Optional[Tuple[float, float]] = None
    ylim: Optional[Tuple[float, float]] = None
    size: Tuple[float, float] = (6.0, 3.8)
    logy: bool = False


Figure = Union[T, C]


@dataclass
class P:
    """One numbered part, printed "0 3 . 2".
    ms      marking points (one mark each); extra points = "max n"
    answer  the correct answer for a calculation ("Correct answer = 2 marks")
    unit    answer line: None = ordinary answer lines; "" = "........"; "m s$^{-1}$" = "...... m s⁻¹"
    ext     extended response (a 6-mark quality-of-written-communication question)
    """
    text: str
    marks: int
    ms: List[str] = field(default_factory=list)
    d: int = 3
    answer: str = ""
    unit: Optional[str] = None
    lines: Optional[int] = None
    figs: List[Figure] = field(default_factory=list)
    after: str = ""
    ext: bool = False
    draw: int = 0


@dataclass
class Q:
    id: str
    topic: str                    # main topic slug (bank/topics.py)
    parts: List[P]
    intro: str = ""
    figs: List[Figure] = field(default_factory=list)
    also: List[str] = field(default_factory=list)
    title: str = ""
    kind: str = ""                # "a" Section A essay · "b" Section B extract (3 x 10) · "c" Section C live theatre
    group: str = ""               # skeleton program id for "skelc" / "skeld" questions (bank/skeletons.py)

    @property
    def marks(self):
        return sum(p.marks for p in self.parts)

    @property
    def ext_marks(self):
        return sum(p.marks for p in self.parts if p.ext)

    @property
    def passage(self):
        return []

    @property
    def d(self):
        tot = self.marks or 1
        return max(1, min(5, round(sum(p.d * p.marks for p in self.parts) / tot + 0.01)))

    def leaves(self):
        return self.parts


@dataclass
class M:
    """A one-mark multiple-choice question (quick checks, quick-fire and Section B of the mock papers)."""
    id: str
    topic: str
    stem: str
    options: List[str]
    answer: str = "A"
    d: int = 2
    why: str = ""
    figs: List[Figure] = field(default_factory=list)
    marks = 1


@dataclass
class Note:
    """Revision notes for one topic: sections of (heading, [bullet, ...]); keys = key equations/terms;
    mistakes = where marks are lost; examples = worked examples (question, [steps])."""
    topic: str
    sections: List[Tuple[str, List[str]]]
    keys: List[Tuple[str, str]] = field(default_factory=list)
    mistakes: List[str] = field(default_factory=list)
    examples: List[Tuple[str, List[str]]] = field(default_factory=list)

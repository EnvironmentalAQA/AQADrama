# AQA A-level Drama and Theatre (7262) revision site

Built the same way as the other Stanley Studying Section sites: everything in `site/` is generated – never edit it by hand.
Organised by set play. No set-play text is reproduced: questions name characters, acts, scenes and moments only, and the
Section B extracts are linked in AQA's own Inserts.

## Rebuild

```
python tools/fetch_aqa.py                # Component 1 papers, Inserts, mark schemes, examiners' reports (all components), spec, set-play notes
python tools/past.py --crops --pdfdata     # split every paper into questions (always pass both flags)
python build.py --mocks 7                  # whole site (add --no-pdf for a fast HTML-only build)
python tools/context.py                   # after build.py: re-cut the questions in data/context.json so each shows its own scenario / insert page
```

Preview: the `aqadrama-site` launch configuration (port 8822).

## What is where

- `bank/topics.py` – Section A (7 List A plays), Section B (8 List B plays), Section C (5 live-theatre elements), stagecraft.
- `bank/q_a.py` – Section A 25-mark essays, 9 per play; `bank/q_b.py` – Section B three-part (3 x 10) extract questions, 7 per play;
  `bank/q_c.py` – Section C live-theatre essays.  All level-marked on AQA's five-level grid (`lv(marks, kind)` in gen/model.py).
- `bank/notes.py` – notes and quick checks for every topic.
- `tools/past.py` – totals check is per question (25, or 3 x 10 in Section B), since each paper prints every option; the set-play heading
  above each question is attached to it so every real question is filed under its play.
- `gen/mocks.py` – mocks are printed like the real paper: a question for every play, four Section C options; answer three.
- `component2.html`, `component3.html` – guidance for the practical components.

## Old-specification papers

DRAM1 (live theatre and prescribed play) and DRAM3 (further prescribed plays) from AQA Drama and Theatre Studies 2240, from the Internet
Archive's copies of AQA's filestore. Only live-theatre questions and questions on plays still set are kept (`bank/legacy_spec.py`).

```
python tools/fetch_legacy.py
python tools/legacy.py --crops --pdfdata
python build.py
```

## A* deep dives

`deep/*.py` holds the A* deep dives: step-by-step breakdowns, SVG diagrams, step-through animations, full-marks model answers
and self-tests (the block types are listed at the top of `tools/deepdive.py`; `deep/_svg.py` has the drawing helpers).
`python tools/deepdive.py` injects them into the built notes and topic pages and adds `site/deep.css` and `site/deep.js`;
`build.py` runs it at the end, and running it again replaces what it added.

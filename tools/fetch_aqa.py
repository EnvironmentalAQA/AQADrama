"""Download every public AQA A-level Drama and Theatre (7262) Component 1 question paper, insert (the printed
extracts), mark scheme and examiners' report, the specimen paper, the Component 2 and 3 guidance, the set-play
guidance and the specification into official-papers/.

    AQA-7262-1-{QP|MS|ER|INS}-{NOV20..JUN25|SPEC}.pdf, AQA-7262-SPEC.pdf, AQA-7262-COMP2.pdf, AQA-7262-COMP3.pdf,
    AQA-7262-SETPLAYS.pdf, AQA-7262-{2|3}-ER-{SERIES}.pdf

Usage: python tools/fetch_aqa.py    (re-runnable: skips files already present)
"""
import os, re, json, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGE = "https://www.aqa.org.uk/subjects/drama/a-level/drama-and-theatre-7262/assessment-resources"
EXTRA = {"AQA-7262-SPEC.pdf": "https://cdn.sanity.io/files/p28bar15/green/b02cdf376c5c8f762d00d57c84eebbc1cad5c370.pdf"}
OUT = os.path.join(ROOT, "official-papers")
UA = {"User-Agent": "Mozilla/5.0"}
KIND = {"QP": "QP", "MS": "MS", "W-MS": "MS", "WRE": "ER", "INS": "INS", "SQP": "QP", "SMS": "MS", "SB": "INS"}
OTHER = {"AQA-7262-NG-PG-COMP2.PDF": "AQA-7262-COMP2.pdf", "AQA-7262-NG-PG-COMP3.PDF": "AQA-7262-COMP3.pdf",
         "AQA-7262-NG-SP.PDF": "AQA-7262-SETPLAYS.pdf", "AQA-7262C-STD-EXP-IND.PDF": "AQA-7262-2-EXEMPLAR.pdf"}


def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=180).read()


def clean_name(orig):
    o = orig.upper()
    if o in OTHER:
        return OTHER[o]
    if "MQP" in o:
        return None
    m = re.match(r"AQA-7262([CX])-WRE-((?:JUN|NOV)\d\d)\.PDF$", o)
    if m:
        return f"AQA-7262-{'2' if m.group(1) == 'C' else '3'}-ER-{m.group(2)}.pdf"
    m = re.match(r"AQA-72621-(SQP|SMS|SB)(-CR)?\.PDF$", o)
    if m:
        return f"AQA-7262-1-{KIND[m.group(1)]}-SPEC.pdf"
    m = re.match(r"AQA-7262W-(QP|MS|W-MS|WRE|INS)-((?:JUN|NOV)\d\d)(-CR)?\.PDF$", o)
    if m:
        return f"AQA-7262-1-{KIND[m.group(1)]}-{m.group(2)}.pdf"
    return None


def main():
    os.makedirs(OUT, exist_ok=True)
    html = get(PAGE).decode("utf-8", "replace").replace('\\"', '"')
    rows = {}
    for m in re.finditer(r'"originalFilename":"([^"]+)".{0,600}?"url":"(https://cdn\.sanity\.io/files/[^"]+)"', html):
        name = clean_name(m.group(1))
        if name and name not in rows:
            rows[name] = {"name": name, "orig": m.group(1), "url": m.group(2)}
    for name, url in EXTRA.items():
        rows[name] = {"name": name, "orig": url.rsplit("/", 1)[1], "url": url}
    for r in sorted(rows.values(), key=lambda r: r["name"]):
        path = os.path.join(OUT, r["name"])
        if os.path.exists(path) and os.path.getsize(path) > 5000:
            continue
        try:
            data = get(r["url"])
        except Exception as e:
            print("  ! failed:", r["orig"], e)
            continue
        if not (data.startswith(b"%PDF") or data.startswith(b"PK")):
            print("  ! not a PDF/zip:", r["orig"])
            continue
        with open(path, "wb") as f:
            f.write(data)
        print(f"  {r['name']:36s} {len(data) // 1024:6d} KB  <- {r['orig']}")
    with open(os.path.join(OUT, "manifest.json"), "w") as f:
        json.dump(sorted(rows.values(), key=lambda r: r["name"]), f, indent=1)
    print(len(rows), "documents")


if __name__ == "__main__":
    main()

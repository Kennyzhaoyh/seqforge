"""PROTOTYPE, throwaway. The second round: write what each model gets, and put its replies together.

usage: round2.py <study folder> write|read
"""

import json
import sys
from pathlib import Path

from answers import DECIDING, MODELS, compare, finder, key, read_log, same_partition

RULES = """# Second round

You already answered this study, together with two other readers who worked alone from the same blocks. Code compared the three answers. Below are only the points where they differ. "You" is your own first answer. "Reader X" and "Reader Y" are the other two, and which is which changes from point to point.

For each point, read the passages again.

First say in `same_meaning` whether all three answers mean the same thing in other words. Then decide:

- `keep`: your first answer stands. Say in `reason` what speaks against the others.
- `change`: your first answer was wrong or incomplete. Give the new `status`, `text`, `term` and `passages`, and say in `reason` which passage or which sentence of the RULE PAGE you had missed or misread.

That the other two agree with each other is no reason to change: they can be wrong together. Change only for something you can point to in the blocks. If the sources leave the point open, `unknown` is a good answer.

For `keep`, give `status`, `text` and `term` as null and `passages` as an empty list. For a point about `verdict`, `text` is the new verdict. For a point about `reasons`, `text` lists the new reasons, separated by "; ".

Answer with one JSON object in the given format, with one entry for each point, and nothing else.
"""


def points(answers):
    """Every place where the keys differ, with an id. Same split in other words is marked, not dropped."""
    out = []
    for label, rows in compare(answers).items():
        same = all(same_partition(rows, a, b) for a in answers for b in answers)
        if same and label in ("biosample", "donor"):
            continue  # these only say which libraries share one, so the names do not matter
        for ids, k, facts in rows:
            if len(set(k.values())) > 1:
                out.append({"point": f"P{len(out) + 1}", "label": label, "deciding": label in (*DECIDING, "verdict", "reasons"), "libraries": ids, "wording_only": same and label not in DECIDING, "said": {m: f for m, f in facts.items()}})
    return out


def shown(f):
    if f is None:
        return "   (did not state this label)"
    lines = [f"   status: {f['status'] or '-'} | text: {f['text']!r} | term: {f['term']!r}"]
    lines += [f"   passage: {p['source']} {p['field'] or ''}: {p['quote']!r}" for p in f["passages"]]
    for x in f.get("more", []):
        lines += [f"   and: status: {x['status']} | text: {x['text']!r} | term: {x['term']!r}"]
    if f.get("note"):
        lines.append(f"   note: {f['note']}")
    return "\n".join(lines)


def main():
    study, what = Path(sys.argv[1]), sys.argv[2]
    answers = {m: read_log(study / "round-1" / m)[0] for m in MODELS}
    todo = points(answers)
    if what == "write":
        (study / "round-2").mkdir(exist_ok=True)
        (study / "round-2" / "points.json").write_text(json.dumps(todo, indent=1, ensure_ascii=False))
        if not todo:
            print("0 points — all three models agreed on everything; no second round needed.")
            return
        packet = (study / "packet.txt").read_text()
        blocks = packet[packet.index("<<<<< RULE PAGE >>>>>"):]
        for m in MODELS:
            others = [o for o in MODELS if o != m]
            text = [RULES]
            for n, p in enumerate(todo):
                x, y = others if n % 2 else others[::-1]
                text += [f"## {p['point']}: `{p['label']}` of {len(p['libraries'])} libraries: {', '.join(p['libraries'])}", "You:", shown(p["said"][m]), "Reader X:", shown(p["said"][x]), "Reader Y:", shown(p["said"][y]), ""]
            (study / "round-2" / f"packet-{m}.txt").write_text("\n".join(text) + "\n\n" + blocks)
        print(len(todo), "points,", sum(p["deciding"] for p in todo), "about a deciding fact, a verdict or its reasons,", sum(p["wording_only"] for p in todo), "with the same split of the libraries")
        return
    if not todo:
        print("0 points — no second round.")
        return
    src = json.loads((study / "sources.json").read_text())
    find = finder(src)
    said = {}
    for m in MODELS:
        a, tools, usage, seconds = read_log(study / "round-2" / m)
        (study / "round-2" / m / "answer.json").write_text(json.dumps(a, indent=1, ensure_ascii=False))
        said[m] = {p["point"]: p for p in a["points"]}
        print(f"{m}: {seconds} s, {usage}, tool calls: {tools or 'none'}, changed {sum(p['decision'] == 'change' for p in a['points'])} of {len(todo)}")
    for p in todo:
        print(f"\n{p['point']} {p['label']}{' (deciding)' if p['deciding'] else ''}, {len(p['libraries'])} libraries, {p['libraries'][0]}")
        after = {}
        for m in MODELS:
            r = said[m].get(p["point"])
            first = p["said"][m]
            if r and r["decision"] == "change":
                bad = [q["quote"][:60] for q in r["passages"] if find(q) != "ok"]
                changed_fact = None if (r["status"] is None and r["text"] is None and r["term"] is None) else {"label": p["label"], "status": r["status"] or "", "text": r["text"], "term": r["term"] or (r["text"] if p["label"] in ("verdict", "reasons") else None)}
                after[m] = key(p["label"], changed_fact)
                print(f"   {m}: {key(p['label'], first)!r} -> {after[m]!r}" + (f" QUOTE NOT FOUND {bad}" if bad else "") + f" | {r['reason'][:260]}")
            else:
                after[m] = key(p["label"], first)
                print(f"   {m}: {r['decision'] if r else 'NO REPLY'} {after[m]!r} | {(r or {}).get('reason', '')[:260]}")
        settled = len(set(after.values())) == 1 or all((said[m].get(p["point"]) or {}).get("same_meaning") for m in MODELS)
        print("   =>", "settled" if settled else "STILL OPEN")


if __name__ == "__main__":
    main()

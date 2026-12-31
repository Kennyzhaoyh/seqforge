"""PROTOTYPE, throwaway. Read, check and compare the answers of the three drafting models.

usage: answers.py <study folder> check|compare
"""

import json
import re
import sys
from collections import defaultdict
from pathlib import Path

from seqforge.kb.support import lookup_technology, support_list
from seqforge.verdicts.rule import DecidingFacts, verdict_for

MODELS = ("claude", "gpt", "gemini")
DECIDING = ("species", "assay", "rna_type", "other_species", "sample_mark", "parental_copies", "read_missing")


# ---------------------------------------------------------------- reading a log


def read_log(folder):
    """The JSON answer of one run, every tool it called, and what it used."""
    who = folder.name
    rows = [json.loads(l) for l in (folder / "log.jsonl").read_text().splitlines() if l.startswith("{")]
    tools, answer, usage, first = [], None, {}, ""
    for r in rows:
        if who == "claude":
            for c in (r.get("message") or {}).get("content") or [] if r.get("type") == "assistant" else []:
                if c.get("type") == "tool_use" and c["name"] != "StructuredOutput":
                    tools.append(c["name"])
            if r.get("type") == "result":
                answer = r.get("structured_output") or r.get("result")
                u = r["usage"]
                usage = {
                    "in": u["input_tokens"] + u.get("cache_creation_input_tokens", 0) + u.get("cache_read_input_tokens", 0),
                    "out": u["output_tokens"],
                    "thinking": (u.get("output_tokens_details") or {}).get("thinking_tokens", 0),
                    "list_price_usd": round(r["total_cost_usd"], 3),
                }
        elif who == "gpt":
            item = r.get("item") or {}
            if r.get("type") == "item.completed" and item.get("type") == "agent_message":
                answer = item["text"]
            elif r.get("type") == "item.completed" and item.get("type") not in ("reasoning", "error"):
                tools.append(item.get("tool") or item.get("type"))
            if r.get("type") == "turn.completed":
                u = r["usage"]
                usage = {
                    "in": u["input_tokens"],
                    "out": u["output_tokens"],
                    "thinking": u.get("reasoning_output_tokens", 0),
                }
        else:
            step = r.get("step_update") or {}
            if step.get("step_type") == "agent_response" and step.get("step_index") == 1:
                first = first + (step.get("text_delta") or "")
                if step.get("usage"):
                    u = step["usage"]
                    usage = {"in": u["input_tokens"], "out": u["output_tokens"], "thinking": u.get("thinking_tokens", 0)}
            if step.get("state") == "DONE" and step.get("step_type") not in (None, "user_input", "agent_response", "finish"):
                tools.append(step["step_type"])
            if r.get("event") == "result":
                res = r["result"]
                if res["status"] != "SUCCESS":
                    answer = first
                    continue
                answer = res.get("structured_output") or res.get("response")
                u = res["usage"]
                usage = {"in": u["input_tokens"], "out": u["output_tokens"], "thinking": u.get("thinking_tokens", 0)}
    if isinstance(answer, str):
        m = re.search(r"\{.*\}", answer, re.S)
        answer = json.loads(m.group()) if m else None
    seconds = json.loads((folder / "time.json").read_text())["seconds"]
    return answer, tools, usage, seconds


# ---------------------------------------------------------------- checking one answer


def spaced(t):
    return " ".join(str(t).split())


def finder(src):
    """A function that says which records hold a quote. None: the source is not in the packet."""
    samples = src["samples"]
    papers = {p["id"]: [(n, p[n]) for n in ("title", "abstract") if p[n]] + [tuple(x) for x in p["full_text"] or []] for p in src["papers"]}
    run_of = defaultdict(list)
    for r in src["runs"]:
        for k in (r["run"], r["experiment"]):
            run_of[k].append(r)

    def find(p):
        source, field, quote = p["source"].strip(), (p["field"] or "").strip(" []"), spaced(p["quote"])
        if source in src["fields"] or source == "each_sample":
            ids = samples if source == "each_sample" else [source]
            for g in ids:
                values = src["fields"][g].get(field, []) if field in src["fields"][g] else []
                if not any(quote in spaced(v) for v in values):
                    anywhere = [k for k, vs in src["fields"][g].items() if any(quote in spaced(v) for v in vs)]
                    row = " ".join(" ".join(r.values()) for r in src["runs"] if r["sample"] == g)
                    if anywhere:
                        return f"in {anywhere[0]}, not in {field or 'no field'}"
                    if all(w in row for w in quote.split()):
                        return "in the SRA table"
                    return "NOT FOUND"
            return "ok"
        if source in papers:
            hits = [s for s, t in papers[source] if quote in spaced(t)]
            return "ok" if hits else "NOT FOUND"
        if source in run_of:
            text = spaced(" ".join(" ".join(r.values()) for r in run_of[source])) + spaced(json.dumps(src["reads"].get(source, "")))
            return "ok" if all(w.strip('",') in text for w in quote.split()) else "NOT FOUND"
        if source == "files":
            return "ok" if quote in spaced(src["files"]) else "NOT FOUND"
        return "NO SUCH SOURCE"

    return find


def flat(a):
    """{(library, label): fact} with the verdict and its reasons as labels of their own."""
    out, dup = {}, []
    for g in a["groups"]:
        ids = [l["id"] for l in g["libraries"]]
        for i in ids:
            out[i, "verdict"] = {"text": g["verdict"], "term": g["verdict"], "status": "", "passages": [], "note": g["why"]}
            out[i, "reasons"] = {"text": "; ".join(sorted(r["word"] + (f" ({r['name']})" if r["name"] else "") for r in g["reasons"])), "term": ";".join(sorted(r["word"] for r in g["reasons"])), "status": "", "passages": [], "note": g["why"]}
        for f in g["facts"]:
            for i in f["libraries"] if f["libraries"] is not None else ids:
                if (i, f["label"]) in out:
                    dup.append((i, f["label"]))
                    if isinstance(out[i, f["label"]].get("more"), list):
                        out[i, f["label"]]["more"].append(f)
                    else:
                        out[i, f["label"]] = {**out[i, f["label"]], "more": [f]}
                else:
                    out[i, f["label"]] = dict(f)
    return out, dup


#: Labels whose usual answer is "there is none".
NONE_LABELS = ("other_species", "sample_mark", "parental_copies", "read_missing")


def none_there(f):
    """Whether a passage says that there is none, which decides the same as nobody raising it."""
    return f["label"] in NONE_LABELS and (f["status"] == "none" or f["status"] in ("quoted", "inferred") and not f["term"])


def code_verdict(facts):
    """What verdict_for says about one library's facts."""
    def terms(name):
        f = facts.get(name)
        if not f or f["status"] in ("not_raised", "not_applicable") or none_there(f):
            return []
        if f["status"] in ("unknown", "contradicted") and name in ("other_species", "sample_mark"):
            return "unknown"
        return [x["term"] or x["text"] for x in (f, *f.get("more", []))]
    assay = [x["text"] for x in (facts["assay"], *facts["assay"].get("more", []))] if facts["assay"]["text"] else []
    rna = facts["rna_type"]
    pc, rm = facts.get("parental_copies"), facts.get("read_missing")
    v = verdict_for(DecidingFacts(
        species=terms("species") or [], assay=assay,
        rna_type="na" if rna["status"] == "not_applicable" else "unknown" if rna["status"] in ("unknown", "contradicted") else rna["term"] or "whole_cell",
        rna=rna["text"] if rna["status"] == "quoted" else None,
        other_species=terms("other_species"), sample_mark=terms("sample_mark"),
        parental_copies="unknown" if pc and pc["status"] in ("unknown", "contradicted") else "apart" if pc and pc["term"] == "apart" else "na",
        read_missing=rm["term"] if rm and rm["status"] in ("quoted", "inferred") else None,
    ))
    return v.verdict, ";".join(sorted(v.reasons or {}))


def check(study, name, a, src):
    find, every, problems = finder(src), src["samples"], []
    seen = [s for g in a["groups"] for l in g["libraries"] for s in l["samples"]]
    if missing := set(every) - set(seen):
        problems.append(f"Samples left out: {sorted(missing)[:3]} ({len(missing)})")
    if len(seen) != len(set(seen)):
        problems.append("a Sample appears twice")
    libs = {l["id"]: l["samples"] for g in a["groups"] for l in g["libraries"]}
    of_study = set(every) | {src["study"], "each_sample", "files"} | {p["id"] for p in src["papers"]}
    sample_of = {r[k]: r["sample"] for r in src["runs"] for k in ("run", "experiment")}
    n = bad = 0
    for g in a["groups"]:
        for f in g["facts"]:
            ids = f["libraries"] if f["libraries"] is not None else [l["id"] for l in g["libraries"]]
            if f["status"] in ("quoted", "contradicted", "none") and not f["passages"]:
                problems.append(f"{g['name']}.{f['label']}: {f['status']} and no passage")
            backed = set()
            for p in f["passages"]:
                n += 1
                r = find(p)
                if r != "ok":
                    bad += 1
                    problems.append(f"{g['name']}.{f['label']}: quote {r}: {p['source']} {p['field']}: {p['quote'][:90]!r}")
                s = sample_of.get(p["source"], p["source"])
                # Code finds every other record that holds the same words in the same field, as find_quote does.
                field = (p["field"] or "").strip(" []")
                holds = {s} | {g2 for g2 in every if any(spaced(p["quote"]) in spaced(v) for v in src["fields"][g2].get(field, []))}
                backed |= set(libs) if s in of_study and s not in every else {i for i in libs if holds & set(libs[i])}
            if f["status"] == "quoted" and (left := [i for i in ids if i not in backed]):
                problems.append(f"{g['name']}.{f['label']}: no passage of its own record for {len(left)} of {len(ids)} libraries")
    facts, dup = flat(a)
    by = defaultdict(dict)
    for (i, label), f in facts.items():
        by[i][label] = f
    differs = defaultdict(list)
    for i, fs in by.items():
        if absent := [d for d in DECIDING if d not in fs]:
            differs[f"no {', '.join(absent)}"].append(i)
            continue
        try:
            got = code_verdict(fs)
        except Exception as exc:
            differs[f"code_verdict error ({exc})"].append(i)
            continue
        if got != (fs["verdict"]["term"], fs["reasons"]["term"]):
            differs[f"model {fs['verdict']['term']} [{fs['reasons']['term']}], code {got[0]} [{got[1]}]"].append(i)
    problems += [f"VERDICT: {k}: {len(v)} libraries, {v[0]}" for k, v in differs.items()]
    if dup:
        problems.append(f"two facts for one label: {sorted({d[1] for d in dup})}")
    return n, bad, problems


# ---------------------------------------------------------------- comparing three answers


def key(label, f):
    """What two answers must share to count as the same."""
    if f is None:
        # Leaving a label out says the same as "does not apply", except for a deciding fact.
        return "absent" if label in DECIDING else "not_applicable"
    if label in ("verdict", "reasons"):
        return f["term"]
    if f.get("label") in NONE_LABELS and (f["status"] in ("not_raised", "not_applicable") or none_there(f)):
        return "none"
    if f["status"] in ("not_raised", "not_applicable", "unknown", "contradicted"):
        return f["status"]
    if label == "assay":
        t = lookup_technology(f["text"] or "")
        names = {getattr(l, "technology", str(l)) for l in t.lines}
        return "bulk RNA-seq" if names and len(names) == len({l.technology for l in support_list().lines if l.takes_rna}) else t.name
    v = f["term"] if f["term"] else f["text"]
    return re.sub(r"[^a-z0-9]+", " ", (v or "").lower()).strip()


def compare(answers):
    """{label: [(libraries, {model: key}, {model: fact})]} for every label, one row per set of libraries that share all three."""
    flats = {m: flat(a)[0] for m, a in answers.items()}
    libs = sorted({i for f in flats.values() for i, _ in f})
    labels = list(dict.fromkeys(["verdict", "reasons", *DECIDING, *(l for f in flats.values() for _, l in f)]))
    out = {}
    for label in labels:
        rows = defaultdict(list)
        for i in libs:
            rows[tuple(key(label, flats[m].get((i, label))) for m in answers)].append(i)
        out[label] = [(ids, dict(zip(answers, k)), {m: flats[m].get((ids[0], label)) for m in answers}) for k, ids in rows.items()]
    return out


def same_partition(rows, a, b):
    """Whether two models split the libraries the same way, whatever words they use."""
    left, right = {}, {}
    return all(left.setdefault(k[a], k[b]) == k[b] and right.setdefault(k[b], k[a]) == k[a] for _, k, _ in rows)


def main():
    study, what = Path(sys.argv[1]), sys.argv[2]
    rnd = sys.argv[3] if len(sys.argv) > 3 else "round-1"
    src = json.loads((study / "sources.json").read_text())
    answers = {}
    for m in MODELS:
        d = study / rnd / m
        if not (d / "time.json").exists():
            print(m, "has not finished")
            continue
        if (d / "NO_SESSION").exists():
            print(m, "NO_SESSION saved — invalid!")
        a, tools, usage, seconds = read_log(d)
        if a is None:
            print(m, "gave no JSON")
            continue
        (d / "answer.json").write_text(json.dumps(a, indent=1, ensure_ascii=False))
        answers[m] = a
        if what == "check":
            n, bad, problems = check(study, m, a, src)
            print(f"\n=== {m}: {seconds} s, {usage}, tool calls: {tools or 'none'}")
            print(f"{len(a['groups'])} groups, {sum(len(g['libraries']) for g in a['groups'])} libraries, {sum(len(g['facts']) for g in a['groups'])} facts, {n} quotes, {bad} not where it says")
            for g in a["groups"]:
                print(f"  [{g['name']}] {len(g['libraries'])} libraries, {g['verdict']} {[(r['word'], r['name']) for r in g['reasons']]}: {g['why']}")
            for p in problems:
                print("  -", p)
            print("  varied:", a["varied"])
            for d_ in a["doubts"]:
                print("  doubt:", d_)
    if what == "compare" and len(answers) >= 2:
        for label, rows in compare(answers).items():
            agree = [r for r in rows if len(set(r[1].values())) == 1]
            differ = [r for r in rows if len(set(r[1].values())) > 1]
            print(f"\n## {label}{' (deciding)' if label in DECIDING else ''}: {sum(len(r[0]) for r in agree)} libraries agree, {sum(len(r[0]) for r in differ)} differ" + ("" if not differ else "; same split of the libraries" if all(same_partition(rows, a, b) for a in answers for b in answers) else "; DIFFERENT split"))
            for ids, k, facts in differ:
                print(f"   {len(ids)}: {ids[0]}{'...' if len(ids) > 1 else ''}")
                for m, f in facts.items():
                    print(f"      {m}: {k[m]!r}" + (f" | {f['status']} | {f['text']!r} | {(f['note'] or '')[:160]}" if f else ""))


if __name__ == "__main__":
    main()

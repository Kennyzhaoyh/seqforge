"""How large a packet gets: 40 refusal candidates and 40 easy studies drawn with seed 0, and GSE128273 with its 784 samples. No reads are fetched."""
import csv, random, sys, importlib.util, duckdb, statistics as st
sys.argv = [sys.argv[0], *sys.argv[1:]]
src = open(__file__.rsplit("/", 1)[0] + "/build_packet.py").read().rsplit("\nmain()", 1)[0]
b = {"__name__": "b", "__file__": __file__}; exec(compile(src, "build_packet", "exec"), b)
random.seed(0)
c = [r["accession"] for r in csv.DictReader(open(sys.argv[1]), delimiter="\t")]
e = [r[0] for r in duckdb.sql("select gse from read_parquet('../2026-12-30-stage-2-map-draft/refusal-candidates/data/flags.parquet') where easy order by gse").fetchall()]
sets = {"refusal candidates": random.sample(c, 40), "easy studies": random.sample(e, 40), "GSE128273": ["GSE128273"]}
store, papers = b["open_store"](), b["open_paper_store"]().reader
for name, ids in sets.items():
    rows = []
    for g in ids:
        try:
            f, gsms, series, got = b["records"](store, g)
            rec = len(b["records_text"](f, g, gsms))
            pm = [l.other.split(":")[-1] for l in series.links if l.relation == "PubMed"]
            held = papers.papers(pm) if pm else {}
            pap = sum(len(t) for p in pm for _, t in (b["_paper"](p, held.get(p))["full_text"] or []))
            # about 150 characters for a run, and 300 for the reads of one
            rows.append((25_000 + rec + pap + 450 * len(gsms), len(gsms), rec, pap, g))
        except Exception as x: print(g, type(x).__name__, x)
    rows.sort(); t = [r[0] for r in rows]
    print(name, len(rows), "studies | characters: median", int(st.median(t)), "largest", rows[-1][:4], rows[-1][4], "| over 400,000:", sum(x > 400_000 for x in t))

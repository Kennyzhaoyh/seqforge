"""PROTOTYPE, throwaway. Write what a drafting model gets for one study: one text, the same for all three.

usage: build_packet.py GSE97461 <out folder> [--no-reads]
"""

import json
import re
import sys
import time
import urllib.request
import zlib
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from labdata import open_store
from labdata.papers import open_paper_store
from seqforge.study.labels import label_row
from seqforge.study.sources import _paper

REPO = Path.home() / "seqforge-dev/seqforge"
#: Fields that say nothing about a library.
DROP = re.compile(
    r"contact|_date|_status|channel_count|data_row_count|geo_accession|platform_id|series_id|taxid|Sample_relation|sample_id|contributor|supplementary_file"
)
DECIDING = ("species", "assay", "rna_type", "other_species", "sample_mark", "parental_copies")
OTHER = ("biosample", "donor", "tissue", "cell_type", "cell_line", "treatment", "target", "control_type")


def records(store, gse):
    series = store.open(gse)
    gsms = sorted((l.other for l in series.links if l.relation == "sample"), key=lambda g: int(g[3:]))
    got = store.open_many(gsms)
    fields = {gse: {k: list(v) for k, v in _fields(series).items() if not DROP.search(k)}}
    for g in gsms:
        fields[g] = {k: list(v) for k, v in _fields(got[g]).items() if not DROP.search(k)}
    return fields, gsms, series, got


def _fields(record):
    f = record.fields() if callable(record.fields) else record.fields
    return {k: record.field(k) for k in (f if isinstance(f, dict) else dict(f))}


def records_text(fields, gse, gsms):
    out = [f"--- {gse} ---"] + [f"{k}: {v}" for k, vs in fields[gse].items() for v in vs]
    names = sorted({k for g in gsms for k in fields[g]})
    same = {k for k in names if len({tuple(fields[g].get(k, [])) for g in gsms}) == 1} if len(gsms) > 1 else set()
    out.append("--- each_sample --- (every GEO Sample holds these lines)")
    out += [f"{k}: {v}" for k in names if k in same for v in fields[gsms[0]].get(k, [])]
    seen = {}
    for g in gsms:
        out.append(f"--- {g} ---")
        for k, vs in fields[g].items():
            if k in same:
                continue
            key = (k, tuple(vs))
            if key in seen and sum(map(len, vs)) > 200:
                out.append(f"{k}: (the same text as in {seen[key]})")
                continue
            seen.setdefault(key, g)
            out += [f"{k}: {v}" for v in vs]
    return "\n".join(out)


def runs(store, gsms, got):
    srx = {g: [l.other for l in got[g].links if l.relation == "SRA"] for g in gsms}
    ex = store.open_many([x for v in srx.values() for x in v])
    srr = {x: [l.other for l in r.links if l.relation == "run"] for x, r in ex.items()}
    rr = store.open_many([x for v in srr.values() for x in v])
    rows = []
    for g in gsms:
        for x in srx[g]:
            for r in srr[x]:
                rec = rr[r]
                names, kinds, sizes = (list(rec.field(f"RUN/SRAFiles/SRAFile@{k}")) for k in ("filename", "supertype", "size"))
                original = [f"{n} ({int(s) // 10**6} MB)" for n, k, s in zip(names, kinds, sizes) if k == "Original"]
                rows.append({
                    "sample": g, "experiment": x, "run": r,
                    "strategy": "".join(ex[x].field("EXPERIMENT/DESIGN/LIBRARY_DESCRIPTOR/LIBRARY_STRATEGY")),
                    "spots": "".join(rec.field("RUN@total_spots")),
                    "reads_per_spot": "".join(rec.field("RUN/Statistics@nreads")),
                    "mean_read_lengths": ",".join(rec.field("RUN/Statistics/Read@average")),
                    "deposited_files": "; ".join(original) or "none listed",
                })
    return rows


def deposited(gse):
    url = f"https://ftp.ncbi.nlm.nih.gov/geo/series/{gse[:-3]}nnn/{gse}/suppl/filelist.txt"
    try:
        text = urllib.request.urlopen(url, timeout=20).read().decode()
        return "\n".join("\t".join(line.split("\t")[1:4:2]) for line in text.splitlines())
    except Exception as e:
        return f"(no list: {type(e).__name__})"


def first_reads(run, n=3):
    """A few of the first ~1,000 reads of each file of a run, as ENA serves them. A bounded read, no download.

    Not the very first ones, which are often half N. Several tries, because ENA refuses many connections at once.
    """
    for wait in (0, 2, 5):
        time.sleep(wait)
        try:
            q = f"https://www.ebi.ac.uk/ena/portal/api/filereport?accession={run}&result=read_run&fields=fastq_ftp&format=json"
            rows = json.load(urllib.request.urlopen(q, timeout=15))
            raw_ftp = (rows[0].get("fastq_ftp") or "") if rows else ""
            if not raw_ftp:
                return run, [("(no FASTQ served by ENA)", [])]
            urls = raw_ftp.split(";")
            out = []
            for u in urls:
                req = urllib.request.Request("https://" + u, headers={"Range": "bytes=0-65535"})
                head = zlib.decompressobj(31).decompress(urllib.request.urlopen(req, timeout=15).read(65536)).decode()
                seqs = head.splitlines()[1::4][:-1]
                size, start = Counter(map(len, seqs)), Counter(s[:10] for s in seqs if "N" not in s[:10])
                counts = f"{len(seqs)} reads looked at; lengths {min(size)} to {max(size)}, most often {size.most_common(1)[0][0]}; most common first 10 bases: " + ", ".join(f"{k} {v / len(seqs):.0%}" for k, v in start.most_common(3))
                out.append((u.rsplit("/", 1)[1] + ": " + counts, seqs[len(seqs) // 2 :: max(1, len(seqs) // (2 * n))][:n]))
            return run, out
        except Exception as e:
            why = type(e).__name__
    return run, [(f"not read: {why}", [])]


def rule_page(ids):
    """The rule page without a line that names this study, and the line count that was dropped."""
    lines = (REPO / "docs/how-it-works/refusal.md").read_text().splitlines()
    lines = [l for l in lines if not l.startswith("<!--")]
    kept = [l for l in lines if not any(i in l for i in ids)]
    return "\n".join(kept), len(lines) - len(kept)


def labels_text():
    out = []
    for name in (*DECIDING, *OTHER):
        row = label_row(name)
        out.append(f"- `{name}`: {row.holds}")
        out += [f"    - term `{w}`: {m}" for w, m in row.words.items()]
    out.append("- `read_missing`: whether the archive lacks a read that the technology needs. Terms: `read_not_deposited`, `barcodes_only_in_bam`.")
    out.append("- any other label that the study varied on purpose, such as `age`, `sex`, `genotype`, `strain`, `disease`, `time` or `dose`.")
    return "\n".join(out)


def main():
    gse, folder = sys.argv[1], Path(sys.argv[2])
    folder.mkdir(parents=True, exist_ok=True)
    store = open_store()
    fields, gsms, series, got = records(store, gse)
    run_rows = runs(store, gsms, got)
    pmids = [l.other.split(":")[-1] for l in series.links if l.relation == "PubMed"]
    held = open_paper_store().reader.papers(pmids) if pmids else {}
    papers = [_paper(p, held.get(p)) for p in pmids]
    reads = {}
    if "--no-reads" not in sys.argv:
        cache = folder / "first_reads.json"
        reads = json.loads(cache.read_text()) if cache.exists() else {}
        target_rows = run_rows
        if len(run_rows) > 100:
            seen_kinds = set()
            target_rows = []
            for r in run_rows:
                kind = (r["strategy"], r["reads_per_spot"], r["mean_read_lengths"])
                if kind not in seen_kinds:
                    seen_kinds.add(kind)
                    target_rows.append(r)
        todo = [r["run"] for r in target_rows if r["run"] not in reads or (not reads[r["run"]][0][1] and "no FASTQ" not in reads[r["run"]][0][0]) or ("looked at" not in reads[r["run"]][0][0] and "no FASTQ" not in reads[r["run"]][0][0])]
        with ThreadPoolExecutor(2) as pool:
            reads |= dict(pool.map(first_reads, todo))
        reads = {r["run"]: reads[r["run"]] for r in target_rows if r["run"] in reads}
        cache.write_text(json.dumps(reads))
    files = deposited(gse)
    rule, dropped = rule_page([gse, *gsms])

    cols = list(run_rows[0]) if run_rows else []
    paper_text = []
    for p in papers:
        paper_text += [f"--- {p['id']} ---", f"[title] {p['title']}", f"[abstract] {p['abstract'] or '(none)'}"]
        paper_text += [f"[{s}] {t}" for s, t in p["full_text"]] if p["full_text"] else ["(The full text is not available.)"]
    parts = {
        "RULE PAGE": rule,
        "SUPPORT LIST": (REPO / "src/seqforge/kb/support_list.yaml").read_text(),
        "LABELS": labels_text(),
        "GEO RECORDS": records_text(fields, gse, gsms),
        "SRA RUNS": "\n".join(["\t".join(cols), *("\t".join(r.values()) for r in run_rows)]),
        "DEPOSITED PROCESSED FILES": files,
        "FIRST READS": "\n".join(f"{r} {name}\n" + "\n".join("  " + s for s in seqs) for r, fs in reads.items() for name, seqs in fs) or "(not given)",
        "PAPER": "\n".join(paper_text) or "(No paper is linked to this study.)",
    }
    task = (Path(__file__).parent / "task.md").read_text().replace("{GSE}", gse)
    packet = task + "\n\n" + "\n\n".join(f"<<<<< {k} >>>>>\n{v}" for k, v in parts.items())
    (folder / "packet.txt").write_text(packet)
    (folder / "sources.json").write_text(json.dumps({"study": gse, "samples": gsms, "fields": fields, "runs": run_rows, "papers": papers, "files": files, "reads": reads}, indent=1))
    print(gse, "| rule page lines dropped:", dropped, "| samples:", len(gsms), "| runs:", len(run_rows), "| characters:", len(packet))
    for k, v in parts.items():
        print(f"  {k}: {len(v):,}")


if __name__ == "__main__":
    main()

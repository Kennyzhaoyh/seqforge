"""How many candidate studies have a paper whose full text the lab's paper store holds."""
import csv, os, sys, tomllib, duckdb
root = os.environ['LABDATA_STORE']; P = os.environ['LABDATA_PAPERS']
b = tomllib.load(open(root + '/labdata-store.toml', 'rb'))['build']; B = f'{root}/builds/{b}'
con = duckdb.connect(); con.execute("set threads=8")
FL='runs/2026-12-30-stage-2-map-draft/refusal-candidates/data/flags.parquet'
cands = [r['accession'] for r in csv.DictReader(open(sys.argv[1]), delimiter='\t')]
con.execute("create temp table st(g varchar, k varchar)")
con.executemany("insert into st values (?,?)", [(g, 'refusal candidates') for g in cands])
con.execute(f"insert into st select gse, 'easy studies' from read_parquet('{FL}') where easy")
con.execute(f"""create temp table l as select distinct st.g, st.k, replace(x."to",'PMID:','') pmid from st left join
  (select "from", "to" from read_parquet('{B}/links_by_from.parquet') where "from" like 'GSE%' and relation='PubMed') x on x."from"=st.g""")
con.execute(f"""create temp table pf as select p.pmid, p.status, p.reason, bool_or(f.kind='xml' and f.path is not null) has_xml, bool_or(f.kind='pdf' and f.path is not null) has_pdf,
  count(*) filter (f.kind not in ('xml','pdf') and f.path is not null) suppl_held, count(*) filter (f.kind not in ('xml','pdf') and f.path is null) suppl_listed
  from read_parquet('{P}/papers.parquet') p left join read_parquet('{P}/files.parquet') f using (paper) group by all""")
con.execute("create temp table j as select l.*, pf.* exclude(pmid) from l left join pf using (pmid)")
print(con.execute("""with s as (select k, g, bool_or(pmid is not null) linked, bool_or(coalesce(has_xml,false)) x1, bool_or(coalesce(has_pdf,false)) p1, sum(suppl_held) sh from j group by 1,2)
 select k, count(*) studies, count(*) filter (not linked) no_paper_linked, count(*) filter (linked and not x1 and not p1) linked_no_full_text,
 count(*) filter (x1) with_xml, count(*) filter (p1 and not x1) pdf_only, count(*) filter (sh>0) has_suppl_file from s group by 1""").df().to_string())
print(con.execute("select k, status, reason, count(distinct g) n from j where pmid is not null and not coalesce(has_xml,false) and not coalesce(has_pdf,false) group by all order by k, n desc").df().to_string())

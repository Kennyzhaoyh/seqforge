# Candidate *C. elegans* studies for the three stage 3 runs

Dated 2026-12-31, for
[Which small C. elegans studies fit the three runs](https://github.com/liuhlab/seqforge/issues/817)
on [Map: same counts in two labs](https://github.com/liuhlab/seqforge/issues/816), on build
`20261107T163933Z` of `liulab-data`'s store and live ENA file reports queried on 2026-12-31. **Of
the 1,011 *C. elegans* easy studies, 991 are non-SuperSeries and 982 have public SRA runs for every
GEO Sample. Small, clean bulk RNA-seq studies with direct ENA FASTQ files and open-access papers in
the paper store are abundant across all three common archive shapes: single-end with one run per
Sample, paired-end with one run per Sample, and multi-run libraries with two to eight runs per
Sample. Small 10x Genomics studies with both barcode and cDNA FASTQ files on ENA are scarce because
ENA's FASTQ converter drops the 28-base barcode read whenever SRA indexes three or four reads per
spot. Across all 19 10x Genomics Series in the pool, only `GSE272897`, with 2 Samples, 2 runs,
4.027 GB on ENA, and zero overlap, serves both barcode and cDNA FASTQ files on ENA under 150 GB. If
the archive fetch uses NCBI SRA `.sra` files with `fasterq-dump --include-technical`, `GSE226715`
at 5.782 GB across 3 Samples and 12 runs and `GSE288912` at 45.467 GB across 12 Samples and 48
runs also carry intact 28 bp barcode and 55 to 56 bp cDNA reads for every Sample, with open-access
papers in the store and zero overlap.**

The table beside this note,
[`stage3-celegans-candidates-2026-12-31.tsv`](stage3-celegans-candidates-2026-12-31.tsv), lists 25
verified Series, 18 bulk RNA-seq and 7 10x Genomics, with BioProject accessions, sample and run
counts, read layouts, compressed FASTQ sizes on ENA, paper-store status, overlap checks,
experimental factors, and verbatim quotes from the GEO records. Selection of the three studies
belongs to
[Which three studies stage 3 runs, and who runs which](https://github.com/liuhlab/seqforge/issues/821).

Evidence class: every count, byte size, read length, and whitelist hit rate on this page is
**measured** on 2026-12-31 from build `20261107T163933Z` of `<datalake>/geo-sra-store` and
`<datalake>/paper-store` or from ENA's `filereport` API and `128 KB` HTTP `206` Range reads, unless
marked **read** from repository files. This work made no paid model call.

## The 1,011 easy studies

In [Refusal, a benchmark and 50 mapped studies: stages](https://github.com/liuhlab/seqforge/issues/753),
an easy study is a GEO Series whose only `Series_type` is
`Expression profiling by high throughput sequencing`, with 1 to 50 GEO Samples, matching one of
four topics. Requiring `Series_sample_taxid` to contain `6239` for *Caenorhabditis elegans* on
build `20261107T163933Z` reproduces the exact count of 1,011 Series:

```sql
SELECT COUNT(*)
FROM read_parquet('<store>/builds/20261107T163933Z/records/geo-series.parquet') g
WHERE len(list_filter(g.fields, x -> x.name = 'Series_type')) = 1
  AND list_filter(g.fields, x -> x.name = 'Series_type')[1].value
      = 'Expression profiling by high throughput sequencing'
  AND len(list_filter(g.fields, x -> x.name = 'Series_sample_id')) BETWEEN 1 AND 50
  AND list_contains(
      list_transform(list_filter(g.fields, x -> x.name = 'Series_sample_taxid'), x -> x.value),
      '6239'
  );
```

Leaving out the 20 SuperSeries, whose Samples also sit in SubSeries, gives 991 non-SuperSeries
holding 13,452 linked GEO Samples, 13,357 SRA experiments, and 18,473 SRA runs.

| Subset or measure | Count or distribution |
| --- | --- |
| All matching *C. elegans* Series | `1,011`: `991` non-SuperSeries and `20` SuperSeries |
| Non-SuperSeries with only *C. elegans* `taxid 6239` | `968`, while `23` also list a second organism |
| Non-SuperSeries with at least one public SRA run | `984`, and `982` have runs for every Sample |
| Non-SuperSeries linking a PubMed paper | `728`, and `690` have fetched XML or PDF in the paper store |
| Bulk-like non-SuperSeries | `897` |
| Non-SuperSeries matching single-cell or low-input terms | `94`, of which `14` carry `transcriptomic single cell` as source |
| Samples per non-SuperSeries at 10th, 25th, 50th, 75th, 90th, max | `4`, `6`, `12`, `16`, `28`, `50` |
| SRA archive size per non-SuperSeries in GB at 10th, 25th, 50th, 75th, 90th, max | `4.19`, `9.57`, `17.61`, `35.93`, `68.27`, `1,273.72` |

Among the 897 bulk-like non-SuperSeries, 134 standalone Series have 4 to 14 Samples, only
`taxid 6239`, public SRA runs for every Sample, one BioProject, `Sample_library_strategy` set to
`RNA-Seq` or `ssRNA-seq`, total SRA archive size between `0.2 GB` and `12.0 GB`, and no text hit to
off-list assays or spike-ins. Of those 134 Series, 90 are single-end with one run per Sample, 31
are paired-end with one run per Sample, 11 have two or more runs per Sample, and 2 mix run counts
across Samples.

## Bulk RNA-seq candidates

Every bulk Series below fits `bulk-rnaseq` on
[`support_list.yaml`](../../src/seqforge/kb/support_list.yaml) for `Caenorhabditis elegans` on
`ce11`, passes every clause of the [refusal rule](../how-it-works/refusal.md), and has direct ENA
`fastq_ftp` URLs and `fastq_md5` checksums for every run. Standard *E. coli* OP50, HT115, or NA22
bacterial lawns serve only as worm food. None of these studies sequences or counts bacterial
transcripts alongside worm RNA, and none adds ERCC or foreign-species RNA spike-ins.

| GSE | BioProject | Shape | Samples / runs | Layout and read length | ENA FASTQ in GB | Paper in store | Overlap | Kit, RNA kind, and design |
| --- | --- | --- | ---: | --- | ---: | --- | --- | --- |
| `GSE159077` | `PRJNA667640` | `bulk_se` | `6 / 6` | `SINGLE`, `110 bp` | `3.205` | yes, `PMC8748497` | none | `whole_cell` poly(A) TruSeq v2; wild-type N2 vs `grh-1` overexpressor young adults, 3 each |
| `GSE146932` | `PRJNA612496` | `bulk_se` | `6 / 6` | `SINGLE`, `50 bp` | `5.228` | yes, `PMC7565041` | none | `whole_cell` Ribo-Zero stranded total RNA; dissected germline of wild-type N2 vs `set-2(bn129)`, 3 each |
| `GSE108005` | `PRJNA422207` | `bulk_se` | `6 / 6` | `SINGLE`, `50 bp` | `5.688` | yes, `PMC6045774` | none | `whole_cell` poly(A) TruSeq v2; L4 wild-type N2 vs neuronal `HSP-90::GFP` overexpressor, 3 each |
| `GSE145123` | `PRJNA606076` | `bulk_se` | `6 / 6` | `SINGLE`, `51 bp` | `5.704` | yes, `PMC8585009` | none | `whole_cell` poly(A) NEBNext; young-adult wild-type N2 vs neuronal `HSF-1` overexpressor, 3 each |
| `GSE89783` | `PRJNA353279` | `bulk_se` | `6 / 6` | `SINGLE`, `50 bp` | `6.244` | yes, `PMC6777940` | none | `whole_cell` poly(A) TruSeq v2 oligo-dT; L4 wild-type N2 vs `nhr-14(tm1473)` null, 3 each |
| `GSE143618` | `PRJNA601121` | `bulk_se` | `12 / 12` | `SINGLE`, `51 bp` | `13.482` | yes, `PMC7746234` | none | `ribosome_bound` sucrose-gradient polysome RNA for 6 + `whole_cell` total mRNA for 6; control vs `nsun-1` RNAi |
| `GSE158836` | `PRJNA666675` | `bulk_pe` | `6 / 6` | `PAIRED`, `2x145-150 bp` | `3.323` | yes, `PMC7578352` | none | `whole_cell` poly(A); `sdhb-1(gk165)` deletion and `R244H` point mutant vs N2 L2, L3, L4 and transgenic control |
| `GSE288007` | `PRJNA1215438` | `bulk_pe` | `6 / 6` | `PAIRED`, `2x150 bp` | `6.357` | yes, `PMC11828484` | none | `whole_cell` poly(A) magnetic beads; day-1 adult wild-type vs `fmo-4` overexpressor, 3 each |
| `GSE140866` | `PRJNA591182` | `bulk_pe` | `6 / 6` | `PAIRED`, `2x101 bp` | `9.840` | yes, `PMC7686365` | none | `whole_cell` poly(A); young-adult wild-type N2, `hlh-11` knockout, and `hlh-11` overexpressor, 2 each |
| `GSE128968` | `PRJNA529590` | `bulk_pe` | `6 / 6` | `PAIRED`, `2x75 bp` | `11.409` | yes, `PMC6914338` | none | `whole_cell` poly(A) TruSeq stranded; L4 wild-type N2 vs `mir-1(gk276)` mutant, 3 each |
| `GSE292447` | `PRJNA1238779` | `bulk_pe` | `6 / 6` | `PAIRED`, `2x101 bp` | `11.961` | yes, `PMC12481285` | none | `whole_cell` poly(A) TruSeq Stranded mRNA; `100 uM` ilimaquinone vs vehicle for 11 days, 3 each |
| `GSE281157` | `PRJNA1182399` | `bulk_pe` | `12 / 12` | `PAIRED`, `2x51 bp` | `18.489` | yes, `PMID:40199585` | `standard-set` | `whole_cell` NEBNext Ultra II; wild-type N2, `daf-16`, `daf-18`, and `daf-16;daf-18` starved L1, 3 each |
| `GSE206676` | `PRJNA851748` | `bulk_multirun` | `12 / 24` | `PAIRED`, `2x50-51 bp`, `2` runs/Sample | `2.309` | yes, `PMC9635660` | none | `whole_cell` poly(A) NEXTFLEX Rapid Directional; adult males across 4 auxin-depletion groups, 3 each |
| `GSE154322` | `PRJNA645888` | `bulk_multirun` | `6 / 24` | `SINGLE`, `80 bp`, `4` runs/Sample | `4.171` | yes, `PMC7954028` | none | `whole_cell` poly(A); wild-type N2 vs `linc-4` CRISPR deletion, 3 each across 4 NextSeq lanes/Sample |
| `GSE132594` | `PRJNA548517` | `bulk_multirun` | `12 / 24` | `SINGLE`, `51 bp`, `2` runs/Sample | `6.294` | yes, `PMC7240216` | none | `whole_cell` poly(A) TruSeq v2; `2x2` wild-type vs `dlk-1` mutant with `0` or `1 mM` fluvastatin, 3 each |
| `GSE107799` | `PRJNA421426` | `bulk_multirun` | `8 / 32` | `PAIRED`, `2x75 bp`, `4` runs/Sample | `8.428` | no | none | `whole_cell` RiboGone + `SMARTer` low-input; `2x2` L4 N2 vs `nhr-49(nr2041)` with or without `7.5 mM` tBOOH |
| `GSE276882` | `PRJNA1159334` | `bulk_multirun` | `6 / 24` | `PAIRED`, `2x74 bp`, `4` runs/Sample | `15.103` | yes, `PMC11513083` | none | `whole_cell` total RNA-seq; L4 `mtx-2(gk444)` knockout vs wild-type N2, 3 each across 4 NextSeq lanes/Sample |
| `GSE151164` | `PRJNA635013` | `bulk_multirun` | `12 / 85` | `SINGLE`, `50 bp`, `6-8` runs/Sample | `11.833` | yes, `PMC7337877` | `standard-set` | `whole_cell` poly(A) NEBNext; `2x2` L4 wild-type N2 vs `affl-2` mutant with or without heat shock, 3 each |

Checking special bulk varieties exposed two archive traps, so both Series stay out of the
shortlist:

- **INTACT nuclear RNA-seq filed as `RIP-Seq` in `GSE188489`, 6 Samples, 24 runs, 7.185 GB SRA.**
  The study isolates pan-neuronal nuclei by immunoprecipitation and makes Tecan Universal RNA-seq
  libraries, yet every Sample sets `Sample_library_strategy` to `RIP-Seq`. By the refusal rule, a
  supported nuclear method filed under an off-list archive strategy raises `ask` with
  `technology_unclear`.
- **Three FASTQ files per paired-end run on ENA in `GSE156717`, 6 Samples, 6 runs, 12.622 GB ENA.**
  This neuronal `FLAG-RPL-18` TRAP-seq study fits `ribosome_bound`, yet ENA publishes an unpaired
  singleton file beside `_1.fastq.gz` and `_2.fastq.gz` for every run while SRA's `Read@average`
  table is empty. `GSE143618` covers `ribosome_bound` through `polysome RNA-seq` without that file
  layout.

## Single-cell 10x candidates

Reading all 94 single-cell or low-input non-SuperSeries and checking every Series with a 24 to
32 bp read length identifies **all 19 10x Genomics Series** in the 991 non-SuperSeries pool. ENA
`filereport` checks and `128 KB` HTTP `206` Range probes across the pool expose a sharp split
between ENA's generated FASTQ files and NCBI SRA's `.sra` archives.

Whenever a 10x run holds three or four reads per spot in SRA, combining 8 or 10 bp sample indices
with a 26 to 29 bp barcode read and a 55 to 96 bp cDNA read, ENA's generated `fastq_ftp` omits a
required read. In `GSE226715`, `GSE179484`, `GSE305031`, `GSE288912`, and `GSE286418`, ENA serves
one FASTQ file per run holding only cDNA. In `GSE153535` run `SRR12116726`, ENA serves two FASTQ
files per run, yet the `128 KB` Range probe shows that `_1.fastq.gz` is the `8 bp` sample index and
`_2.fastq.gz` is the `28 bp` cell barcode with an `89.61%` hit rate on `3M-february-2018`, while
the `96 bp` cDNA read, `37.7 GB` in the original upload, is absent from ENA. None of the 19 Series
has `submitted_ftp` files hosted on ENA. ENA `fastq_ftp` serves **both** barcode and cDNA FASTQ
files for every Sample only when the library ran symmetrically at `2x150` or `2x151 bp`.

| GSE | BioProject | Chemistry and `rna_type` | Samples / runs | ENA FASTQ in GB | SRA `.sra` in GB | ENA `fastq_ftp` has R1 + R2 | Paper in store | Overlap | Live `3M-february-2018` hit rate and notes |
| --- | --- | --- | ---: | ---: | ---: | --- | --- | --- | --- |
| `GSE272897` | `PRJNA1139204` | `10x-3p-gex-v3.1` LT, `whole_cell` | `2 / 2` | `4.027` | `3.302` | yes, `2/2` Samples at `2x151 bp` | no | none | `87.95%` on `SRR29932103_1`; N2 vs `spr-5;met-2` `100-200` cell embryos |
| `GSE314726` | `PRJNA1392502` | `10x-3p-gex-v3`, `whole_cell` | `3 / 3` | `150.118` | `116.292` | yes, `3/3` Samples at `2x151 bp` | yes, `PMC12776094` | `standard-set(GSE234962)` | `94.57%` on `SRR36562744_1`; FACS motor neurons in `unc-3(n3435)`, 3 replicates |
| `GSE234962` | `PRJNA983807` | `10x-3p-gex-v3`, `whole_cell` | `4 / 4` | `158.060` | `185.628` | yes, `4/4` Samples at `2x150-151 bp` | yes, `PMC11091551` | `standard-set`; `benchmark` | `95.56%` on `SRR24923841_1`; FACS motor neurons from 2 reporter strains, 2 each |
| `GSE265917` | `PRJNA1104683` | `10x-3p-gex-v3.1`, `nuclear` | `4 / 4` | `260.792` | `213.048` | yes, `4/4` Samples at `2x150 bp` | no | none | `96.82%` on `SRR28809604_1`; FACS whole-body nuclei across 4 `ent-1` and `ent-2` conditions |
| `GSE226715` | `PRJNA941276` | `10x-3p-gex-v3`, `whole_cell` | `3 / 12` | `4.067` cDNA only | `5.782` | no, R1 + R2 in SRA at `8+28+55 bp` | yes, `PMC10289653` | none | Young-adult N2 whole-worm dissociation, 3 replicates; needs `fasterq-dump --include-technical` |
| `GSE256266` | `PRJNA1078821` | `10x-3p-gex-v3.1`, `nuclear` | `4 / 8` | `24.309` | `23.969` | partial, `2/4` Samples on ENA and `4/4` in SRA | yes, `PMC12354267` | `standard-set`; `benchmark` | `95.15%` on `SRR28034797_1` at `28+90 bp`; adult pan-glial nuclei in hermaphrodites and males |
| `GSE288912` | `PRJNA1220007` | `10x-3p-gex-v3`, `whole_cell` | `12 / 48` | `43.827` cDNA only | `45.467` | no, R1 + R2 in SRA at `8+28+56 bp` | yes, `PMC12424674` | none | Larval 18 to 24 h FACS timecourse, 4 timepoints x 3 pools; needs `fasterq-dump --include-technical` |

The remaining 12 of the 19 10x Series in the pool do not fit a small stage 3 run:

- **Refused or conflicted across 4 Series.** `GSE208154`, with 11 Samples and `89.4 GB` in SRA,
  holds only Cell Ranger BAM files and triggers `barcodes_only_in_bam`. `GSE292756`, with 14
  Samples and `170.1 GB` in SRA, includes *Caenorhabditis briggsae* Samples under `taxid 6238` and
  triggers `species_not_on_list`. `GSE179484`, with 2 Samples, 8 runs, and `22.4 GB` in SRA, names
  `Chromium Next GEM Single Cell 3' Kit v3.1` in its protocol while its SRA runs hold `26 bp` R1
  reads at `8+26+57 bp`, colliding with v3.1's `28 bp` minimum, and ENA dropped R1. `GSE126954`,
  with 8 Samples, 966 runs, and `131.0 GB` in SRA, uses 10x 3' v2, ties with 5' v2 on bytes for an
  `ask`, and already sits in `standard-set` and `benchmark`.
- **Missing a read on ENA and over `30 GB` across 4 Series.** `GSE305031`, with 1 Sample and
  `32.0 GB` in SRA on GEM-X 3' v4 in `benchmark`, and `GSE286418`, with 12 Samples and `173.8 GB`
  in SRA, serve only cDNA on ENA. `GSE344299`, with 8 Samples and `105.9 GB` in SRA, serves both
  files on ENA only for its four NovaSeq X batch-2 Samples, which hit `3M-february-2018` at
  `80.89%`. `GSE153535`, with 9 Samples and `270.6 GB` in SRA, drops the `96 bp` cDNA read on ENA.
- **Over `700 GB` across 4 Series.** `GSE310667` at `715.0 GB` in `standard-set`, `GSE136049` at
  `782.6 GB`, `GSE208229` at `1,033.9 GB`, and `GSE229022` at `1,273.7 GB` in `benchmark` are too
  large for a quick two-site run. For comparison outside GEO Series, the three SRA-only
  *C. elegans* 10x BioProjects in `evals/benchmark-datasets.tsv` are also large on ENA:
  `PRJNA1195922` is `195.2 GB`, `PRJNA1027859` is `203.3 GB`, and `PRJNA658829` is `405.2 GB`.

One detail on `GSE272897` matters for
[Which three studies stage 3 runs, and who runs which](https://github.com/liuhlab/seqforge/issues/821).
Its protocol names `Chromium Next GEM Single Cell 3' LT Reagent Kits v3.1 (Dual Index)`. Cell
Ranger ships a `9,216`-barcode subset list, `9K-LT-march-2021`, for the Low Throughput chip, and
every barcode in that subset sits inside `3M-february-2018`, as the `87.95%` exact zero-mismatch
hit rate on `SRR29932103_1.fastq.gz` confirms. Both `lookup_technology` and the byte scorer map
`GSE272897` to `10x-3p-gex-v3` and `10x-3p-gex-v3.1` with `soloBarcodeReadLength: 0`. Two
independent sites running `seqforge` will compile and count identical matrices against
`3M-february-2018`, although one-mismatch rescues test the full `6.79M` list rather than the `9K`
subset.

## Options for discussion in the selection ticket

This note makes no selection. To help
[Which three studies stage 3 runs, and who runs which](https://github.com/liuhlab/seqforge/issues/821)
pair two distinct bulk shapes with one small 10x study at zero overlap with `standard-set`,
`benchmark`, and stage 2's refusal lists:

- **Two bulk RNA-seq runs covering single-end, paired-end, and multi-run pooling in under `11 GB`
  combined.** Pairing `GSE288007` in `bulk_pe` at `6.357 GB` across 6 Samples and 6 `2x150 bp` runs
  with `GSE154322` in `bulk_multirun` at `4.171 GB` across 6 Samples and 24 single-end `80 bp`
  NextSeq runs exercises both `PAIRED` and `SINGLE` alignment in `map/star` and tests multi-run
  merging in `10.5 GB` of FASTQ downloads, or `7.5 GB` if `GSE158836` at `3.323 GB` replaces
  `GSE288007`. Pairing `GSE159077` at `3.205 GB` or Ribo-Zero stranded `GSE146932` at `5.228 GB` in
  `bulk_se` with `GSE206676` at `2.309 GB` across 12 Samples and 24 paired-end runs in
  `bulk_multirun` tests single-run single-end plus two-run paired-end in `5.5` to `7.5 GB` total.
  All five have open-access papers in the paper store and zero overlap. If stage 3 also wants a
  non-`whole_cell` bulk RNA label, `GSE143618` at `13.482 GB` pairs 6 sucrose-gradient
  `polysome RNA-seq` Samples under `ribosome_bound` with 6 total-mRNA Samples under `whole_cell`.
- **One 10x single-cell run, depending on how
  [Check container runtime, reference setup and archive access on both sites](https://github.com/liuhlab/seqforge/issues/818)
  fetches reads.**
  - **Direct ENA `fastq_ftp` download with `curl` only.** `GSE272897`, with 2 Samples, 2 runs,
    `4.027 GB` on ENA, and zero overlap, is the only small *C. elegans* 10x Series on ENA with both
    barcode and cDNA FASTQ files present for every Sample. It links no paper in the store yet, so
    its study reading rests on the GEO records alone. The smallest ENA-direct alternative with a
    fetched paper is `GSE314726` at `150.118 GB` across 3 Samples, which links into
    `standard-set`'s `GSE234962` group.
  - **NCBI SRA download via `fasterq-dump --include-technical --split-files`.** `GSE226715`, with 3
    Samples, 12 runs, `5.782 GB` in `.sra`, `PMC10289653` fetched, and zero overlap, gives a
    canonical `28+55 bp` 10x 3' v3 study with an open-access paper at `5.8 GB` of archive transfer.
    `GSE288912`, with 12 Samples, 48 runs, `45.467 GB` in `.sra`, `PMC12424674` fetched, and zero
    overlap, gives a four-timepoint larval design when a multi-group single-cell study is worth a
    larger download.

## Method and verification

1. **Store extraction.** One read-only script queried `builds/20261107T163933Z` of
   `<datalake>/geo-sra-store` through `labdata.store.reader.BuildReader` and
   `<datalake>/paper-store` tables `papers.parquet` and `paper_info.parquet` through DuckDB. It
   extracted all 1,011 *C. elegans* easy Series and all 45,262 linked GEO Sample, SRA experiment,
   and SRA run records without touching raw FASTQ archives.
2. **Overlap index.** A script checked every candidate Series and its linked BioProject against 296
   unique accessions collected from `evals/standard-set/pick.yaml`, covering 50 picked studies,
   their linked Series, and 14 spares, `evals/benchmark-datasets.tsv`, `evals/cases/`,
   `docs/how-it-works/refusal.md`,
   `origin/research/refusal-candidates:docs/research/refusal-candidates-2026-12-30.tsv`, and the 12
   stage 2 trial Series: `GSE97461`, `GSE329430`, `GSE131351`, `GSE141851`, `GSE128273`,
   `GSE193728`, `GSE115612`, `GSE202985`, `GSE294343`, `GSE280474`, `GSE306052`, and `GSE165874`.
3. **ENA and bounded head verification.** `seqforge.io.remote.ena_filereport` fetched live
   `read_run` rows for 36 BioProjects, covering 33 GEO Series plus `PRJNA1027859`, `PRJNA1195922`,
   and `PRJNA658829`. The script filtered each BioProject to the target Series' own `SRR` runs and
   checked `fastq_ftp`, `fastq_md5`, and `fastq_bytes`. For every 10x Series with at least two
   FASTQ files per run on ENA, `FastqHead.read` over a `128 KB` HTTP `206` Range request under a
   500-read and `256 KB` decompressed budget measured read lengths and `onlist_hit_rate` against
   `DEFAULT_REGISTRY`.
4. **Verbatim quote check.** The script that wrote
   [`stage3-celegans-candidates-2026-12-31.tsv`](stage3-celegans-candidates-2026-12-31.tsv)
   asserted that every `supporting_quote` string matches the named GEO Series or Sample field
   character for character in build `20261107T163933Z`.

## Limits

- **No bulk FASTQ bytes probed.** We verified bulk candidates through GEO text, SRA `Read@average`
  statistics, and ENA `filereport` file counts, byte sizes, and MD5 checksums, without
  range-reading bulk FASTQ heads. An unannounced barcode or broken gzip member in a bulk run would
  appear only at `seqforge probe` or download time.
- **Full paper texts unread.** Paper-store checks verified `papers.parquet` status, `pmcid`, and
  non-retraction. Verdicts on the 25 candidates rest on the GEO Series and Sample records plus
  `128 KB` FASTQ heads for the 10x runs. A spike-in or sample-pooling step mentioned only in a
  paper's methods section and omitted from GEO would not appear until `seqforge study run` reads
  the paper.
- **Store snapshot date.** Store counts reflect build `20261107T163933Z` from `2026-11-07`
  snapshots, which index no DOI-only paper links. `GSE272897`, `GSE265917`, and `GSE107799` may
  have preprints or journal articles linked only by DOI.

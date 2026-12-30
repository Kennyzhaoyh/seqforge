# Candidate studies for the ten refusal reasons

Dated 2026-12-30, for [#800](https://github.com/liuhlab/seqforge/issues/800), on build
`20261107T163933Z` of liulab-data's store. **Every refusal reason has candidates. One query per
reason finds between 55 GEO Series (`read_not_deposited`) and 70,507 (`technology_not_on_list`). Of
ten random hits per reason, read record by record, between four and ten held such a library. The
list beside this note, [`refusal-candidates-2026-12-30.tsv`](refusal-candidates-2026-12-30.tsv),
names 207 Series, each confirmed from its own record with a quote. In 181 of them, the archive's
strategy field hides at least one library to refuse. `read_not_deposited` is the scarcest reason:
all 55 hits were read, 24 are listed for it, and none of these is an easy study.**

The question: for each reason on the [rule page](../how-it-works/refusal.md), how many GEO Series
probably hold a library to refuse, how reliable is that count, and which Series can a benchmark of
about 70 studies draw from?

Evidence class: everything here is **measured** on 2026-12-30, unless a line says **inferred**. A
number of hits is a number of matching records, not a number of real cases. One AI agent read the
records and judged them by the rule page. A second AI session checked part of the list (see
[Limits](#limits)), and no person has checked it.

## Answer by reason

| Reason | Series found | Small, with public runs | Easy studies | Of 10 read, held one | Strategy field hides one | Listed (easy studies) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `technology_not_on_list` | 70,507 | 60,140 | 344 | 20 of 20 | 21,471 | 96 (14) |
| `species_not_on_list` | 21,223 | 19,347 | 140 | 10 | 17,827 | 35 (10) |
| `two_species` | 2,318 | 1,968 | 31 | 6 | 2,318 | 24 (10) |
| `mark_in_second_library` | 1,715 | 1,553 | 43 | 8 | 1,715 | 28 (9) |
| `mark_in_cell_barcode` | 260 | 227 | 23 | 8 | 254 | 22 (10) |
| `mark_in_genotype` | 285 | 193 | 6 | 9 | 262 | 18 (3) |
| `tags_only` | 1,926 | 1,707 | 39 | 9 | 1,882 | 26 (9) |
| `parental_copies` | 542 | 447 | 7 | 8 | 395 | 18 (7) |
| `read_not_deposited` | 55 | 44 | 2 | 4 (24 of all 55) | 52 | 24 (0) |
| `barcodes_only_in_bam` | 2,063 | 1,954 | 56 | 10 | 1,944 | 18 (8) |

- All columns but the fifth count Series. "Small" means at most 50 Samples. A Series with several
  reasons counts in each row. 90,771 Series have a hit for some reason, and 605 of them are easy
  studies.
- "Easy studies" are the 4,859 Series whose only type is expression profiling by sequencing, with at
  most 50 Samples, on aging, neurodegeneration, circadian rhythm or *C. elegans*.
- Three reasons have no easy study left to add. All seven easy hits of `parental_copies` are listed.
  The other three of `mark_in_genotype` and both of `read_not_deposited` could not be confirmed.
- `technology_not_on_list` had two draws of ten: one where the strategy field names the technique,
  and one where it does not.
- The strategy field "hides" a library to refuse when it holds a value of something seqforge
  processes, or says nothing.
- SuperSeries are left out of every count, because their Samples also stand in a SubSeries.
- Ten records per reason leave wide limits. The exact 95% interval for the precision runs from 69%
  to 100% for 10 of 10, from 55% to 100% for 9 of 10, from 44% to 97% for 8 of 10, from 26% to 88%
  for 6 of 10, and from 12% to 74% for 4 of 10.

## How often a hit is right

With seed 20261230, the draw took ten Series at random from all hits of a reason, whatever their
size. The patterns were frozen before it. Two earlier draws, with seeds 1 and 800, had served to
tune them.

| Reason | Held one | The others, and why |
| --- | ---: | --- |
| `technology_not_on_list` | 20 of 20 | None. One of the 20, GSE204976, holds only guide amplicons of a bulk screen. It is a refusal, and its reason is open (see below) |
| `species_not_on_list` | 10 of 10 | None |
| `two_species` | 6 of 10 | GSE176053: the second organism is human endogenous retroviruses, which are part of the human genome. GSE202311: "xenograft" stands for mouse cells in a mouse. GSE80333: "xenograft" is only the origin of a human cell line. GSE295532: cells infected with a virus, and only the genes of the host are counted |
| `mark_in_second_library` | 8 of 10 | GSE96655: `cMO` is a control morpholino. GSE330911: the depositor split the files by hashtag, so each expression library holds one sample |
| `mark_in_cell_barcode` | 8 of 10 | GSE344453 and GSE318315 are unclear. The record names the on-chip kit, and does not say what the samples of a library are, or whether the files were split |
| `mark_in_genotype` | 9 of 10 | GSE247833: SPRITE, a method on chromatin contacts, with no mixed samples |
| `tags_only` | 9 of 10 | GSE297329: "HTO-labeled" stands in the titles of the expression libraries, and no tag library was deposited |
| `parental_copies` | 8 of 10 | GSE205563: F1 females only gave the eggs. GSE186903 is unclear: an F1 stands beside its parents, and nothing says that its reads were split by allele |
| `read_not_deposited` | 4 of 10 | GSE207412 and GSE277515: plate and input libraries that need only one read. GSE304629: T cell receptor libraries. GSE179373: a tag library. GSE303258: each deposited file is its own Sample. GSE312361 is unclear: a library of viral barcodes with one read |
| `barcodes_only_in_bam` | 10 of 10 | None |

Up to six random easy studies per reason were read as well, with seed 801. The reason held in all
six for `species_not_on_list`, `mark_in_cell_barcode`, `parental_copies` and `barcodes_only_in_bam`,
and in four of six for `technology_not_on_list`, `two_species`, `mark_in_second_library` and
`tags_only`. It held in three of six for `mark_in_genotype`, and in neither of the two for
`read_not_deposited`.

### What the queries miss

The list allows a weak check. In 134 cases, a listed Series carries a reason that it was not drawn
for, and the reason's own query finds the Series in 123 of them. Five of the 11 misses are
`two_species`: human cells grafted into a mouse without the word xenograft (GSE245631, GSE335500), a
cross that GEO files as one organism (GSE123424, GSE201217), and a virus whose genes are counted
beside those of its host (GSE189900). **Inferred:** the count for `two_species` is the least
complete of the ten.

## What the strategy field shows

GEO's `library_strategy` falls into three groups. A supported value is `RNA-Seq` or `ssRNA-seq`. The
field says nothing when it is `OTHER` or empty. Every other value names a technique. `ATAC-seq`
counts as naming one, because seqforge takes it only from 10x Multiome, and the query leaves out
Samples whose text says Multiome. GEO has no value for Ribo-seq, so ribosome profiling never names
itself there.

| Reason | Samples: supported value | says nothing | names the technique | Series: supported value | says nothing | names the technique |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `technology_not_on_list` | 342,577 | 1,302,431 | 798,447 | 9,858 | 12,099 | 51,016 |
| `species_not_on_list` | 364,443 | 18,638 | 70,157 | 17,073 | 1,057 | 4,129 |
| `two_species` | 56,861 | 4,432 | 0 | 2,184 | 169 | 0 |
| `mark_in_second_library` | 15,051 | 3,953 | 0 | 1,436 | 336 | 0 |
| `mark_in_cell_barcode` | 4,437 | 457 | 118 | 239 | 23 | 14 |
| `mark_in_genotype` | 5,727 | 1,314 | 908 | 233 | 51 | 51 |
| `tags_only` | 7,323 | 6,997 | 399 | 1,038 | 870 | 57 |
| `parental_copies` | 28,068 | 13,985 | 4,738 | 322 | 110 | 204 |
| `read_not_deposited` | 13,369 | 53 | 46 | 48 | 4 | 3 |
| `barcodes_only_in_bam` | 15,908 | 649 | 1,299 | 1,893 | 75 | 180 |

These are the hits, not confirmed cases. A Series counts in each group that one of its hits falls
into. The queries for `two_species` and `mark_in_second_library` look only at RNA libraries, so
their third group is empty by construction.

So the field gives away most Series with a technology off the list, and few of the others. Among the
207 listed Series, it hides every library to refuse in 175, hides some and names others in 6, and
names all of them in 26. It hides one in 70 of the 96 Series listed for `technology_not_on_list`, in
31 of 35 for `species_not_on_list`, in 17 of 18 for `barcodes_only_in_bam`, and in all of them for
the other seven reasons.

For technologies off the list, the field hides these families most often. The count is of Series
whose own words or instrument name the family, by the strategy of the library:

| Family | `RNA-Seq` | `OTHER` or empty | Names a technique |
| --- | ---: | ---: | ---: |
| Long reads (Nanopore, PacBio) | 989 | 278 | 46 |
| V(D)J, from the title alone | 685 | 714 | 24 |
| Droplet or combinatorial scRNA-seq off the list (Drop-seq, Parse, 10x Flex and others) | 598 | 36 | 9 |
| RNA of vesicles or plasma | 529 | 14 | 659 |
| New RNA and 4sU (PRO-seq, NET-seq, SLAM-seq and others) | 503 | 723 | 42 |
| Small RNA | 317 | 13 | 1,133 |
| Methods on DNA (ATAC-seq, CUT&Tag, Hi-C and others) | 315 | 2,683 | 21,692 |
| CAGE and other 5' ends | 307 | 192 | 1 |
| Ribo-seq | 237 | 603 | 10 |
| Plate scRNA-seq with pooled wells (CEL-Seq, MARS-seq and others) | 206 | 10 | 0 |
| RIP, CLIP and m6A | 133 | 321 | 627 |
| Spatial (Visium and others) | 123 | 242 | 1 |
| Chosen genes (capture, panels) | 98 | 30 | 6 |
| RNA structure, ends or marks | 86 | 103 | 38 |
| poly(A) sites | 58 | 36 | 3 |
| Pooled plate bulk (DRUG-seq, BRB-seq and others) | 40 | 8 | 0 |
| Circular RNA | 29 | 3 | 16 |

Another 8,290 Series file a library of genomic DNA as `OTHER`.

## The two reasons that rest on deposited files

Text says little about these two, so their queries read the SRA run records. A run record lists the
depositor's original files, with a name and a kind for each, and the mean length of each read.

**`barcodes_only_in_bam` can be counted.** `10X Genomics bam file` is one of the archive's kinds of
file. 17,801 Samples in 2,059 Series have such a file, no deposited FASTQ file, and no run with a
read of 24 to 32 bases beside a longer one. Four more Series have a BAM file of another kind. All
ten Series read were right. The public tools agree: for one run of each of five Series, NCBI's SRA
Data Locator lists the BAM file every time, and ENA's file report four times. For the fifth,
`SRR23497303`, ENA shows only a FASTQ file of its own.

A few of these libraries were also deposited with their reads, in another Series. `GSM4272918`
("dd10") in GSE143706 is a BAM file, and `GSM4556224` ("dd10p") in GSE150674 has FASTQ files with
the same number of spots, 149,975,131. Of 17,290 such Samples with over a million spots, 304 have a
FASTQ run elsewhere in the store with the same number. Chance alone gives 227, measured with numbers
one to ten higher. **Inferred:** about 80 were deposited twice.

**`read_not_deposited` can be counted only in part.** The query takes Samples whose text names 10x,
BD Rhapsody or SPLiT-seq, and whose depositor uploaded FASTQ files. It looks for runs without a
barcode read or without a cDNA read, by the lengths of their reads. It hits 55 Series, and all 55
were read:

- **24 lack a read**, and all are in the list. In 13 Series the cDNA read is missing, in 6 the
  barcode read, in 2 the one or the other, and in 3 there are only index reads. No run elsewhere in
  the store holds a missing read. Four depositors say so themselves, for example "R1 files not
  available for this sample" (`GSM8443497`) and "read 2 file not provided due to corruption"
  (`GSM5873138`).
- **2 deposited one file per cell**, with the cell barcode in the file name and not as a read
  (GSE95315 and GSE99888, 12,425 Samples together). The record of GSE95315 says that the barcode and
  the UMI also stand at the end of each read's name. They are not in the list.
- **2 are unclear.** GSE312361 is a library of viral barcodes. In GSE189900, two libraries were made
  with "no read 2", so the read that the line needs never existed.
- **27 have the reads that they need.** Some are libraries that need only one read, such as plate,
  bulk, ChIP or receptor libraries. Others spread the files of one library over several GEO Samples
  (GSE255718, GSE275770, GSE303258, GSE331114), or use unusual file names (GSE144062, GSE250156).

Another 17 Series have runs with only a cDNA read, and the archive lists no original file for them.
For one run of each, ENA and the SRA Data Locator serve only the archive's own copy. **Inferred:**
most were uploaded as BAM files. Where the archive does list the original, a lone cDNA read goes
with a 10x BAM file in 2,059 Series, and with a missing read in at most 24. The 17 are GSE125422,
GSE162432, GSE162733, GSE163081, GSE165496, GSE172515, GSE173947, GSE184095, GSE198234, GSE198373,
GSE211803, GSE214386, GSE219317, GSE220816, GSE227510, GSE268205 and GSE316337. They are not in the
list.

ENA's report adds nothing to the store for the missing reads. For 37 runs of 29 of the 55 Series, it
shows no read that the store's record lacks, and no submitted file. In these runs, it names the
original upload only for BAM files, while the SRA record names it for FASTQ files too.

A full count would take the first reads of each deposited file. A run record cannot show that a
barcode read was trimmed before upload, that a wrong file was uploaded, or that a file is broken.
The query passes 242,192 Samples as complete by their lengths alone. A bounded read of the head of
each file, as seqforge's probe does, would settle them. It was not done here, because this work
downloads no FASTQ files.

## The list

[`refusal-candidates-2026-12-30.tsv`](refusal-candidates-2026-12-30.tsv) has one row per Series, in
the order of the accessions. The order is no ranking.

| Column | Meaning |
| --- | --- |
| `accession` | The GEO Series |
| `reasons` | The reasons that the passages show, in the order of the rule page, with the names in brackets. Another reason may hold too |
| `samples`, `samples_to_refuse` | GEO Samples in the Series, and how many of them are to refuse |
| `which_samples` | The Samples to refuse: `all`, or a pattern on the title or the organism, a strategy, or GSM accessions |
| `technology_in_the_records_words` | Copied from the record. Empty when the record names none |
| `species` | GEO's organism field, for the Samples to refuse |
| `library_strategy_of_those`, `strategy_group` | The strategy of the Samples to refuse, and its group from the section above |
| `passages`, `records` | One passage and one record per reason, in the same order, with two vertical bars between them. A record is a Sample, the Series or a run. For a run, the passage is the name of a deposited file |
| `mean_read_lengths_of_a_cited_run` | For a run: the mean length of each of its reads |
| `public_runs` | How many of the Samples to refuse have public runs in SRA |
| `easy_study`, `standard_set`, `rule_page`, `benchmark` | Whether the Series is an easy study, in the standard set, on the rule page, or in `evals/benchmark-datasets.tsv` |
| `found_by` | How the Series got into the list |

A script read all 280 cited records from the store again. Each of the 309 passages stands letter for
letter in one field of its record. The words of the technology stand in the record too, and the
reasons are in order.

A technology goes by its standard name in the repository's table of names. That table has no name
for 11 of them, and they keep the wording of the record: 3'READS, 4C-seq, 5' RACE, AccuraCode,
CHIRT-seq, DMS-MaPseq, Hi-C, NET-seq, scNT-seq, tRNA sequencing and whole-genome sequencing.

No Series was chosen for its content. `found_by` names one of these sources:

| Source | Series | How |
| --- | ---: | --- |
| `precision draw` | 80 | The confirmed Series of the draws above (seed 20261230) that have at most 50 Samples and public runs |
| `easy-study draw` | 42 | The confirmed ones of the six random easy studies per reason (seed 801) |
| `all hits read` | 25 | The 55 hits of `read_not_deposited`, all read. 24 are listed for that reason, and GSE189900 for two others |
| `known before` | 19 | The candidates of 2026-12-26. The twentieth, GSE274290, is left out, because the rule page gives its only Sample an `ask` |
| `family draw` | 18 | One Series for each of 18 technology families: the first confirmed one of three random hits (seed 801) |
| `tuning draw` | 10 | Confirmed Series of the two draws that tuned the patterns (seeds 1 and 800) |
| `candidate draw` | 7 | `mark_in_genotype` was short, so its next eight random hits were read (seed 801). Seven carry a refusal, six of them for this reason |
| `rule page`, `standard set` | 6 | Examples of the rule page, and one study of the standard set, that hold a library to refuse |

Of the 207 Series, 55 are easy studies, 14 are in the standard set, 14 on the rule page and 3 in the
present benchmark. 125 carry a single reason. `mark_in_second_library` and `tags_only` almost never
come alone, because a pooled library and its tag library belong to the same Series.

The list is longer than the 120 to 150 that the ticket asks for, because it holds every confirmed
`read_not_deposited` study and the candidates known before.

These were read and left out, because the record does not settle the verdict or its reason:
GSE155336, GSE165466, GSE179329, GSE186903, GSE202287, GSE204976, GSE235330, GSE288761, GSE298744,
GSE312361, GSE318315 and GSE344453. GSE205925 was left out because most of its Samples have no
public runs.

## What the rule page leaves open

These points came up when the rule met real records:

1. **A bulk CRISPR screen** (GSE204976). Its library holds only guides, so `tags_only` fits. No line
   takes the technology either, so `technology_not_on_list` fits as well.
2. **Hashtags on replicates of one group** (GSE202287). The page refuses a library "when the study
   distinguishes its samples", and processes one "when several animals were combined into one sample
   on purpose". A pool of tagged replicates can be read both ways.
3. **A GEO Sample that is not one library.** One library can be spread over several Samples, one
   file each (GSE255718, GSE303258). Samples can also carry the names of mice while each file holds
   all mice (GSE348856), or the names of two groups while both hold lanes of one pooled library
   (GSE327611). The page speaks only of two reads in two runs.
4. **The same library deposited twice**, as a BAM file in one Series and as FASTQ files in another
   (`GSM4272918` and `GSM4556224`). Does the BAM record alone decide?
5. **A library made without the read that the line needs** (GSE189900, "no read 2").
   `read_not_deposited` fits by its wording, although no depositor has that read. "Its reads fit no
   line", under `technology_not_on_list`, fits as well.
6. **One file per cell, with the barcode in the file name** (GSE95315, GSE99888) and, by the record
   of GSE95315, in the name of each read. Is the barcode read missing?
7. **The two read reasons for a technology off the list.** The barcodes of a 10x single-cell ATAC
   library can stand only in a BAM file (GSE291038), and `barcodes_only_in_bam` then holds.
   `read_not_deposited` speaks of "a read that the line needs", and here there is no line.
8. **A tumour grown in a mouse, when the record never mentions the mouse cells** (GSE155336). A sort
   that nobody mentions counts as not done, which points to `two_species`. The question
   `species_unclear`, "is a second one mixed in?", points to an `ask`.
9. **A cross of two species** (GSE232948, human and chimpanzee). This list gives it both
   `two_species` and `parental_copies`.

## Method

The store holds the GEO and SRA records of all public Series. One extract was taken from it and used
for every count: 5,880,040 sequencing Samples (`Sample_type` is `SRA`), 7,669,083 runs, and 203,566
Series with sequencing Samples, of which 187,521 are not SuperSeries. The pool of easy studies came
out at 4,859, as before.

The queries look at these texts, and ignore case:

| Name | GEO fields |
| --- | --- |
| `title` | `Sample_title` |
| `own` | `Sample_title`, `Sample_source_name_ch1`, `Sample_characteristics_ch1`, `Sample_description` |
| `prot` | `Sample_treatment_protocol_ch1`, `Sample_growth_protocol_ch1`, `Sample_extract_protocol_ch1`, `Sample_library_construction_protocol` |
| `proc` | `Sample_data_processing` |
| `text` | `own`, `prot` and `proc` together |
| `series` | `Series_title`, `Series_summary`, `Series_overall_design` |

An "RNA library" is a Sample whose strategy is `RNA-Seq` or `ssRNA-seq`, or whose strategy is
`OTHER` or empty while its `Sample_library_source` begins with `transcriptomic`. Names in capitals
are the patterns of the appendix. A Series is a hit when one of its Samples is.

| Reason | Query | Series | Easy |
| --- | --- | ---: | ---: |
| `technology_not_on_list` | The strategy is not `RNA-Seq`, `ssRNA-seq`, `OTHER` or empty. `ATAC-seq` is left out when `own` or `prot` says Multiome | 51,016 | 31 |
| | The strategy names no technique, and one of these holds: a `TECH` pattern matches `own` (V(D)J: `title`); the instrument matches `LONG_READ`; `Sample_library_selection` is `CAGE` or `RACE`; the strategy is `OTHER`, the source begins with `genomic`, and `own` does not say Multiome | 16,038 | 126 |
| | The strategy names no technique, and a `TECH` pattern matches `prot`. Series found above are left out | 5,433 | 187 |
| `species_not_on_list` | None of the Sample's organisms (`Sample_organism_ch1`) is in the species table, with or without a strain or subspecies behind the name. Names that are no species (`NO_SPECIES`) are left out. This also leaves out 150 Series that give only the genus "Mus" | 21,223 | 140 |
| `two_species` | An RNA library with two species, or the word xenograft, in the organism field | 956 | 20 |
| | An RNA library whose `text` matches `TWO_SPECIES`. Series found above are left out | 436 | 4 |
| | An RNA library whose `own` matches `XENOGRAFT`. Series found above are left out | 926 | 7 |
| `mark_in_second_library` | An RNA library in a Series that has a tag library, where `HASHING` matches a `text` or `series`. The library is not itself a tag library, and `NOT_GEX` does not match its `title` | 1,324 | 28 |
| | An RNA library whose `own` matches `HASHING` and `POOL`. Series found above are left out | 262 | 10 |
| | An RNA library whose `text` matches `SC_CRISPR`. Series found above are left out | 129 | 5 |
| `mark_in_cell_barcode` | `OCM` matches `text` or `series` | 46 | 2 |
| | `SPLIT_POOL` and `SEVERAL` both match `text` | 208 | 20 |
| `mark_in_genotype` | `GENOTYPE` matches `text` | 285 | 6 |
| `tags_only` | `TAG_WORD` matches `title`, or `TAG_FIELD` matches `own`, and `GEX_WORD` does not match `title` | 1,893 | 39 |
| | `GUIDE_WORD` matches `title`, and one of these holds: `SC_CRISPR` matches a `text` of the Series; the source or `own` says single cell; `own` says 10x | 39 | 0 |
| `parental_copies` | `ALLELE` matches a `text` or `series`, and `CROSS` matches an `own`, a `prot` or `series`. All Samples of the Series count | 542 | 7 |
| `read_not_deposited` | From the run records, see the appendix | 55 | 2 |
| `barcodes_only_in_bam` | From the run records, see the appendix | 2,063 | 56 |

Three groups of weaker hits were set aside, and are in none of the counts: 804 Series where only the
protocol speaks of hashing, 444 with split-pool barcoding and no word of several samples, and the 17
without a listed original file.

For every Series that was read, the reader saw the title, summary and design, one Sample of each
kind with all its fields, the passages around the words of the reason, and the runs with their files
and read lengths. The papers were not read. After the list was built, the rows of the two reasons on
deposited files were checked again. For each run, the check looked for a second run with the same
number of reads in the whole store, and for any sentence about a missing read. It took
`read_not_deposited` away from GSE189900, and one library away from GSE143706.

ENA's file report and NCBI's SRA Data Locator were asked for the same 59 runs, at two requests a
second.

## Limits

- **A second AI session checked part of the list on the same day, and corrected one row.** With its
  own scripts it found all 309 passages in the store, and it counted the listed Series of every
  table again. It read the records of 16 rows drawn at random and of the 32 rows that rest on a mark
  alone, and the read lengths and file names behind the 24 rows of `read_not_deposited`. In
  GSE329909, only 2 of the 5 libraries carry a mark. The other three hold cells of three strains,
  pooled on purpose, and no record splits them again, so by the rule page they are processed. Every
  other refusal that it read held.
- One reader judged all records first. A second look at the 42 rows with file evidence changed two
  of them. For the other rows, the second look was lighter: at the passages, and at words that speak
  against `two_species` and the three marks. It changed none of them.
- The draws say nothing about Series that a query misses. How many it misses is not known.
- The keyword queries depend on the depositor's words. A technology that the record names nowhere
  cannot be found.
- The list is no random sample of all refusals. Rare reasons and rare technology families have more
  rows than their share.
- `samples_to_refuse` counts GEO Samples. Where a Sample is not one library (point 3 above), it does
  not count libraries.
- Some listed Series come from one study: GSE228002 and GSE228003, GSE274690 and GSE274692,
  GSE283141 and GSE311811, GSE291037 and GSE291038. No two listed Series share a Sample.
- GSE117724, GSE193728, GSE266161 and GSE273758 are SuperSeries. They are listed because the rule
  page, the standard set or the earlier list names them.
- GSE115612, GSE128273 and GSE193728 have more than 50 Samples. They were known before.

## Appendix: the patterns

These are Python strings for duckdb's `regexp_matches`, with the option `i`. The file `patterns.py`:

```python
"""The words that point to each reason, and to each family of technologies off the support list.

All patterns ignore case. B and E are word edges that also treat `_` as an edge. Where a pattern looks:
  title  the Sample's title
  own    the Sample's own words: title, source, characteristics, description
  prot   the treatment, growth and library protocol
  proc   the data processing
  series the Series title, summary and overall design
"""
B, E = r"(?:^|[^a-z0-9])", r"(?:$|[^a-z0-9])"

# ---- libraries of tags ------------------------------------------------------------------------------------------
TAG_WORD = (B + r"(?:htos?\d*|adts?|cmos?\d*|lmos?|fbc?|hashtags?|hash[ _-]?tags?|hashing|cell[ _-]?hash\w*|totalseq\w*|abseq|antibody[ _-]derived[ _-]tags?|"
            r"antibody[ _-]capture|feature[ _-]barcod\w*|surface[ _-]proteins?|surface[ _-]epitopes?|multiplexing[ _-]capture|sample[ _-]?tags?|smk|"
            r"multi-?seq[ _-](?:barcodes?|library|lmo)|cite-?seq[ _-](?:antibod\w+|adt|library|tags?|proteins?)|protein[ _-]library|barcode[ _-]library)" + E)
GUIDE_WORD = (B + r"(?:(?:crispr[ _-]*)?(?:sg|g|guide[ _-]?)rnas?[ _-]*(?:capture|library|libraries|enrich\w*|amplicon|amplification|pcr|dial[ _-]?out|identit\w+|barcodes?|umi)|"
              r"crispr[ _-](?:guide[ _-])?(?:capture|library)|guide[ _-](?:capture|library|enrichment)|(?:perturb|crop)-?seq[ _-](?:guides?|sgrna|grna|barcodes?))" + E)
GEX_WORD = B + r"(?:gex|gene[ _-]?expression|mrna|transcriptomes?|whole[ _-]transcriptome|wta)" + E
#: `library type: HTO` and the like, in the characteristics or the description
TAG_FIELD = r"(?:library|assay|molecule|modality|data|feature|seq\w*)[ _a-z]{0,14}: *(?:[a-z0-9' -]{0,20}[ _-])?(?:hto|adt|cmo|hashtag|cell hashing|antibody capture|feature barcod\w*|antibody[ -]derived tags?|multiplexing capture|sample tags?)" + E

# ---- several samples in one library -------------------------------------------------------------------------------
HASHING = (B + r"(?:cell[ -]?hashing|hashtags?|hash[ -]tags?|htos?|hash-?tagged|multi-?seq|cellplex|cell[ -]?multiplexing oligo\w*|cmos?|3'? ?cell(?:ular)? multiplexing|"
           r"totalseq[ -]?[abc]? ?(?:anti-(?:human|mouse) )?hash\w*|sample[ -]?tags?|sample multiplexing kit|lipid[ -](?:tagged|modified|anchored) (?:indices|oligo\w*)|clicktags?|scito-?seq)" + E)
POOL = B + r"(?:pool\w*|multiplex\w*|mixed|combined|hashed|hashtag\w*|sample[ -]?tags?|htos?|cmos?|demultiplex\w*)" + E
SC_CRISPR = B + (r"(?:perturb-?(?:cite-?)?seq|crop-?seq|crisp-seq|crispr-?sciatac|direct[ -]capture perturb\w*|single[ -]cell crispr\w* screen\w*|"
                 r"crispr screening? (?:kit|library|feature)|feature barcode technology for crispr|crispr guide capture)") + E
OCM = B + r"(?:on-?chip multiplex\w*|(?:10x|gem-?x|4-?plex|optimix|cellranger|3'|5'|universal)[^.\n]{0,60}\bocm|\bocm\b[^.\n]{0,40}(?:barcode|plex|multiplex|kit|chip))"
SPLIT_POOL = B + (r"(?:split-?seq|evercode|parse bio\w*|sci-?rna-?seq\d?|sci-?plex|single[ -]cell combinatorial indexing|sci-?fate|scifi-?rna\w*|scale ?bio\w*|"
                  r"combinatorial (?:indexing|barcoding)|split[ -](?:and[ -])?pool (?:barcoding|combinatorial))")
SEVERAL = (B + r"(?:sub-?librar\w+|all samples|samples? (?:were )?(?:pooled|multiplexed|combined|mixed)|(?:pooled|multiplexed|mixed|combined) (?:samples?|library|libraries|nuclei|cells|embryos)|"
           r"non-?demultiplexed|barcoded? (?:plate|well)s? (?:were|was)? ?(?:assigned|loaded)|round ?1 (?:barcode|well)s?|first[ -]round barcod\w*|rt[ -]barcod\w+|sample[ -]barcod\w*|multiplex\w*)")
GENOTYPE = (B + r"(?:demuxlet|freemuxlet|popscle|souporcell\d?|vireo(?:snp)?|scsplit|demuxalot|demuxafy|(?:genetic|genotype|snp|variant)s?[ -]?(?:based)? ?(?:de-?multiplex\w*|deconvolut\w*)|"
            r"(?:de-?multiplex\w*|deconvolut\w*|assign\w*) (?:\w+ ){0,6}?(?:based on|by|using|via|with) (?:the |their |known |natural |donor |individual |patient |germline )*(?:genetic|genotyp\w*|snps?|variants?|single nucleotide))")

# ---- the two parental copies ------------------------------------------------------------------------------------
ALLELE = (r"(?:allele[ -]?specific(?:ally)?|allele[ -]?biased|allelic(?:ally)? (?:expression|imbalance|ratio|bias|skew\w*|transcription|activity|differences?|exclusion)|allele-?resolved|allele[ -]level|"
          r"parent[ -]of[ -]origin|allelome|snpsplit|\bwasp\b|mono-?allelic|imprinted|genomic imprinting|cis[- ](?:and|/|or|versus|vs\.?) ?trans|regulatory divergence|"
          r"(?:maternal|paternal|parental) (?:and (?:maternal|paternal) )?(?:alleles?|genomes?|reads|copies)|biallelic)")
_ST = (r"(?:cast|pwk|jf1|spret|c57bl/6\w*|b6|bl6|129\w*|dba\w*|fvb\w*|molf|wsb|cba\w*|c3h\w*|balb\w*|spretus|castaneus|molossinus|musculus|domesticus|"
       r"col-?0?|ler|cvi|b73|mo17|n2|cb4856)")
_LIVING = (r"(?:mice|mouse|cells?|embryos?|es ?cells?|m?escs?|seeds?|plants?|lines?|strains?|background|offspring|progeny|individuals?|females?|males?|animals?|zygotes?|"
           r"blastocysts?|mefs?|fibroblasts?|ipsc?s?|worms|flies|yeasts?|endosperm|cross\w*|tscs?|npcs?|tissues?)")
CROSS = (r"(?:\bf1[ -](?:hybrids?|" + _LIVING + r")\b|\bf1s\b|\(f1\)|\bhybrids\b|\bhybrid[ -](?:f1|" + _LIVING + r")\b|"
         r"(?:f1|intraspecific|interspecific|interstrain|polymorphic|allodiploid|reciprocal)[ -]hybrid|reciprocal(?:ly)? cross\w*|intercross|"
         r"\b" + _ST + r"[a-z0-9/_-]{0,14} ?[x×*] ?" + _ST + r")")

# ---- two species ------------------------------------------------------------------------------------------------
_OTHER = r"(?:drosophila|s2|schneider|s\. ?pombe|pombe|yeast|cerevisiae|c\. ?elegans|worm|mouse|murine|human|zebrafish|rat|insect|sf9|arabidopsis)"
TWO_SPECIES = (r"(?:species[- ]mix\w*|barnyard|(?:human|mouse|rat)[ /-]+(?:and )?(?:human|mouse|rat) (?:cell )?mix\w*|mix\w* (?:of )?(?:human|mouse) and (?:human|mouse)|"
               r"(?:mouse|murine|host|stromal) (?:derived )?(?:reads|sequences|transcripts) (?:were|was) (?:removed|filtered|discarded|excluded|eliminated)|xenome|xenofilt\w*|disambiguat\w*|bbsplit|"
               r"(?:hg19|hg38|grch37|grch38|human)[a-z0-9 .()-]{0,25}(?:and|\+|/|&)[a-z0-9 .()-]{0,12}(?:mm9|mm10|mm39|grcm38|grcm39|mouse)[a-z0-9 .()-]{0,20}(?:combined|concatenated|hybrid|chimeric|merged|joint)|"
               r"(?:combined|concatenated|hybrid|chimeric|merged|joint)[a-z0-9 .()-]{0,25}(?:human|hg19|hg38|grch3\d)[a-z0-9 .()-]{0,20}(?:mouse|mm9|mm10|mm39|grcm3\d)|"
               + _OTHER + r" (?:s2 )?(?:cells?|rna|lysate|total rna|nuclei|mrna)[^.\n]{0,40}(?:spike[ -]?in|spiked)|spike[ -]?in[^.\n]{0,40}(?:drosophila|s2 cells?|pombe|yeast|worm|cerevisiae))")
XENOGRAFT = r"(?:xenograft\w*|\bpdxs?\b|patient[- ]derived xeno\w*)"

# ---- technologies off the support list: family -> (where to look, pattern) -----------------------------------------
TECH: dict[str, tuple[str, str]] = {
    "Ribo-seq": ("own,prot", B + r"(?:ribo-?seq|ribosom(?:e|al)[ -]profiling|ribosome[ -](?:protected )?(?:fragments?|footprint\w*)|rpfs?|ribosomal footprint\w*)" + E),
    "RIP, CLIP and m6A": ("own,prot", B + r"(?:rip-?seq|(?:e|i|ir|par-?|hits-?|s-?e)?clip-?seq|eclip|iclip|par-?clip|hits-?clip|rna[ -]immunoprecipitation|merip\w*|m6a[ -]?(?:seq|ip|rip)|miclip)" + E),
    "small RNA": ("own,prot", B + r"(?:small[ -]?rna[ -]?(?:seq\w*|librar\w*)|mi-?rna-?seq\w*|smrna-?seq\w*|truseq small[ -]rna|nebnext (?:multiplex )?small[ -]rna|srna-?seq\w*|pirna-?seq\w*)" + E),
    "nascent RNA and 4sU": ("own,prot", B + r"(?:(?:sc)?slam-?(?:seq|quantseq)|4-?s-?u|4-?thiouridine|gro-?seq|q?pro-?seq|tt(?:chem)?-?seq|m?net-?seq|nascent rna|chr-?rna-?seq|chromatin[ -]associated rna|bru-?seq|nasc-?seq|timelapse-?seq|scnt-?seq|sci-?fate)" + E),
    "CAGE and 5' ends": ("own,prot", B + r"(?:cage(?:-?seq| librar\w*| tags?)|rampage|nanocage|start-?seq|gro-?cap|tss-?seq|cap analysis of gene expression)" + E),
    "poly(A) sites": ("own,prot", B + r"(?:polya-?seq|poly\(a\)-?seq|pas-?seq|tail-?seq|pa-?seq|2p-?seq|3'?-?reads|quantseq rev|3p-?seq|flam-?seq|pal-?seq)" + E),
    "circular RNA": ("own,prot", B + r"(?:circ(?:ular )?rnas?-?seq\w*|circrna librar\w*|rnase r (?:treat\w*|digest\w*|\+))"),
    "V(D)J": ("title", B + r"(?:v\(d\)j\w*|vdj\w*|(?:sc)?[tb]cr(?:-?seq| ?librar\w*| ?enrich\w*|s|a|b|ab)?|immune repertoire|tcr/bcr|bcr/tcr)" + E),
    "spatial": ("own,prot", B + r"(?:visium|slide-?seq\w*|stereo-?seq|geomx|spatial transcriptom\w*|dbit-?seq|seq-?scope|slide-?tags?|xenium|hdst)" + E),
    "droplet or indexing scRNA-seq off the list": ("own,prot", B + r"(?:drop-?seq|dronc-?seq|indrops?|sci-?rna-?seq\d?|sci-?plex|share-?seq|paired-?(?:tag|seq)|evercode|parse bio\w*|seq-?well|dnbelab\w*|dnbseq c4|gexscope|singleron|microwell-?seq|pip-?seq|"
                                                  r"scale ?bio\w*|fixed rna profiling|(?:10x|chromium)[^.\n]{0,40}flex|scifi-?rna\w*|snare-?seq\d?|issaac-?seq|mobidrop|seekone|bmkmanu|asteria|honeycomb|hive (?:scrna|clx))" + E),
    "plate scRNA-seq with pooled wells": ("own,prot", B + r"(?:cel-?seq\d?|mars-?seq\d?|sort-?seq|m?c?scrb-?seq|strt-?seq|quartz-?seq\d?|smart-?seq3 ?xpress|flash-?seq|scrna-?seq \(cel)" ),
    "pooled plate bulk": ("own,prot", B + r"(?:drug-?seq|brb-?seq|plate-?seq|prime-?seq|mac-?seq|quant-?seq[ -]?pool|decode-?seq|rna-?tag-?seq|qiaseq upx|3'? ?digital gene expression|smart-?3seq)" + E),
    "chosen genes": ("own,prot", B + r"(?:ampliseq|targeted (?:rna|gene expression|transcriptom\w*)|truseq rna (?:access|exome)|rna exome|exome[ -]capture|rna[ -]?capture|capture-?seq|tempo-?seq|htg edgeseq|rhapsody[^.\n]{0,30}targeted|targeted[^.\n]{0,30}rhapsody|immune response panel)" + E),
    "extracellular RNA": ("own", B + r"(?:exosom(?:es?|al)|extracellular vesicles?|evs|sevs?|cell[ -]free rna|cfrna)" + E),
    "RNA structure, ends or marks": ("own,prot", B + r"(?:shape-?(?:seq|map)|dms-?(?:seq|map\w*)|pare(?:-?seq| librar\w*)|degradome|ribometh-?seq|(?:pseudo|psi)-?seq|bisulfite rna|rna bisulfite|ac4c|term-?seq|end-?seq|rna-?seq \(tex|drna-?seq|grad-?seq|ladder-?seq|parp?-?seq)" + E),
    "DNA method": ("own,prot", B + r"(?:cut ?(?:&|&amp;|and|n|-) ?(?:run|tag)\w*|cutana|cuttag|hichip|plac-?seq|(?:in situ )?hi-?c|4c-?seq|5c|micro-?c|capture-?c|damid\w*|atac-?seq|dap-?seq|chip-?seq|chip-?exo|chip-?mentation|gro-?hmm|mnase-?seq|"
                  r"repli-?seq|guide-?seq|mpra|starr-?seq|r-?loop|drip-?seq|dripc-?seq|whole[ -]genome sequencing|rrbs|wgbs|bisulfite|em-?seq|tn-?seq|rad-?seq|exome sequencing|amplicon[ -]seq\w*|barcode[ -]?seq|bar-?seq)" + E),
}
LONG_READ = r"(?:minion|gridion|promethion|pacbio|sequel|revio|nanopore)"  # looked for in the instrument field
```

Two more patterns stand in the queries themselves:

```python
NOT_GEX = B + r"(?:v\(d\)j\w*|vdj\w*|(?:sc)?[tb]cr\w*|bulk|atac\w*|smart-?seq\w*)" + E
NO_SPECIES = r"synthetic|unidentified|metagenome|plasmid|vector|mixed sample|uncultured|unclassified|^mus$|^homo$|environmental"
```

The two queries on run records use the kinds and names of the original files
(`SRAFile@semantic_name` and `SRAFile@filename`, where `SRAFile@supertype` is `Original`) and the
mean length of each read in each run (`Read@average`):

```text
TENX    10x[ -]?genomics|chromium|10x[ -]?chromium|cell ?ranger|gem-?x\b|next ?gem\b|\b10x (single|3|5|multiome|sc)
BD      rhapsody
SPLIT   split-?seq|evercode|parse bio
CELL    single[- ]?(cell|nucle)|sc-?rna|sn-?rna|scrna|snrna|10x
OTHER   bulk|smart-?seq|nanopore|pacbio|visium|slide-?seq|chip-?seq|long[- ]read
R1      _r1|[.]r1|-r1|read1|_1[.]f|_1_
R2      _r2|[.]r2|-r2|read2|_2[.]f|_2_|_r3

own_10x     TENX matches own
prot_10x    TENX matches the extract, treatment or growth protocol, or the data processing
barcoded    own_10x, or BD or SPLIT matches own or the extract protocol,
            or prot_10x and (Sample_library_source says "single cell" or CELL matches own)
mid         reads of 23.5 to 32.5 bases on average, in any run of the Sample
long        the largest number of reads over 32.5 bases in one run of the Sample

Each Sample with a 10x BAM file, or with TENX, BD or SPLIT in its text, gets the first state that fits:

not judged        a read averages over 320 bases, or no read length is given
bam_only          a "10X Genomics bam file", no "fastq", and not (mid > 0, long > 0, and a run of two or more reads)
other_bam_only    a "bam" or "cram" and no 10x BAM file, no "fastq", barcoded, long < 2, and not (mid > 0 and long > 0)
no_barcode_read   "fastq" and no BAM file, barcoded, mid = 0, long < 2
no_cdna_read      "fastq" and no BAM file, barcoded, long = 0
no_original       no original file listed, barcoded, mid = 0, long < 2
fine              everything else

barcodes_only_in_bam   bam_only (2,059 Series), and other_bam_only in the remaining Series (4)
read_not_deposited     no_barcode_read or no_cdna_read, when all of these hold: the names of the original files do not
                       match both R1 and R2; SPLIT_POOL does not match text; own_10x, or CELL matches own, or BD matches
                       own or the extract protocol, or the source says "single cell"; OTHER does not match own
set aside              the same with no_original (17 Series)
```

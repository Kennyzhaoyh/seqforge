# Prototype: two shorter forms of a study reading

Throwaway files for [What the shorter bounds and reading files look like](https://github.com/liuhlab/seqforge/issues/759). They are not meant for `main`.

The ticket asks whether the shorter form of `bounds.yaml` and `reading.yaml` is a new layout or a new format. The answer is a new layout, the one in `one-line.yaml`.

| File | What it is | Lines for GSE100021 | Lines for GSE101112 |
|---|---|---|---|
| `evals/standard-set/<ID>/job-reading.yaml` | The reading as it is today | 285 | 2,544 |
| `<ID>/one-line.yaml` | The new layout, with each entry on one line. The format and the content stay the same, and `seqforge study check-reading` accepts the file | 86 | 544 |
| `<ID>/groups.yaml` | The form that was turned down. It writes the claims of a design group once. This is a new format, so `check-reading` rejects the file | 83 | 284 |

`file_text.py` writes the new layout. It would replace `file_text` in `src/seqforge/study/folder.py`.

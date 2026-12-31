# Prototype: studies through the three drafting models

Throwaway code for [What the three drafting models see, and how they answer](https://github.com/liuhlab/seqforge/issues/804) and [Try the three drafting models on six studies](https://github.com/liuhlab/seqforge/issues/805). It is never merged, it has no tests, and the build writes its own version.

It sends one text per study to the three models that write benchmark answers, without tools and without the web, keeps each tool's saved session locally, and checks and compares the JSON answers.

| File | What it does |
| --- | --- |
| `task.md` | the question that all three models get |
| `schema.py` | the JSON format of an answer, and of a reply in the second round |
| `build_packet.py` | writes the text for one study: records, runs, first reads, paper, rule page, support list |
| `draft.sh` | sends the text to one model, in an empty folder, with no tools and no personal instructions, and keeps its saved session |
| `answers.py` | checks each answer and compares the three |
| `round2.py` | writes the second round, and puts the replies together |
| `paper_availability.py`, `packet_sizes.py` | the two counts in the first ticket's answer |

`GSE97461/` holds the earlier trial runs from the first ticket. `six_studies/` holds the answers and second-round replies for all six studies of the second ticket: `GSE202985`, `GSE294343`, `GSE280474`, `GSE97461`, `GSE306052` and `GSE165874`. No person has confirmed any of them yet.

The text that the models got and the saved tool sessions are not here, because they hold the full text of papers. `build_packet.py` writes the text again on a machine with the lab's stores.

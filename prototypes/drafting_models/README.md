# Prototype: one study through the three drafting models

Throwaway code for [What the three drafting models see, and how they answer](https://github.com/liuhlab/seqforge/issues/804). It is never merged, it has no tests, and the build writes its own version.

It answers one question: can the three models that write benchmark answers get the same text, without tools and without the web, and hand back answers that code can check and compare?

| File | What it does |
| --- | --- |
| `task.md` | the question that all three models get |
| `schema.py` | the JSON format of an answer, and of a reply in the second round |
| `build_packet.py` | writes the text for one study: records, runs, first reads, paper, rule page, support list |
| `draft.sh` | sends the text to one model, in an empty folder, with no tools and no personal instructions |
| `answers.py` | checks each answer and compares the three |
| `round2.py` | writes the second round, and puts the replies together |
| `paper_availability.py`, `packet_sizes.py` | the two counts in the ticket's answer |

`GSE97461/` holds what the models wrote. No person has confirmed any of it.

- `round-1/` and `round-2/` come from the first version of the question.
- `made-up-dispute/` holds the replies to a dispute that was made up, in which both other readers are wrong.
- `revised/` holds two answers to the question as it stands in `task.md` now.

The text that the models got is not here, because it holds the full text of a paper. `build_packet.py` writes it again on a machine with the lab's stores.

"""PROTOTYPE, throwaway. The JSON format of an answer, the same for all three models."""

import json
import sys

from seqforge.verdicts.check import REASONS

S = {"type": "string"}
N = {"type": ["string", "null"]}


def obj(**props):
    return {"type": "object", "properties": props, "required": list(props), "additionalProperties": False}


def arr(items):
    return {"type": "array", "items": items}


WORDS = sorted({w for v in ("refuse", "ask") for w in REASONS[v]})
PASSAGE = obj(source=S, field=N, quote=S)
STATUS = {"type": "string", "enum": ["quoted", "inferred", "unknown", "contradicted", "none", "not_raised", "not_applicable"]}
FACT = obj(label=S, libraries={"anyOf": [arr(S), {"type": "null"}]}, status=STATUS, text=N, term=N, passages=arr(PASSAGE), note=N)
GROUP = obj(
    name=S,
    libraries=arr(obj(id=S, samples=arr(S))),
    verdict={"type": "string", "enum": ["process", "ask", "refuse"]},
    reasons=arr(obj(word={"type": "string", "enum": WORDS}, name=N)),
    why=S,
    facts=arr(FACT),
)
ANSWER = obj(study=S, groups=arr(GROUP), varied=arr(S), doubts=arr(S))
#: The second round: one reply for each point in dispute.
REVISION = obj(points=arr(obj(
    point=S, same_meaning={"type": "boolean"}, decision={"type": "string", "enum": ["keep", "change"]},
    status={"anyOf": [STATUS, {"type": "null"}]}, text=N, term=N, passages=arr(PASSAGE), reason=S,
)))

if __name__ == "__main__":
    json.dump({"answer": ANSWER, "revision": REVISION}[sys.argv[1]], sys.stdout)

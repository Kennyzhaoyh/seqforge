"""PROTOTYPE, throwaway: the new layout of a study file. It would replace ``file_text`` in ``study/folder.py``."""

import io
from typing import Any

import yaml


class _FileDumper(yaml.SafeDumper):
    def ignore_aliases(self, data: Any) -> bool:
        return True


def _set_layout(node: yaml.Node, depth: int = 0) -> None:
    """Put each entry below the top-level fields on one line, and each list of plain values."""
    if isinstance(node, yaml.MappingNode):
        kids = [value for _, value in node.value]
        node.flow_style = depth > 1 and not any(isinstance(kid, yaml.MappingNode) for kid in kids)
    elif isinstance(node, yaml.SequenceNode):
        kids = node.value
        node.flow_style = all(isinstance(kid, yaml.ScalarNode) for kid in kids)
    else:
        return
    for kid in kids:
        _set_layout(kid, depth + 1)


def file_text(content: Any) -> str:
    """A study file's text, as every job writes one."""
    out = io.StringIO()
    dumper = _FileDumper(out, sort_keys=False, width=160, allow_unicode=True)
    node = dumper.represent_data(content)
    _set_layout(node)
    dumper.open()
    dumper.serialize(node)
    dumper.close()
    return out.getvalue()

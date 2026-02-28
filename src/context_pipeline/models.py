from dataclasses import dataclass
from typing import Any, Dict, List


@dataclass
class PipelineOutput:
    dialog_id: str
    mode: str
    merged_context: str
    resolved_events: List[Dict[str, Any]]
    conflict_meta: Dict[str, Any]
    confidence: float
    fallback: Dict[str, Any]


def normalize_list(value: Any) -> List[Any]:
    if isinstance(value, list):
        return value
    if value is None:
        return []
    return [value]

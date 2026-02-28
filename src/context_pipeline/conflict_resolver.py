from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Tuple


def _parse_ts(value: Optional[str]) -> Optional[datetime]:
    if not value:
        return None
    try:
        return datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None


def _to_z(dt: datetime) -> str:
    return dt.astimezone(timezone.utc).replace(tzinfo=None).isoformat(timespec="seconds") + "Z"


def resolve_temporal_conflicts(events: List[Dict[str, Any]]) -> Tuple[List[Dict[str, Any]], Dict[str, Any]]:
    if not events:
        return [], {"conflicts_resolved": 0, "latest_timestamp": None, "missing_timestamps": 0, "unresolved_conflicts": 0}

    chosen: Dict[str, Dict[str, Any]] = {}
    parsed_ts: Dict[str, Optional[datetime]] = {}
    missing_timestamps = 0

    for idx, event in enumerate(events):
        metric = str(event.get("metric") or f"unknown_metric_{idx}")
        current_ts = _parse_ts(event.get("timestamp"))
        if current_ts is None:
            missing_timestamps += 1

        if metric not in chosen:
            chosen[metric] = event
            parsed_ts[metric] = current_ts
            continue

        existing_ts = parsed_ts[metric]
        if current_ts is None and existing_ts is None:
            continue
        if existing_ts is None and current_ts is not None:
            chosen[metric] = event
            parsed_ts[metric] = current_ts
            continue
        if existing_ts is not None and current_ts is not None and current_ts >= existing_ts:
            chosen[metric] = event
            parsed_ts[metric] = current_ts

    resolved = list(chosen.values())
    all_ts = [ts for ts in parsed_ts.values() if ts is not None]
    latest_ts = _to_z(max(all_ts)) if all_ts else None

    conflicts_resolved = max(len(events) - len(resolved), 0)
    unresolved_conflicts = 1 if missing_timestamps > 0 and conflicts_resolved > 0 else 0

    meta = {
        "conflicts_resolved": conflicts_resolved,
        "latest_timestamp": latest_ts,
        "missing_timestamps": missing_timestamps,
        "unresolved_conflicts": unresolved_conflicts,
    }
    return resolved, meta

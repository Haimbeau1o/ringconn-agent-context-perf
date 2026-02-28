import time
from concurrent.futures import ThreadPoolExecutor
from typing import Any, Dict

from .conflict_resolver import resolve_temporal_conflicts
from .fallback import build_fallback, no_fallback, should_trigger_fallback
from .models import normalize_list


def _fetch_recent(record: Dict[str, Any], delay_ms: float) -> list:
    time.sleep(delay_ms / 1000.0)
    return normalize_list(record.get("recent_memory"))


def _fetch_temporal(record: Dict[str, Any], delay_ms: float) -> list:
    time.sleep(delay_ms / 1000.0)
    return normalize_list(record.get("temporal_events"))


def _fetch_profile(record: Dict[str, Any], delay_ms: float) -> Dict[str, Any]:
    time.sleep(delay_ms / 1000.0)
    profile = record.get("profile")
    return profile if isinstance(profile, dict) else {}


def _calc_confidence(recent: list, profile: Dict[str, Any], conflict_meta: Dict[str, Any]) -> float:
    confidence = 0.86
    if not recent:
        confidence -= 0.08
    if not profile:
        confidence -= 0.08
    if conflict_meta.get("missing_timestamps", 0) > 0:
        confidence -= 0.25
    return max(0.0, min(1.0, confidence))


def _merge_context(recent: list, resolved_events: list, profile: Dict[str, Any]) -> str:
    parts = [
        "recent_memory=" + "; ".join(str(item) for item in recent[:3]) if recent else "recent_memory=none",
        "temporal_events=" + "; ".join(f"{e.get('metric')}:{e.get('value')}" for e in resolved_events[:3])
        if resolved_events
        else "temporal_events=none",
        "profile=" + ", ".join(f"{k}:{v}" for k, v in sorted(profile.items())[:5]) if profile else "profile=none",
    ]
    return " | ".join(parts)


def run_parallel(record: Dict[str, Any], source_delay_ms: float = 8.0, max_workers: int = 3) -> Dict[str, Any]:
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        future_recent = executor.submit(_fetch_recent, record, source_delay_ms)
        future_temporal = executor.submit(_fetch_temporal, record, source_delay_ms)
        future_profile = executor.submit(_fetch_profile, record, source_delay_ms)

        recent = future_recent.result()
        temporal = future_temporal.result()
        profile = future_profile.result()

    resolved_events, conflict_meta = resolve_temporal_conflicts(temporal)
    confidence = _calc_confidence(recent, profile, conflict_meta)

    fallback = no_fallback()
    if should_trigger_fallback(confidence, conflict_meta["unresolved_conflicts"]):
        fallback = build_fallback(record.get("query", ""), "low_confidence_or_unresolved_conflict")

    return {
        "dialog_id": str(record.get("dialog_id", "unknown")),
        "mode": "parallel",
        "merged_context": _merge_context(recent, resolved_events, profile),
        "resolved_events": resolved_events,
        "conflict_meta": conflict_meta,
        "confidence": confidence,
        "fallback": fallback,
    }

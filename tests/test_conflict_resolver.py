from src.context_pipeline.conflict_resolver import resolve_temporal_conflicts


def test_resolve_temporal_conflicts_prefers_latest_event_per_metric():
    events = [
        {"metric": "caffeine_tolerance", "value": "helps_sleep", "timestamp": "2025-07-01T08:00:00Z"},
        {"metric": "caffeine_tolerance", "value": "disrupts_sleep", "timestamp": "2025-09-01T08:00:00Z"},
        {"metric": "exercise_pattern", "value": "morning", "timestamp": "2025-09-02T07:00:00Z"},
    ]

    resolved, meta = resolve_temporal_conflicts(events)

    assert len(resolved) == 2
    assert any(item["metric"] == "caffeine_tolerance" and item["value"] == "disrupts_sleep" for item in resolved)
    assert meta["conflicts_resolved"] == 1
    assert meta["latest_timestamp"] == "2025-09-02T07:00:00Z"


def test_resolve_temporal_conflicts_keeps_original_when_no_timestamp():
    events = [
        {"metric": "sleep_quality", "value": "stable"},
        {"metric": "sleep_quality", "value": "stable"},
    ]

    resolved, meta = resolve_temporal_conflicts(events)

    assert len(resolved) == 1
    assert resolved[0]["value"] == "stable"
    assert meta["conflicts_resolved"] == 1

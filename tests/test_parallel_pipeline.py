from src.context_pipeline.parallel_pipeline import run_parallel


def _sample_record():
    return {
        "dialog_id": "dlg-001",
        "query": "I drink coffee before bed, why sleep score dropped?",
        "recent_memory": [
            "User said coffee helped sleep in June.",
            "User asks about sleep score trend.",
        ],
        "temporal_events": [
            {"metric": "caffeine_tolerance", "value": "helps_sleep", "timestamp": "2025-06-01T08:00:00Z"},
            {"metric": "caffeine_tolerance", "value": "disrupts_sleep", "timestamp": "2025-09-01T08:00:00Z"},
        ],
        "profile": {"sleep_goal_hours": 8, "age_band": "20-29"},
    }


def test_parallel_pipeline_returns_complete_output_shape():
    output = run_parallel(_sample_record())

    assert output["dialog_id"] == "dlg-001"
    assert output["mode"] == "parallel"
    assert "resolved_events" in output
    assert "merged_context" in output
    assert "confidence" in output
    assert output["fallback"]["triggered"] is False


def test_parallel_pipeline_applies_temporal_override_for_conflicting_metric():
    output = run_parallel(_sample_record())

    resolved = output["resolved_events"]
    caffeine_event = [item for item in resolved if item["metric"] == "caffeine_tolerance"][0]

    assert caffeine_event["value"] == "disrupts_sleep"
    assert output["conflict_meta"]["conflicts_resolved"] >= 1

from src.benchmark.stats import percentile, summarize_runs


def test_percentile_returns_expected_values_for_sorted_data():
    values = [10, 20, 30, 40, 50]

    assert percentile(values, 50) == 30.0
    assert percentile(values, 95) == 48.0
    assert percentile(values, 99) == 49.6


def test_summarize_runs_contains_required_fields_and_error_rate():
    summary = summarize_runs(
        latencies_ms=[100.0, 120.0, 180.0],
        memories_mb=[10.0, 12.0, 11.0],
        error_count=1,
        total_count=3,
        mode="parallel",
        sample_size=3,
    )

    required_fields = {
        "mode",
        "sample_size",
        "p50_ms",
        "p95_ms",
        "p99_ms",
        "avg_mem_mb",
        "peak_mem_mb",
        "error_rate",
        "timestamp",
    }

    assert required_fields.issubset(summary.keys())
    assert summary["mode"] == "parallel"
    assert summary["sample_size"] == 3
    assert summary["error_rate"] == 1 / 3

from datetime import datetime, timezone
from math import floor
from typing import Dict, List


def percentile(values: List[float], p: float) -> float:
    if not values:
        return 0.0
    if p <= 0:
        return float(min(values))
    if p >= 100:
        return float(max(values))

    sorted_values = sorted(float(v) for v in values)
    n = len(sorted_values)
    rank = (p / 100.0) * (n - 1)
    lo = floor(rank)
    hi = min(lo + 1, n - 1)
    weight = rank - lo
    return sorted_values[lo] * (1 - weight) + sorted_values[hi] * weight


def summarize_runs(
    latencies_ms: List[float],
    memories_mb: List[float],
    error_count: int,
    total_count: int,
    mode: str,
    sample_size: int,
) -> Dict[str, float]:
    safe_total = max(total_count, 1)
    avg_mem = sum(memories_mb) / len(memories_mb) if memories_mb else 0.0
    peak_mem = max(memories_mb) if memories_mb else 0.0

    return {
        "mode": mode,
        "sample_size": sample_size,
        "p50_ms": round(percentile(latencies_ms, 50), 4),
        "p95_ms": round(percentile(latencies_ms, 95), 4),
        "p99_ms": round(percentile(latencies_ms, 99), 4),
        "avg_mem_mb": round(avg_mem, 4),
        "peak_mem_mb": round(peak_mem, 4),
        "error_rate": error_count / safe_total,
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }

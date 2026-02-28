# Metric Dictionary

## Status enums

- `CONFIRMED`: approved for public communication.
- `PLACEHOLDER`: known metric slot but evidence not yet approved.
- `RESTRICTED`: internal-only, not for public publishing.

## Metrics

### core_p95_ms

- Meaning: P95 latency of the core context-processing path.
- Current public value: `6000 -> 4200` (milliseconds).
- Scope: internal benchmark only.
- Method: compare serial and parallel modes under fixed benchmark settings.

### memory_usage_change

- Meaning: relative peak memory usage change after optimization.
- Current public value: `-45%`.
- Scope: internal benchmark only.
- Method: compare peak memory under matched workload.

### benchmark_window (PLACEHOLDER)

- Meaning: exact time window used in benchmark sampling.
- Why placeholder: window details are not approved for public disclosure yet.

### benchmark_sample_size (PLACEHOLDER)

- Meaning: number of benchmark requests/sessions used for reporting.
- Why placeholder: sample size details are pending evidence approval.

### concurrency_buckets (PLACEHOLDER)

- Meaning: benchmark concurrency bucket settings (e.g., 10/30/50).
- Why placeholder: exact bucket setup not yet approved for publication.

### stats_script_path (PLACEHOLDER)

- Meaning: internal script path used for metric aggregation.
- Why placeholder: internal script location should not be exposed before review.

### fallback_trigger_rate (PLACEHOLDER)

- Meaning: rate of fallback responses under low confidence or unresolved conflicts.
- Why placeholder: value pending benchmark and disclosure review.

## Reporting rules

1. Never report a number without `scope + method + evidence_path` in the ledger.
2. Do not infer new numeric values from unverified runs.
3. If evidence is missing, keep `PLACEHOLDER` and state it explicitly.

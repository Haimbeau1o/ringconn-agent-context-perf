# RingConn Project: Context Adaptation and Framework Performance (EN)

## 1) Business problem

In RingConn health dialogs, user requests often depend on three context domains:

- Recent conversation memory (short-term context)
- Temporal health events (state changes over time)
- User profile attributes (stable background)

Pre-optimization pain points:

1. Context sources were fetched serially, inflating tail latency.
2. Health semantics can flip over time, and static concatenation caused conflicts.
3. Agent-path responses lacked a consistent fallback policy under low confidence.

## 2) Technical approach

A minimal explainable pipeline: parallel fan-out, reduce merge, temporal conflict resolution, and fallback policy.

```text
Query
  -> fetch recent memory (Redis-like)
  -> fetch temporal events (Zep-like)
  -> fetch profile (SQL-like)
  -> parallel map
  -> reduce merge by priority + recency
  -> conflict resolver
  -> response planner
  -> fallback when confidence is low
```

Core mechanisms:

- Convert serial context retrieval into parallel fan-out.
- Add recency-prioritized conflict resolution in merge stage.
- Return clarification fallback instead of hard answers when confidence is low.

## 3) Reproduction conditions

The minimal reproduction runs on synthetic data only:

1. Dataset: `data/synthetic_health_dialogs.jsonl`
2. Modes: `serial` and `parallel`
3. Fixed parameters: concurrency, repeat, same dataset
4. Output: `artifacts/*.json` with p50/p95/p99, memory, and error rate

Example:

```bash
python -m src.benchmark.run --mode serial --dataset data/synthetic_health_dialogs.jsonl --concurrency 10 --repeat 3 --out artifacts/serial.json
python -m src.benchmark.run --mode parallel --dataset data/synthetic_health_dialogs.jsonl --concurrency 10 --repeat 3 --out artifacts/parallel.json
```

## 4) Evidence

Publicly confirmed metrics (see `docs/project/evidence-ledger.csv`):

- `core_p95_ms`: `6000 -> 4200` (`CONFIRMED`)
- `memory_usage_change`: `-45%` (`CONFIRMED`)

Pending evidence fields (`PLACEHOLDER`):

- Benchmark window
- Sample size
- Concurrency bucket details
- Internal script path

## 5) Capability mapping

This project primarily demonstrates:

1. System design: multi-source context orchestration and conflict control.
2. Backend performance: serial-to-parallel tail-latency optimization.
3. Reliability engineering: explicit fallback and graceful degradation.
4. Agent orchestration: controlled collaboration for complex requests.

## 6) Boundary and failure

Boundaries:

- This repo does not replicate production architecture.
- Only public facts and synthetic data are included.

Failure and correction example:

- Failure: early parallel merge allowed stale events to overwrite new states.
- Correction: add `temporal_override` in reduce stage to prioritize latest valid event.
- Residual risk: if timestamps are missing, fallback to clarification policy.

## Traceability

- Evidence ledger: `docs/project/evidence-ledger.csv`
- Metric dictionary: `docs/project/metric-dictionary.md`
- Disclosure boundary: `docs/compliance/public-disclosure-boundary.md`

# ringconn-agent-context-perf

A public-ready portfolio repository for RingConn AI dialog work, focused on two practical tracks:

1. Business-adaptive context engineering for health conversations.
2. Framework performance optimization for serial vs parallel context aggregation.

This repository is intentionally split into **docs + runnable minimal demo** so it can support both interview storytelling and reproducible technical verification.

## What this repo includes

- `docs/research`: public fact baseline (ZH/EN) with source links.
- `docs/project`: project outline, evidence ledger, and metric dictionary.
- `docs/interview`: high-frequency Q&A cards and short pitch scripts.
- `docs/compliance`: disclosure boundaries for public sharing.
- `src/context_pipeline`: serial/parallel context pipelines, conflict resolver, fallback policy.
- `src/benchmark`: benchmark runner and stats utilities.
- `data/synthetic_health_dialogs.jsonl`: synthetic dataset (no real user data).
- `tests`: regression and behavior tests.

## Quick start

```bash
cd /Volumes/passport/project/openclaw_work/resume/ringconn-agent-context-perf
python3 -m venv .venv
source .venv/bin/activate
pip install -U pip pytest
```

Run tests:

```bash
pytest -q
```

Run benchmark (serial):

```bash
python -m src.benchmark.run \
  --mode serial \
  --dataset /Volumes/passport/project/openclaw_work/resume/ringconn-agent-context-perf/data/synthetic_health_dialogs.jsonl \
  --concurrency 10 \
  --repeat 3 \
  --out /Volumes/passport/project/openclaw_work/resume/ringconn-agent-context-perf/artifacts/serial.json
```

Run benchmark (parallel):

```bash
python -m src.benchmark.run \
  --mode parallel \
  --dataset /Volumes/passport/project/openclaw_work/resume/ringconn-agent-context-perf/data/synthetic_health_dialogs.jsonl \
  --concurrency 10 \
  --repeat 3 \
  --out /Volumes/passport/project/openclaw_work/resume/ringconn-agent-context-perf/artifacts/parallel.json
```

## Interview usage path

1. Read `docs/project/ringconn-context-perf-outline.zh.md`.
2. Check every metric in `docs/project/evidence-ledger.csv`.
3. Drill with `docs/interview/ringconn-qa-card.zh.md`.
4. Use `docs/interview/30s-90s-pitch.zh.md` for short answers.

## Disclosure boundary

- This repository only uses public information and synthetic data.
- Confirmed metrics are marked `CONFIRMED` in the ledger.
- Unknown or unverified details are explicitly marked `PLACEHOLDER`.

See `docs/compliance/public-disclosure-boundary.md` for policy details.

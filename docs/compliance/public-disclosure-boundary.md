# Public Disclosure Boundary

## Purpose

This document defines what can and cannot be published in this repository.

## Allowed to publish

1. Public product facts from official RingConn pages and app stores.
2. Confirmed personal contribution statements (no private architecture internals).
3. Confirmed metrics explicitly approved for public use:
   - `core_p95_ms`: `6000 -> 4200`
   - `memory_usage_change`: `-45%`
4. Synthetic datasets and reproducible demo code that does not touch private systems.

## Must remain placeholder

Use `PLACEHOLDER` in `docs/project/evidence-ledger.csv` for:

- Benchmark window details not yet approved.
- Sample size breakdown not yet approved.
- Detailed environment and script paths from internal systems.
- Any unconfirmed metric or anecdotal performance claim.

## Prohibited disclosure

1. Real user data or user identifiers.
2. Internal service URLs, credentials, API keys, or logs.
3. Internal architecture diagrams revealing confidential design.
4. Exact production thresholds/heuristics not publicly disclosed.

## Communication policy

- Use neutral wording: "internal benchmark scope" instead of "production global metric".
- When uncertain, downgrade to placeholder and explicitly state pending evidence.
- Keep all interview-facing claims traceable to the evidence ledger.

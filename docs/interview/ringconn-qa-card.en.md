# RingConn Interview Q&A Card (EN)

## Q1. Why prioritize context engineering instead of switching to a bigger model?
- In health dialogs, context quality and conflict control are the primary bottlenecks.
- A larger model cannot fix structurally inconsistent context inputs.
- We first stabilized context orchestration, then measured performance impact.

## Q2. What are the two core workstreams you delivered?
- Business-adaptive context restructuring (three-layer context + temporal conflict handling).
- Framework performance optimization (serial to parallel context aggregation).

## Q3. Why split context into three layers?
- Recent memory, temporal events, and profile attributes evolve at different rates.
- Layering enables targeted retrieval and merge policies.
- It reduces noise and improves explainability.

## Q4. After parallelization, how do you handle consistency and fallback?
- Apply priority merge and recency-based conflict resolution.
- Trigger clarification fallback when conflict cannot be resolved safely.
- Avoid hard answers under low confidence.

## Q5. How do you prove optimization impact?
- Compare serial and parallel modes under internal benchmark scope.
- Confirmed metrics: P95 from 6000ms to 4200ms, memory usage down 45%.
- Unapproved details stay as `PLACEHOLDER`.

## Q6. Are these production-wide online metrics?
- No, they are explicitly scoped as internal benchmark metrics.
- Scope boundaries are communicated clearly in docs and interviews.

## Q7. What is a typical temporal conflict example?
- A behavior can change meaning over time (e.g., earlier tolerance vs later disruption).
- We prioritize latest valid events and down-weight stale entries.

## Q8. How would you push latency further toward 3 seconds?
- Stage 1: optimize hot-path caching and concurrency buckets.
- Stage 2: async slow tools with timeout trimming.
- Stage 3: complexity-based routing to protect tail latency.

## Q9. What exactly did you do on the agent side?
- I focused on context input governance and failure fallback along agent paths.
- The goal was explainable degradation under uncertain conditions.

## Q10. How do you keep a public repo safe from sensitive leaks?
- Use only public facts and synthetic data.
- Enforce `CONFIRMED/PLACEHOLDER/RESTRICTED` evidence states.
- Never publish internal URLs, user data, or private script paths.

## Q11. Which capabilities does this project demonstrate?
- System design, backend performance optimization, reliability engineering, and agent orchestration.

## Q12. How do you define your personal contribution boundary?
- I own context and performance optimization tracks plus evidence-oriented communication.
- I avoid overstating team-wide outcomes and keep traceability in the ledger.

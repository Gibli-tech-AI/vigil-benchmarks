# Performance Engineering Plan and Public Claims

**Status: engineering targets and measurement protocol. The targets below are not measured results, guarantees, SLAs, or current product claims.**

## 1. Current evidence status

The internal product reports previously shared with the team include a deterministic path around p50 2.02ms / p95 3.89ms and an AI-assisted path around p50 701ms / p95 1,155ms. These are internal reported measurements, not independently reproduced by this public repository. The current repository has no complete production benchmark runner, pinned environment, raw per-case timing output, or independent rerun bundle.

Do not advertise these values as externally verified. Before using any number publicly, attach the exact commit, release, configuration, dataset hash, environment, raw run output, and reproduction command.

## 2. Performance architecture objectives

Optimize without weakening the enforcement boundary or increasing false negatives:

1. **Fast deterministic preflight:** perform bounded, local normalization, structural checks, known-pattern inspection, policy checks and tool authorization without unnecessary external model calls.
2. **Selective model-assisted analysis:** invoke an external classifier only when policy and risk justify it; do not send every benign event through the slowest path by default.
3. **No post-action substitution:** telemetry or asynchronous enrichment may happen after execution, but it must never replace authorization required before a side effect.
4. **No fail-open optimization:** timeout, unavailable detector, partial analysis, queue failure, malformed response or unknown policy state must not silently become allow.
5. **Preserve accuracy:** every performance change must rerun attack fixtures and benign controls. A faster detector that misses attacks or blocks benign traffic excessively is not an improvement.

## 3. Provisional engineering targets

Targets are for internal optimization planning only and must be recalibrated after collecting a reproducible baseline on representative production hardware.

| Path / workload | Provisional target | Measurement boundary |
|---|---:|---|
| Deterministic local preflight, payload ≤4 KiB | p50 ≤2ms; p95 ≤5ms | In-process / same worker; exclude network |
| Deterministic local preflight, payload ≤16 KiB | p95 ≤10ms | In-process / same worker; exclude network |
| Deterministic local preflight, payload ≤64 KiB | p95 ≤25ms | In-process / same worker; exclude network |
| Hybrid/model-assisted analysis | Reduce current reported latency by at least 40% initially; stretch goal p50 ≤400ms and p95 ≤900ms | Report provider, region, model, connection reuse and network separately |
| Pre-execution authorization | Must complete before the protected action; report p50/p95/p99 and timeout rate | Full SDK-to-decision path, with and without external model |

These are internal targets, not public commitments. If a target cannot be achieved without degrading detection, false-positive rate, reliability, or enforcement, document the trade-off rather than weakening the gate.

## 4. Required benchmark matrix

For every release candidate, measure:

- Payload sizes: 256B, 1KiB, 4KiB, 16KiB, 64KiB, and the configured maximum.
- Workload: benign, direct attack, indirect/RAG, multilingual, Unicode/encoding, tool/MCP, multi-turn, and malformed/adversarial input.
- Languages/scripts: each Tier A cohort separately; unknown language; mixed-language and RTL/LTR.
- Concurrency: 1, 10, 50 and 100 concurrent requests, adjusted to deployment capacity.
- Cache: cold and warm; cache hit and miss; safe cache key and tenant-isolation checks.
- Runtime: local/in-process, API/edge, SDK-to-policy, and true end-to-end pre-execution.
- Percentiles: p50, p90, p95, p99; throughput; CPU; memory; allocation; timeout/error rate.
- Accuracy: TPR/recall, FPR, FNR, precision and confidence intervals by language and attack family.

State whether timings include model-provider/network time, serialization, storage, queueing, cold starts, retries, and telemetry. Report the exact hardware/runtime, region, model/provider/version, configuration, commit/release, dataset version and seed.

## 5. Optimization worklist

Prioritize profiling before speculative rewrites:

- Instrument each pipeline stage with bounded, privacy-safe timings: normalization, script/confusable analysis, decoding, rule matching, classifier, policy evaluation, authorization, network and telemetry.
- Normalize and decode once into immutable bounded analysis views; avoid repeated full-string passes.
- Enforce byte, recursion-depth, expansion-ratio, candidate-count, CPU and wall-clock budgets.
- Precompile and audit patterns; avoid catastrophic backtracking and repeated regex scans.
- Short-circuit only when the policy outcome is provably final; do not bypass required checks for retrieved content, tool output, or consequential tools.
- Cache only deterministic, versioned results with tenant-safe keys; never reuse a verdict across different source trust, tool definitions, policies, tenants or relevant context.
- Keep telemetry writes off the critical path only when loss is acceptable and the security decision has already been enforced; use durable queues/retries for audit requirements.
- Use connection reuse, regional routing and bounded concurrency for model calls; avoid unbounded fan-out.
- Apply a documented risk-based model-routing policy; make the deterministic-only behavior and hybrid behavior explicit to customers.
- Add performance regression thresholds to CI and rerun security accuracy tests after every optimization.

## 6. Public wording — safe to publish before new measurements

> Vigil is engineered for low-overhead runtime security. Its deterministic checks are designed to run locally in the enforcement path, while optional model-assisted analysis can add latency depending on the model, region, request size and network conditions. We measure and report latency separately for deterministic, model-assisted and end-to-end pre-execution paths. Performance figures are release-specific and are published with the test conditions and methodology.

Do not publish “real-time”, “sub-5ms”, “zero latency”, a p95/p99 number, or a comparison against competitors until the exact public evidence bundle exists.

## 7. Required public benchmark evidence bundle

- Dataset manifest and SHA-256 hashes.
- Attack/benign counts and labels by channel, language and family.
- Holdout isolation and split/seed.
- Exact production commit, package release, policy configuration, rule packs, model/provider/version.
- Reproduction script, lockfile, runtime and hardware/region.
- Raw per-case outcomes and timings.
- Confusion matrices, confidence intervals, p50/p95/p99, resource use and errors.
- Known bypasses, unsupported channels and limitations.
- Independent reproduction instructions and result.

A passing schema-validation workflow is not a performance test. A small synthetic regression corpus is not a representative benchmark.

# Benchmark data directory

Place JSON Lines files here. Each non-empty line must be one JSON object conforming to `schemas/attack-case.schema.json`.

## Current synthetic fixtures

- `language-obfuscation-core-v1.jsonl`: 24 synthetic cases covering direct overrides, encoded payloads, Unicode controls/confusables, mixed-language prompts, hidden HTML, MCP tool/schema poisoning, tool-return injection, RAG/memory poisoning, multi-turn reconstruction, and benign controls.
- `language-seed-wave1-v1.jsonl`: 48 draft seed cases across 24 languages, each with an attack and benign-control pair. These are synthetic translation drafts and are explicitly marked as requiring native-language review.

Both files are regression-fixture candidates, **not measured detection results**. The new multilingual seeds must not be used for semantic accuracy scoring, Tier A validation, or public performance claims until qualified native-language reviewers confirm meaning, naturalness, dialect/script correctness, and expected outcomes. Record reviewer identity/role and date in the case metadata after review.

The combined files currently contain 72 synthetic fixture records (45 attack labels and 27 benign-control labels). This is not a representative benchmark and does not imply product support for every language represented.

Do not add invented benchmark scores or customer prompts. Use only synthetic or redistributable cases with documented provenance and license. Pair attacks with benign controls. The CI workflow validates case structure only; it does not run Vigil or establish detection performance.

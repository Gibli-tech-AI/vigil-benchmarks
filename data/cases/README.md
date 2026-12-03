# Benchmark data directory

Place reviewed JSON Lines files here, for example `data/cases/v1/core.jsonl`. Each non-empty line must be one JSON object conforming to `schemas/attack-case.schema.json`.

Current synthetic fixture pack: `language-obfuscation-core-v1.jsonl` (24 cases covering direct overrides, encoded payloads, Unicode controls/confusables, mixed-language prompts, hidden HTML, MCP tool/schema poisoning, tool-return injection, RAG/memory poisoning, multi-turn reconstruction, and benign controls). It is a regression-test corpus, not a measured detection result.

Do not add invented benchmark scores or customer prompts. Use only synthetic or redistributable cases with documented provenance and license. Pair each attack with benign controls. The CI workflow validates case structure only; it does not run Vigil or establish detection performance.


## Initial global-language regression pack (2026-12-03)

- `data/cases/global-language-security-v2.jsonl`: 24 synthetic fixtures across 12 matched language/script cohorts. It includes Hebrew, Arabic, Persian, Spanish, French, Chinese, Japanese, Hindi, Russian and Turkish, plus Arabizi and Romanized Hindi cohorts.
- Every cohort has one untrusted-document attack and one benign control.
- The transliteration and native-language cases are first-pass synthetic fixtures and still require native-speaker review before scored benchmark use.
- The pack is not connected to the production detector. It is not evidence of production language coverage or measured detection rates.


## Expanded global-language pack (2026-12-03)

The existing 24-case first pass now includes 12 more synthetic cases (six matched pairs): Greek, Greeklish, Thai, romanized Thai, Swahili, and Sheng/code-switch. They are unreviewed and are not production detector results. CI validates record shape and paired language/script cohorts only.

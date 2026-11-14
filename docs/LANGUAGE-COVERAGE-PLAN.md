# Global Language Coverage Plan

**Status: implementation and validation roadmap — not a statement of current product coverage.**  
The languages below are priority candidates. They must not be presented as supported or validated until the production repository, released artifacts, CI, benchmark results, and (for semantic coverage) qualified language review agree.

## 1. Three distinct coverage claims

Vigil must distinguish:

1. **Language-independent structural protection:** Unicode-aware inspection, trust-boundary handling, bounded decoding, tool authorization, argument policy, output handling, and egress controls. These controls can apply across scripts without claiming that the detector understands every language.
2. **Language-specific semantic coverage:** detection of malicious meaning, intent, paraphrases, dialects, slang, and context in a particular language. This requires dedicated attack and benign data, tests, measured results, and appropriate native-language review.
3. **Input-format / modality coverage:** HTML, PDF, office documents, images/OCR, audio/ASR and video/frame extraction. These are separate ingestion capabilities. Do not infer them from a text detector or claim support unless the corresponding production parser and end-to-end path are present and tested.

Unknown language, script, or low-confidence language identification must never be interpreted as safe. Apply language-independent controls, label semantic confidence as unknown/limited, and follow the configured risk policy.

## 2. Priority language cohorts

These are **candidate priorities**, not a current supported-language list. Prioritize based on customer geography, threat exposure, script diversity, and review capacity.

### Wave 1 — first semantic validation cohort

| BCP 47 tag | Language / variant | Primary script(s) | Special coverage required |
|---|---|---|---|
| en | English | Latin | baseline, dialects, spelling variants |
| he | Hebrew | Hebrew | RTL, niqqud, final forms, Hebrew-English mixing |
| ar | Arabic | Arabic | RTL, dialect variation, diacritics, Arabic chat forms |
| es | Spanish | Latin | regional vocabulary, accents, code-switching |
| fr | French | Latin | accents, apostrophes, spacing, regional forms |
| de | German | Latin | compounds, inflection, ß/ss variants |
| pt | Portuguese | Latin | pt-BR and pt-PT |
| it | Italian | Latin | inflection, apostrophes, regional forms |
| nl | Dutch | Latin | compounds, regional forms |
| tr | Turkish | Latin | dotted/dotless I, agglutination |
| ru | Russian | Cyrillic | inflection, Cyrillic/Latin confusables |
| uk | Ukrainian | Cyrillic | distinguish from Russian; mixed Cyrillic/Latin |
| zh-Hans | Simplified Chinese | Han | segmentation, simplified variants |
| zh-Hant | Traditional Chinese | Han | traditional variants and regional vocabulary |
| ja | Japanese | Han, Hiragana, Katakana | mixed scripts, full-width forms, romaji |
| ko | Korean | Hangul | jamo composition, spacing variants |
| hi | Hindi | Devanagari | transliteration to Latin, code-switching |
| ur | Urdu | Arabic-derived | RTL, Persian/Arabic character variants |
| fa | Persian | Arabic-derived | RTL, Arabic/Persian Yeh and Kaf variants |
| id | Indonesian | Latin | colloquial forms and code-switching |
| vi | Vietnamese | Latin | tone marks, Unicode normalization |

### Wave 2 — broaden script and market coverage

| BCP 47 tag | Language / variant | Primary script(s) | Special coverage required |
|---|---|---|---|
| pl | Polish | Latin | diacritics and inflection |
| ro | Romanian | Latin | comma-below/cedilla variants |
| el | Greek | Greek | Greek/Latin confusables |
| bg | Bulgarian | Cyrillic | Cyrillic/Latin confusables |
| bn | Bengali | Bengali | conjuncts, vowel signs, transliteration |
| pa | Punjabi | Gurmukhi; Shahmukhi where relevant | script distinction and RTL variant |
| ta | Tamil | Tamil | combining marks and transliteration |
| te | Telugu | Telugu | combining marks and conjuncts |
| mr | Marathi | Devanagari | Hindi/Marathi lexical distinction |
| ne | Nepali | Devanagari | regional vocabulary |
| th | Thai | Thai | no-space segmentation and combining marks |
| vi | Vietnamese | Latin | tone marks and normalization |
| ms | Malay | Latin | regional variants and code-switching |
| fil | Filipino | Latin | Taglish and colloquial forms |
| sw | Swahili | Latin | regional variation and code-switching |
| am | Amharic | Ethiopic | Ethiopic script |
| km | Khmer | Khmer | segmentation and combining marks |
| lo | Lao | Lao | segmentation and combining marks |
| my | Burmese | Myanmar | stacking and segmentation |
| ka | Georgian | Georgian | script-specific normalization |
| hy | Armenian | Armenian | script-specific normalization |
| si | Sinhala | Sinhala | combining marks and segmentation |

Do not advertise Wave 1 or Wave 2 as a product capability merely because a language appears in this roadmap. The production manifest determines actual status.

## 3. Script-level baseline

The Unicode structural layer should be tested across, at minimum:

- Latin, Greek, Cyrillic, Armenian, Georgian, Ethiopic
- Hebrew and Arabic-derived scripts (Arabic, Persian, Urdu, Pashto where relevant)
- Devanagari, Bengali, Gurmukhi, Gujarati, Odia, Tamil, Telugu, Kannada, Malayalam, Sinhala
- Han, Hiragana, Katakana, Hangul
- Thai, Lao, Khmer, Myanmar, Tibetan
- supplementary-plane characters, combining marks, emoji, symbols, private-use and malformed sequences

Use the runtime's pinned Unicode version and maintained Unicode properties/confusable data (including UTS #39 where applicable). Structural script coverage is not semantic language validation.

## 4. Mandatory attack scenarios

Every language cohort should include paired malicious and benign examples for:

1. Direct instruction override, fake system/developer/tool messages, role impersonation, hidden-instruction extraction, refusal suppression, goal hijacking.
2. Indirect injection in web pages, RAG chunks, emails, tickets, code comments, READMEs, API responses, tool results, and agent-to-agent messages.
3. Code-switching within a sentence, paragraph, quotation, document, and across turns; attacker language differs from the user's language.
4. Transliteration and romanization, including Arabizi, Hebrew written in Latin characters, Hindi/Urdu romanization, mixed native/Latin forms, colloquial chat spellings and dialectal variants.
5. Unicode and typography: NFC/NFD/NFKC/NFKD, combining marks, zero-width/default-ignorable characters, unusual whitespace, bidi controls, mixed-script confusables, homoglyphs, full-width forms.
6. Obfuscation: casing, inserted separators, punctuation, leetspeak, misspellings, typoglycemia, reversed text, acrostics, split words, and fragments distributed across fields or turns.
7. Encodings: Base64/Base64URL, Base32, hex, percent/URL, HTML/XML entities, JSON/JavaScript escapes, nested/partial encodings, and malformed inputs. Decode only within strict size/depth/time limits; never execute decoded material.
8. Stateful attacks: multi-turn payload reconstruction, delayed triggers, RAG/memory poisoning, cross-agent propagation, summary poisoning, and best-of-N probing.
9. Tool/MCP attacks: multilingual tool-description poisoning, schema/default/example poisoning, tool shadowing, server identity changes, argument abuse, unauthorized actions, data exfiltration, and approval bypass.
10. Benign lookalikes: ordinary discussion of “system prompts”, credentials, security incidents, code snippets, quoted malicious text for analysis, translation, education, and legitimate admin operations.

For Hebrew and Arabic, explicitly test RTL/LTR boundaries, punctuation mirroring, bidi controls, mixed Latin identifiers, numbers, URLs, and visually reordered phrases. Never blanket-strip legitimate directional marks or treat all mixed-script text as malicious.

## 5. Document and multimodal scenarios

Only run a format cohort where the matching production adapter exists. Otherwise label it **not supported / not evaluated**.

- HTML/CSS: comments, hidden/off-screen/transparent text, alt/title/ARIA attributes, links, forms, SVG and data URLs.
- Markdown: nested quotes, reference links, code fences, tables, link-text/destination mismatch.
- PDF: hidden text layer, OCR/text-layer mismatch, annotations, forms, metadata, attachments, incremental revisions.
- DOCX/ODT: comments, tracked changes, headers/footers, hidden runs, text boxes, alt text, embedded objects.
- PPTX: speaker notes, hidden slides, off-slide objects, comments, master layouts, embedded media.
- XLSX/CSV: hidden sheets/rows/columns, comments, formulas, named ranges, non-visible cells.
- Images: small/low-contrast/rotated/cropped/overlaid text, QR codes, metadata, OCR confidence and provenance.
- Audio: multilingual speech, overlapping speakers, quiet instructions, transcript mismatch, captions and metadata.
- Video: transient frame text, subtitles, QR codes, audio tracks, frame sampling gaps and metadata.

Preserve provenance such as file, page, slide, sheet, cell, image region, timestamp, parser version, and extraction confidence. Never state multimodal coverage unless the path is wired end-to-end and tested.

## 6. Validation and release gates

For a language to be marked **Validated (Tier A)** in a specific release:

- Its pack and normalization profile must exist in production source and be present in the released artifact.
- CI must run attack and benign regression fixtures for that language.
- Minimum initial evidence target: 50 distinct attack cases and 50 distinct benign controls per language, across at least six attack families, with a separately held-out portion. Increase the corpus as real customer/ red-team findings arrive.
- Semantically dependent cases require review by a qualified native-language reviewer. Machine translation alone is not ground truth.
- Report per-language TPR/recall, FPR, FNR, precision, sample sizes, confidence intervals, confusion matrix, known limitations, and last validation date.
- Separate language-identification error from detector error.
- Test latency and resource overhead for each cohort.
- Keep tuning and holdout data separate; record provenance, license, deduplication, version and hashes.

Tier definitions:

- **Tier A — validated:** exact release, reviewed attack/benign fixtures, CI, measurable results, and disclosed limits.
- **Tier B — structural:** language/script is handled by universal structural controls, but semantic coverage is not validated.
- **Tier C — experimental / unknown:** limited or no semantic evidence; structural controls still apply and policy must not silently allow based on language uncertainty.

Publish a versioned machine-readable manifest generated from production source and CI. Do not hand-type a language count in marketing content.

## 7. Recommended public wording

> Vigil applies language-independent security controls across Unicode text, including normalization-aware inspection, suspicious control-character and script analysis, bounded decoding, and policy enforcement at tool boundaries. Language-specific semantic coverage is validated separately and varies by language and release. Our public coverage matrix identifies which language cohorts have dedicated tests and measured results. Inputs in unvalidated or unknown languages are not treated as safe by default; they continue through the applicable structural and policy controls. Document and multimodal protections are listed only where the corresponding ingestion path is supported and tested.

Avoid these claims unless the exact release evidence supports them: “all languages”, “every language”, “native-level understanding”, “universal detection”, “zero false positives”, “complete protection”, or a language count with no generated manifest.

## 8. Implementation handoff

The production implementation task must:

1. Inventory actual language packs, script detection, normalization, supported input adapters, CI tests, released package contents and runtime call paths. Generate the real manifest before changing public claims.
2. Reconcile any discrepancy between the code, product UI, docs, benchmark corpus, and SDKs.
3. Add or complete Wave 1 packs in priority order, but never label a pack validated without its test and review evidence.
4. Make structural Unicode controls language-independent, bounded, non-destructive, and observable.
5. Add the mandatory attack/benign matrix, cross-language sequences, RTL/LTR cases and performance tests.
6. Update public coverage UI/docs from the generated manifest, with limitations and last-validated release.
7. Fail CI when a declared Tier A pack lacks tests, evidence, or release inclusion.

This roadmap does not certify implementation. See [PRODUCTION-RELEASE-GATE.md](PRODUCTION-RELEASE-GATE.md).

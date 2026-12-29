# Phase 3 Native Linguist Review Rubric (`ceb`, `ilo`, `hil`)

This rubric guides native-speaker and linguist reviewers evaluating open `CC BY 4.0` datasets in `divinari-language-resources`.

## Stratified Sampling Plan (A1–C2)

Each language pilot (`ceb`, `ilo`, `hil`) reviews stratified batches across all proficiency tiers:

- **A1–A2 (Core Everyday, 40%):** Greetings, kinship, numbers, time, food, daily verbs, polite markers.
- **B1–B2 (Conversational & Cultural, 35%):** Idioms, focus/voice affixes, market/travel scenarios, regional register.
- **C1–C2 (Literary, Formal & Heritage, 25%):** Proverbs, oral tradition vocabulary, formal prose, specialized domains.

## Evaluation Dimensions (Score 1–5)

1. **Orthography & Diacritics:** Correct native spelling, glottal stops (`'`), stress marks, and NFC Unicode normalization.
2. **Gloss Accuracy:** Natural English gloss matching the intended part of speech and semantic domain (zero literal machine-translation artifacts).
3. **Cultural & Regional Register:** Appropriateness across polite, everyday, and formal contexts; regional variation noted per [`DIALECT_TAGGING_POLICY.md`](../regional-variants/DIALECT_TAGGING_POLICY.md).
4. **Provenance & Clean-Room Check:** Zero copyrighted dictionary text, zero synthetic fillers, clear `source_citation`, and `CC-BY-4.0` / `CC0-1.0` license.

## PR Submission & Sign-Off Checklist

- [ ] Entry batch validated locally via `python3 validation/run_checks.py --check all --schemas-dir schemas/`
- [ ] All commits signed off with DCO 1.1 (`git commit -s`)
- [ ] Reviewer name/handle (or opted-in pseudonym) recorded in `languages/<code>/review_signoff.json`
- [ ] Regional variant notes attached using BCP-47 subtags when dialect differences occur
- [ ] `verified_entry_count` in `languages/<code>/metadata.json` updated only after maintainer merge

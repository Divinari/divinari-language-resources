# Contributing to `divinari-language-resources`

We welcome native speakers, linguists, educators, and heritage speakers!

## Mandatory Rules

1. **Human Authorship & Verification Required:** Unreviewed bulk AI/LLM output dumps are rejected. Every linguistic entry must be authored or verified by a qualified human contributor (`native-reviewed` or `linguist-reviewed`).
2. **Clean Licensing & Explicit Provenance:** Declare `license` (`CC-BY-4.0` or `CC0-1.0`), `origin_type`, and `source_citation` in every submission. Never copy modern commercial dictionaries, copyrighted Bible editions, or consumer text-to-speech audio.
3. **Zero Synthetic Fillers:** Automated CI blocks numbered suffixes, placeholder phrases, duplicate keys, and mismatched example-sentence token offsets.
4. **DCO 1.1 Sign-Off (`git commit -s`):** Every commit must include `Signed-off-by: Your Name <you@example.org>`.
5. **No Auto-Deployment:** Merging a PR publishes to this open `CC BY 4.0` dataset; downstream integration into Divinari's private app occurs separately after manual maintainer audit and attribution updates.

## Key Policies & Contributor Kits

- **Dialect & Regional Variant Tagging:** [`regional-variants/DIALECT_TAGGING_POLICY.md`](./regional-variants/DIALECT_TAGGING_POLICY.md)
- **Phase 3 Native Linguist Review Rubric:** [`documentation/PHASE3_REVIEW_RUBRIC.md`](./documentation/PHASE3_REVIEW_RUBRIC.md)
- **Phase 5 WAV Audio Recording Guide:** [`pronunciation/WAV_RECORDING_GUIDE.md`](./pronunciation/WAV_RECORDING_GUIDE.md)
- **Voice Contributor Release (`CC BY 4.0`):** [`attribution/VOICE_RELEASE_TEMPLATE.md`](./attribution/VOICE_RELEASE_TEMPLATE.md)

## Run Checks Locally Before Opening a PR

```bash
python3 -m pip install -r validation/requirements.txt
python3 validation/run_checks.py --check all --schemas-dir schemas/
pytest -q validation/tests/
```

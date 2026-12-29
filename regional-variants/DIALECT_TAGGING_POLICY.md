# Dialect & Regional Variant Tagging Policy (BCP-47 Subtags)

This policy defines how regional varieties, dialect tags, and orthography notes are recorded across all `150` language scaffolds in `divinari-language-resources`.

## Core Principles

1. **Dignity of Distinct Languages:** Never tag a distinct language (e.g., Cebuano `ceb`, Hiligaynon `hil`, Ilocano `ilo`, Bikol `bcl`, Rinconada Bikol `bto`, Kapampangan `pam`) as a "dialect" of Tagalog (`tl`).
2. **Standard BCP-47 Subtags:** Use lowercase ISO 639-1 / ISO 639-3 primary subtags, optional title-case ISO 15924 script subtags (`Latn`, `Tglg`, `Cher`, `Cans`, `Osge`), and uppercase ISO 3166-1 region or registered variant subtags (`PH`, `US`, `CA`, `FM`, `MH`, `GU`, `PW`, `MX`).
3. **Optional Fields on Regional Content Files:** When adding variant metadata inside `regional-variants/`, `languages/*/`, or lexicon entries, include:
   - `dialect_tag` (or `bcp47_subtag`): valid BCP-47 tag matching `^[a-z]{2,3}(?:-[A-Z][a-z]{3})?(?:-(?:[A-Z]{2}|\d{3}))?(?:-(?:[a-z0-9]{5,8}|\d[a-z0-9]{3}))*$`
   - `region`: human-readable geographic area (e.g., `"Central Visayas, Philippines"`)
   - `orthography_note`: brief explanation of spelling, diacritic, or glottal-stop conventions

## Reference Examples

| Variety | `dialect_tag` | `region` | `orthography_note` |
| --- | --- | --- | --- |
| Cebuano (Visayas) | `ceb-PH` | Central Visayas, Philippines | Standard Binisaya spelling; optional grave/acute stress marking for learner guides |
| Cebuano (Mindanao) | `ceb-Latn-PH` | Northern & Southern Mindanao, Philippines | Notes `l`-deletion variants (e.g., *wala* → *wa'*, *kalo* → *ka'o*) |
| Tagalog (Metro Manila) | `tl-PH` | NCR, Philippines | KWF modern orthography; distinguishes informal colloquial contractions |
| Tagalog (Southern / Batangas) | `tl-Latn-PH` | CALABARZON, Philippines | Preserves regional lexical items and characteristic glottalization notes |
| Ilocano (Northern) | `ilo-PH` | Ilocos Norte / Cagayan Valley | Standard Ilokano spelling with *e*/*o* vowel variation documented |
| Bikol (Central) | `bcl-PH` | Camarines Sur / Albay | Standard Central Bikol distinct from Rinconada Bikol (`bto-PH`) |
| Navajo (Standard) | `nv-US` | Navajo Nation (AZ/NM/UT) | Mandatory high-tone acute marks (`á, é, í, ó`), nasal ogoneks (`ą, ę, į, ǫ`), and glottal stop (`'`) |
| Cherokee (Syllabary / Roman) | `chr-Cher-US` / `chr-Latn-US` | Oklahoma & North Carolina | Script subtag differentiates Unicode Syllabary (`U+13A0..U+13FF`) from phonetic learner romanization |
| Chuukese | `chk-FM` | Chuuk State, FSM | Preserves macron length contrasts (`á, é, ó, ú`) and doubled consonants |
| Marshallese | `mh-MH` | Marshall Islands | Uses standard MOD orthography (`ā, ļ, ņ, ō, ū`) |

## Automated Validation

`validation/run_checks.py` automatically validates any `dialect_tag` or `bcp47_subtag` string field found inside content JSON files.
